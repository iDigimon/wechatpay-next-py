"""Offline verification of dynamic links, decryption, archives and digest checks."""

import asyncio
import base64
import gzip
import hashlib
import json
import os
import re
import time
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest
from cryptography.exceptions import UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from wechatpay_next_py._generated.operations import OPERATIONS
from wechatpay_next_py.core.crypto import Authentication, Signer, TrustStore
from wechatpay_next_py.core.download import AsyncDownloadManager, DownloadManager
from wechatpay_next_py.exceptions import (
    APIError,
    RequestError,
    ResponseError,
    SignatureError,
)
from wechatpay_next_py.models import parse_response

_ORIGIN = "https://api.mch.weixin.qq.com"
_BILL = "/v3/billdownload/file?token=ab%2Fc%3D&x=1&x=2"
_INVOICE = Path(__file__).parent / "fixtures" / "invoice-download.json"


@pytest.fixture(scope="module")
def auth():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public = key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    signer = Signer(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    return Authentication(
        "1900000001", "FF", signer, TrustStore({"PUB_KEY_ID_01": public})
    ), key.public_key()


def _manager(client, auth):
    owner = SimpleNamespace(
        _http=client,
        _auth=auth[0],
        _check_open=lambda: None,
        mch_id=auth[0].mch_id,
    )
    return (
        AsyncDownloadManager
        if isinstance(client, httpx.AsyncClient)
        else DownloadManager
    )(owner)


def _register(manager, op_id, data, params=None, timestamp=None):
    op = OPERATIONS[op_id]
    parsed = parse_response(op["result"], data)
    manager._register(op, parsed, params or {}, timestamp)
    return parsed


def _metadata(content, path=_BILL):
    return {
        "download_url": _ORIGIN + path,
        "hash_type": "SHA1",
        "hash_value": hashlib.sha1(content).hexdigest(),
    }


def _verify_get(request, public_key, target):
    assert request.method == "GET" and not request.content
    assert str(request.url) == _ORIGIN + target
    fields = dict(re.findall(r'(\w+)="([^"]+)"', request.headers["authorization"]))
    assert fields["mchid"] == "1900000001"
    signed = f"GET\n{target}\n{fields['timestamp']}\n{fields['nonce_str']}\n\n"
    public_key.verify(
        base64.b64decode(fields["signature"], validate=True),
        signed.encode(),
        padding.PKCS1v15(),
        hashes.SHA256(),
    )


@pytest.mark.parametrize("asynchronous", [True, False])
def test_bill_and_file(auth, tmp_path, asynchronous):
    plain = os.urandom(1100000)
    compressed = gzip.compress(plain)
    path = tmp_path / "bill.txt"

    def handler(request):
        _verify_get(request, auth[1], _BILL)
        return httpx.Response(200, content=compressed)

    def register(manager):
        return _register(
            manager, "v3.bills.trade", _metadata(plain), {"tar_type": "GZIP"}
        )

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as http:
            manager = _manager(http, auth)
            bill = register(manager)
            assert await manager.bill(bill) == plain
            assert await manager.to_file(bill, path) == len(plain)
            with pytest.raises(RequestError):
                await manager.to_file(bill, path)

    if asynchronous:
        asyncio.run(run())
    else:
        with httpx.Client(transport=httpx.MockTransport(handler)) as http:
            manager = _manager(http, auth)
            bill = register(manager)
            assert manager.bill(bill) == plain
            assert manager.to_file(bill, path) == len(plain)
            with pytest.raises(RequestError):
                manager.to_file(bill, path)
    assert path.read_bytes() == plain
    assert list(tmp_path.iterdir()) == [path]


@pytest.mark.parametrize("cipher", ["AEAD_AES_256_GCM", "SM4_GCM"])
def test_sub_merchant_fund_flow(auth, cipher, tmp_path):
    records = []
    documents = {}
    for number, content in enumerate([b"first", b"second"], start=1):
        nonce = f"testnonce-{number:02}"
        path = f"/v3/bill/downloadurl?token=part+{number}"
        key = os.urandom(32 if cipher.startswith("AEAD") else 16)
        algorithm = algorithms.AES256(key) if len(key) == 32 else algorithms.SM4(key)
        try:
            enc = Cipher(algorithm, modes.GCM(nonce.encode())).encryptor()
        except UnsupportedAlgorithm:
            pytest.skip("SM4-GCM not supported by local cryptography backend")
        documents[path] = enc.update(gzip.compress(content)) + enc.finalize() + enc.tag
        records.insert(
            0,
            {
                **_metadata(content, path),
                "bill_sequence": number,
                "nonce": nonce,
                "encrypt_key": base64.b64encode(
                    auth[1].encrypt(
                        key,
                        padding.OAEP(
                            mgf=padding.MGF1(hashes.SHA1()),
                            algorithm=hashes.SHA1(),
                            label=None,
                        ),
                    )
                ).decode(),
            },
        )

    def handler(request):
        path = request.url.raw_path.decode()
        _verify_get(request, auth[1], path)
        return httpx.Response(200, content=documents[path])

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        manager = _manager(http, auth)
        args = {"tar_type": "GZIP", "algorithm": cipher}
        data = {"download_bill_count": 2, "download_bill_list": records}
        op = "v3.partner.ecommerce.bills.subMerchantFundFlow"
        result = _register(manager, op, data, args)
        assert manager.ecommerce_bill(result) == b"firstsecond"
        with pytest.raises(RequestError):
            manager.bill(result)
        with pytest.raises(ResponseError):
            manager.ecommerce_bill(result, max_output_bytes=10)
        documents[list(documents)[1]] += b"x"
        with pytest.raises(ResponseError):
            manager.to_file(result, tmp_path / "bill")
        assert not list(tmp_path.iterdir())
        records[0]["bill_sequence"] = 1
        with pytest.raises(ResponseError):
            _register(manager, op, data, args)


def test_other_files(auth):
    payload = b"sample data"

    def handler(request):
        return httpx.Response(200, content=payload)

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        manager = _manager(http, auth)
        now = "2026-11-12T12:00:00+08:00"
        current = _register(
            manager,
            "v3.transfers.receipts.getByOutBillNo",
            {
                "state": "FINISHED",
                "create_time": now,
                "update_time": now,
                "hash_type": "SHA256",
                "hash_value": hashlib.sha256(payload).hexdigest(),
                "download_url": _ORIGIN
                + "/v3/transferdownload/elecvoucherfile?token=abc&source=elecsign",
            },
        )
        assert manager.receipt(current) == payload
        data = {
            "signature_status": "FINISHED",
            "out_batch_no": "batch",
            "signature_no": "receipt",
            **_metadata(payload, "/v3/transferdownload/signfile?token=abc"),
        }
        legacy = _register(manager, "v3.transferBatches.receipts.get", data)
        assert manager.batch_receipt(legacy) == payload
        with pytest.raises(RequestError):
            manager.receipt(legacy)
        data["signature_status"] = "ACCEPTED"
        pending = _register(manager, "v3.transferBatches.receipts.get", data)
        with pytest.raises(RequestError):
            manager.batch_receipt(pending)
        flow = _register(
            manager,
            "v3.marketing.favor.flows.use",
            {
                "url": _ORIGIN + _BILL,
                "hash_type": "sha1",
                "hash_value": hashlib.sha1(payload).hexdigest(),
            },
        )
        assert manager.favor_flow(flow) == payload


@pytest.mark.parametrize("asynchronous", [True, False])
def test_invoice(auth, asynchronous):
    row = json.loads(_INVOICE.read_text(encoding="utf8"))
    content = base64.b64decode(row["success"]["base64"])

    def handler(request):
        assert str(request.url) == "https://pay.wechatpay.cn" + row["target"]
        assert "authorization" not in request.headers
        assert "cookie" not in request.headers
        assert "wechatpay-serial" not in request.headers
        return httpx.Response(200, headers=row["success"]["headers"], content=content)

    def register(manager):
        return _register(
            manager, "v3.partner.invoice.files.get", row["files"], row["query"]
        )

    kwargs = {
        "transport": httpx.MockTransport(handler),
        "auth": ("unused", "unused"),
        "headers": {"Wechatpay-Serial": "unused"},
        "cookies": {"test": "unused"},
    }

    async def run():
        async with httpx.AsyncClient(**kwargs) as http:
            manager = _manager(http, auth)
            result = register(manager)
            assert await manager.invoice(result, **row["download"]) == content
            with pytest.raises(RequestError):
                await manager.invoice(
                    result, **{**row["download"], "fapiao_id": "other"}
                )

    if asynchronous:
        asyncio.run(run())
    else:
        with httpx.Client(**kwargs) as http:
            manager = _manager(http, auth)
            result = register(manager)
            assert manager.invoice(result, **row["download"]) == content
            row["success"]["headers"]["SM3-Digest"] = "a" * 64
            with pytest.raises(ResponseError):
                manager.invoice(result, **row["download"])
            row["files"]["fapiao_download_info_list"][0]["download_url"] += "&extra=x"
            with pytest.raises(ResponseError):
                register(manager)


def test_forgeries(auth):
    def handler(request):
        pytest.fail("invalid download reached network")

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        manager = _manager(http, auth)
        for url in (
            "https://example.org" + _BILL,
            "http://api.mch.weixin.qq.com" + _BILL,
            _ORIGIN + _BILL + "&token=dup",
            _ORIGIN + _BILL + "#fragment",
            _ORIGIN + "/v3/billdownload/../billdownload/file?token=dup",
            _ORIGIN + "/v3/billdownload/file?token=",
            _ORIGIN + "/v3/transferdownload/signfile?token=unrelated",
        ):
            with pytest.raises(ResponseError):
                _register(
                    manager, "v3.bills.trade", {**_metadata(b"x"), "download_url": url}
                )
        bill = _register(manager, "v3.bills.trade", _metadata(b"x"))
        with pytest.raises(RequestError):
            _manager(http, auth).bill(bill)
        with pytest.raises(RequestError):
            manager.bill(bill.model_copy())
        bill.download_url = _ORIGIN + _BILL + "&extra=1"
        with pytest.raises(RequestError):
            manager.bill(bill)
        expired = _register(
            manager,
            "v3.bills.profitSharing",
            _metadata(b"x"),
            timestamp=str(int(time.time()) - 31),
        )
        with pytest.raises(RequestError):
            manager.bill(expired)


@pytest.mark.parametrize(
    "case", ["redirect", "bad_hash", "oversize", "encoding", "signature"]
)
def test_bad_download(auth, tmp_path, case):
    def handler(request):
        if case == "redirect":
            return httpx.Response(302, headers={"location": "https://example.org/"})
        if case == "signature":
            return httpx.Response(
                200, headers={"wechatpay-serial": "invalid"}, content=b"x"
            )
        if case == "encoding":
            return httpx.Response(
                200, headers={"content-encoding": "gzip"}, content=gzip.compress(b"x")
            )
        return httpx.Response(200, content=b"bad")

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        manager = _manager(http, auth)
        bill = _register(manager, "v3.bills.trade", _metadata(b"x"))
        error = {"redirect": APIError, "signature": SignatureError}.get(
            case, ResponseError
        )
        with pytest.raises(error):
            manager.to_file(
                bill,
                tmp_path / "test",
                max_download_bytes=1 if case == "oversize" else 4096,
            )
        assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("asynchronous", [False, True])
def test_bill_end_to_end(asynchronous, tmp_path):
    """Follow a signed application result and its dynamic URL through public clients."""
    from wechatpay_next_py import AsyncClient, Client, ConfigurationError

    merchant = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    platform = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    path = tmp_path / "verified.csv"
    payload = b"row1\nrow2\n"
    raw = json.dumps(_metadata(payload)).encode()

    def handler(request):
        if request.url.path == "/v3/bill/tradebill":
            timestamp = str(int(time.time()))
            message = f"{timestamp}\nbillnonce\n".encode() + raw + b"\n"
            signature = platform.sign(message, padding.PKCS1v15(), hashes.SHA256())
            return httpx.Response(
                200,
                headers={
                    "Wechatpay-Nonce": "billnonce",
                    "Wechatpay-Timestamp": timestamp,
                    "Wechatpay-Serial": "PUB_KEY_ID_01",
                    "Wechatpay-Signature": base64.b64encode(signature).decode(),
                },
                content=raw,
            )
        _verify_get(request, merchant.public_key(), _BILL)
        return httpx.Response(200, content=gzip.compress(payload))

    config = {
        "mch_id": "1900000001",
        "merchant_serial_no": "FA",
        "merchant_private_key": merchant.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
        "platform_keys": {
            "PUB_KEY_ID_01": platform.public_key().public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            ),
        },
        "transport": httpx.MockTransport(handler),
    }

    async def run():
        async with AsyncClient(**config) as client:
            result = await client.bill.trade_bill(
                bill_date="2026-11-01", tar_type="GZIP"
            )
            assert await client.download.bill(result) == payload
            assert await client.bill.download(result) == payload
            with pytest.raises(RequestError):
                await client.marketing.favor.stocks.download_to_file(result, path)
            assert await client.bill.download_to_file(result, path) == len(payload)
        with pytest.raises(ConfigurationError):
            await client.download.bill(result)

    if asynchronous:
        asyncio.run(run())
    else:
        with Client(**config) as client:
            result = client.bill.trade_bill(bill_date="2026-11-01", tar_type="GZIP")
            assert client.download.bill(result) == payload
            assert client.bill.download(result) == payload
            with pytest.raises(RequestError):
                client.marketing.favor.stocks.download_to_file(result, path)
            assert client.bill.download_to_file(result, path) == len(payload)
        with pytest.raises(ConfigurationError):
            client.download.bill(result)
    assert path.read_bytes() == payload


def test_cancel_file_waits_for_worker_and_discards_partial_output(
    auth, tmp_path, monkeypatch
):
    from threading import Event

    from wechatpay_next_py.core.download import _Job

    entered, release = Event(), Event()
    content = b"synthetic"
    original = _Job.receive
    written = []

    def delayed(self, raw, chunk):
        entered.set()
        assert release.wait(5)
        original(self, raw, chunk)
        written.append(raw.tell())

    def handler(request):
        return httpx.Response(200, content=content)

    monkeypatch.setattr(_Job, "receive", delayed)

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as http:
            manager = _manager(http, auth)
            bill = _register(manager, "v3.bills.trade", _metadata(content))
            task = asyncio.create_task(manager.to_file(bill, tmp_path / "bill"))
            try:
                assert await asyncio.to_thread(entered.wait, 5)
                task.cancel()
                await asyncio.sleep(0)
                assert not task.done()
            finally:
                release.set()
            with pytest.raises(asyncio.CancelledError):
                await task

    asyncio.run(run())
    assert written == [len(content)]
    assert list(tmp_path.iterdir()) == []
