"""Independent XML fixtures for V2 and the isolated sandbox."""

import asyncio
import base64
import gzip
import hashlib
import hmac
import inspect
import json
import logging
import ssl
from dataclasses import FrozenInstanceError
from importlib import import_module
from pathlib import Path
from urllib.parse import parse_qsl, quote
from xml.etree import ElementTree as ET

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next import v2
from wechatpay_next.exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    SignatureError,
    TransportError,
)
from wechatpay_next.v2._routes import PARTNER_ROUTES, ROUTES
from wechatpay_next.v2.aio_api.pay.order import OrderAPI as AsyncOrderAPI
from wechatpay_next.v2.aio_api.pay.order import PartnerOrderAPI as AsyncPartnerOrderAPI
from wechatpay_next.v2.aio_api.sandbox.order import OrderAPI as AsyncSandboxOrderAPI
from wechatpay_next.v2.aio_api.sandbox.sign_key import SignKeyAPI as AsyncSignKeyAPI
from wechatpay_next.v2.aio_api.transfer.bank import BankAPI as AsyncBankAPI
from wechatpay_next.v2.api.papay.contract import ContractAPI
from wechatpay_next.v2.api.pay.order import OrderAPI, PartnerOrderAPI
from wechatpay_next.v2.api.sandbox.order import OrderAPI as SandboxOrderAPI
from wechatpay_next.v2.api.sandbox.sign_key import SignKeyAPI
from wechatpay_next.v2.api.transfer.bank import BankAPI

ROOT = Path(__file__).parent / "fixtures"
SAMPLES = [json.loads(s) for s in (ROOT / "v2-cases.jsonl").read_text().splitlines()]
PARTNERS = [
    json.loads(s) for s in (ROOT / "v2-partner-cases.jsonl").read_text().splitlines()
]
SANDBOX = json.loads((ROOT / "v2-sandbox.json").read_text())
KEY = "0123456789abcdef" * 2
CONFIG = {
    "app_id": "wxExample",
    "mch_id": "1900000001",
    "api_v2_key": KEY,
    "work_secret": "test-only",
}
HOST = "https://api.mch.weixin.qq.com"


CREDENTIALS = v2.Credentials(**CONFIG)


def bind(client, entry, *, asynchronous=False):
    module, cls, method = entry.rsplit(".", 2)
    if isinstance(client, v2.SandboxClient):
        module = "sandbox.order"
    suffix = "aio_api" if asynchronous else "api"
    entity = getattr(import_module(f"wechatpay_next.v2.{suffix}.{module}"), cls)
    return getattr(entity(client), method)


def digest(data, algo="MD5"):
    body = "&".join(f"{k}={v}" for k, v in sorted(data.items()) if k != "sign" and v)
    raw = (body + "&key=" + KEY).encode()
    return (
        (hashlib.md5(raw) if algo == "MD5" else hmac.new(KEY.encode(), raw, "sha256"))
        .hexdigest()
        .upper()
    )


def xml(fields, algorithm=None):
    root = ET.Element("xml")
    if algorithm:
        fields = {**fields, "sign": digest(fields, algorithm)}
    for k, v in fields.items():
        ET.SubElement(root, k).text = v
    return ET.tostring(root, encoding="utf-8")


def unpack(data):
    return {e.tag: e.text or "" for e in ET.fromstring(data)}


@pytest.fixture(scope="module")
def private():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def test_inventory():
    from wechatpay_next.v2 import client, credentials
    from wechatpay_next.v2.models import OrderQueryRequest, PartnerOrderQueryRequest

    assert credentials.Credentials is v2.Credentials
    assert client.Client is v2.Client and client.PartnerClient is v2.PartnerClient
    assert client.SandboxClient is v2.SandboxClient
    for old in ("AsyncClient", "AsyncPartnerClient", "AsyncSandboxClient"):
        assert not hasattr(v2, old) and not hasattr(client, old)
    assert "sub_mch_id" not in OrderQueryRequest.__annotations__
    assert "sub_mch_id" in PartnerOrderQueryRequest.__required_keys__
    assert len(PARTNERS) == len(PARTNER_ROUTES) == 32
    assert {r["name"] for r in PARTNERS} == set(PARTNER_ROUTES)
    assert set(PARTNER_ROUTES) <= {r["name"] for r in SAMPLES}
    catalog = json.loads((ROOT / "v2-partner-catalog.json").read_text())
    assert set(catalog["fixed"]) == {
        r["doc"] for r in PARTNERS if r["doc"] != "face"
    } | {"4011936651"}
    assert set(catalog["callback"]) == {
        "4011936650",
        "4011936652",
        "4011988376",
        "4011988378",
    }
    assert set(catalog["launch"]) == {
        "4011936643",
        "4011941437",
        "4011983201",
        "4016049199",
    }
    docs = {
        r["name"]: r["doc"]
        for r in map(
            json.loads,
            (ROOT.parents[1] / "spec/v2-partner.jsonl").read_text().splitlines(),
        )
    }
    assert docs == {r["name"]: r["doc"] for r in PARTNERS}
    assert len(SAMPLES) == 44
    assert {row["name"] for row in SAMPLES} == {
        k for k, v in ROUTES.items() if not v["sandbox"]
    }
    assert sum(r["sandbox"] for r in ROUTES.values()) == 4
    for row in SAMPLES + PARTNERS:
        route = (PARTNER_ROUTES if row.get("role") == "partner" else ROUTES)[
            row["name"]
        ]
        assert route["resource"] == row["resource"]
        assert route["role"] == row.get("role", "merchant")
        for key in ("profile", "cert", "algorithm", "response", "path"):
            assert route[key] == row[key]
        assert sorted(route["required"]) == sorted(row["required"])


def test_credentials_and_client_boundaries():
    assert not any(v in repr(CREDENTIALS) for v in CONFIG.values())
    with pytest.raises(FrozenInstanceError):
        CREDENTIALS.mch_id = "123"
    with pytest.raises(TypeError):
        v2.Client(**CONFIG)
    with pytest.raises(ConfigurationError):
        v2.Notifications(credentials=CONFIG)
    bindings = {
        v2.Client: (OrderAPI, AsyncOrderAPI),
        v2.PartnerClient: (PartnerOrderAPI, AsyncPartnerOrderAPI),
        v2.SandboxClient: (SignKeyAPI, AsyncSignKeyAPI),
    }
    for cls, entities in bindings.items():
        with pytest.raises(ConfigurationError):
            cls(credentials=CONFIG)
        client = object.__new__(cls)
        assert not hasattr(client, "pay") and not hasattr(client, "get_sign_key")
        for group in bindings.values():
            for entity in group:
                if entity in entities:
                    assert entity(client)._client is client
                else:
                    with pytest.raises(ConfigurationError):
                        entity(client)


def test_role_dispatch_and_merchant_boundaries():
    def unexpected(request):
        pytest.fail("Unexpected network request")

    with (
        httpx.Client(transport=httpx.MockTransport(unexpected)) as http,
        v2.Client(credentials=CREDENTIALS, http_client=http) as merchant,
        v2.PartnerClient(credentials=CREDENTIALS, http_client=http) as partner,
        v2.SandboxClient(credentials=CREDENTIALS, http_client=http) as sandbox,
    ):
        for op in set(ROUTES) - set(PARTNER_ROUTES):
            with pytest.raises(ConfigurationError, match="unavailable"):
                partner._build(op, {})
        for op, route in ROUTES.items():
            incompatible = merchant if route["sandbox"] else sandbox
            with pytest.raises(ConfigurationError, match="unavailable"):
                incompatible._build(op, {})
        with pytest.raises(RequestError):
            OrderAPI(merchant).query(out_trade_no="ORDER123", sub_mch_id="123")
        with pytest.raises(RequestError):
            PartnerOrderAPI(partner).query(out_trade_no="ORDER123")
        with pytest.raises(ConfigurationError):
            refund = next(x for x in PARTNERS if x["name"] == "secapi.pay.refund")
            bind(partner, refund["resource"])(**refund["params"])


def handler(case, private, requests, cert):
    def respond(req):
        requests.append(req)
        if (
            case["name"] == "mmpaysptrans.payBank"
            and req.url.path == "/risk/getpublickey"
        ):
            item = next(r for r in SAMPLES if r["name"] == "risk.getPublicKey")
        else:
            item = case
        assert cert == item["cert"]
        origin = (
            "https://payapp.weixin.qq.com"
            if item["profile"] == "face"
            else item.get("origin", HOST)
        )
        assert str(req.url).split("?")[0] == origin + item["path"]
        assert req.method == item.get("method", "POST")
        if req.method == "GET":
            assert (
                req.content == b""
                and b"%2B" in req.url.query
                and b"+" not in req.url.query
            )
            data = dict(parse_qsl(req.url.query.decode()))
        else:
            data = unpack(req.content)
        if item["name"] == "tools.shortUrl":
            assert data["long_url"] == quote(item["params"]["long_url"], safe="")
            data["long_url"] = item["params"]["long_url"]
        algorithm = item["algorithm"]
        if algorithm == "select":
            algorithm = "HMAC-SHA256" if req.method == "GET" else "MD5"
        assert data.get("sign_type") == (
            None if item["algorithm"] == "MD5" else algorithm
        )
        assert data["sign"] == digest(data, algorithm)
        assert data["mch_id"] == CONFIG["mch_id"]
        if item["profile"] == "merchantOnly":
            assert "appid" not in data
        else:
            assert (
                data["wxappid" if "redpacket" in item["profile"].lower() else "appid"]
                == CONFIG["app_id"]
            )
        for k, v in item["params"].items():
            if k in ("bank_no", "true_name"):
                assert k not in data
                raw = base64.b64decode(data["enc_" + k], validate=True)
                assert (
                    private.decrypt(
                        raw,
                        padding.OAEP(
                            mgf=padding.MGF1(hashes.SHA1()),
                            algorithm=hashes.SHA1(),
                            label=None,
                        ),
                    ).decode()
                    == v
                )
            elif isinstance(v, (dict, list)):
                assert json.loads(data[k]) == v
            else:
                assert data[k] == str(v)
        if item.get("fail"):
            return httpx.Response(200, content=xml({"return_code": "FAIL"}, algorithm))
        success = item["success"]
        if isinstance(success, str):
            body = success.encode()
            headers = {}
            if item["params"].get("tar_type") == "GZIP":
                headers["Digest"] = "SHA=" + hashlib.sha1(body).hexdigest()
                body = gzip.compress(body)
            return httpx.Response(200, content=body, headers=headers)
        if item["name"] == "risk.getPublicKey":
            success = {
                **success,
                "pub_key": private.public_key()
                .public_bytes(
                    serialization.Encoding.PEM, serialization.PublicFormat.PKCS1
                )
                .decode(),
            }
        extra = {"extra_field": "kept"}
        return httpx.Response(
            200,
            content=xml(
                {**success, **extra},
                algorithm if item["response"] == "signed" else None,
            ),
        )

    return respond


def check_result(case, result, client):
    if case["response"] == "bill":
        kind = "trade" if case["name"] == "pay.downloadBill" else "fund_flow"
        v2.validate_bill(kind, result)
        if case["params"].get("tar_type") == "GZIP":
            result = gzip.decompress(result)
        assert result.decode() == case["success"]
    else:
        assert result.extra_field == "kept"
        if case["name"] in ("pay.refundQuery", "papay.refundQuery"):
            assert v2.find_refund(result, out_refund_no="REF01")["refund_id"] == "5001"
            assert v2.find_refund(result, refund_id="other") is None
        if "receivers" in case["success"]:
            assert v2.parse_sharing_receivers(result)[0]["amount"] == 75
        if case["name"] == "mmpaymkttransfers.sendMiniProgramHb":
            packet = client.frontend.red_packet(result)
            assert "%3D" in packet["package"] and packet["paySign"].islower()
            with pytest.raises(RequestError):
                client.frontend.red_packet(result.model_copy())
        if case["name"] == "pay.contractOrder":
            assert (
                client.frontend.contract_payment(channel="jsapi", order=result)[
                    "signType"
                ]
                == "MD5"
            )
        if case["name"] == "papay.preEntrustWeb" and case.get("role") == "partner":
            papay = client.frontend.papay
            sub = case["params"]["sub_mch_id"]
            assert papay.app(result, sub_mch_id=sub)["path"] == result.miniprogram_path
            assert papay.legacy_app(result, "android", sub_mch_id=sub)["queryInfo"] == {
                "pre_entrustweb_id": result.pre_entrustweb_id
            }
            with pytest.raises(RequestError):
                papay.app(result, sub_mch_id="99")
            with pytest.raises(RequestError):
                papay.app(result, sub_mch_id=sub, sub_appid="different")
            with pytest.raises(SignatureError):
                papay.app(
                    result.model_copy(update={"miniprogram_path": "changed"}),
                    sub_mch_id=sub,
                )


@pytest.mark.parametrize(
    "case",
    SAMPLES + PARTNERS,
    ids=lambda r: r.get("role", "merchant") + "." + r["name"],
)
def test_routes(case, private):
    case = dict(case)
    requests = []
    ordinary = httpx.MockTransport(handler(case, private, requests, False))
    cert = httpx.MockTransport(handler(case, private, requests, True))
    merchant = case.get("role") != "partner"
    client_type = v2.Client if merchant else v2.PartnerClient
    error = TypeError if case["name"] == "risk.getPublicKey" else RequestError

    async def execute(first, second):
        async with (
            httpx.AsyncClient(transport=ordinary) as a,
            httpx.AsyncClient(transport=cert) as b,
        ):
            async with client_type(
                credentials=CREDENTIALS,
                http_client=first,
                certificate_client=second,
                async_http_client=a,
                async_certificate_client=b,
            ) as client:
                method = bind(client, case["resource"])
                call = bind(client, case["resource"], asynchronous=True)
                assert inspect.signature(call) == inspect.signature(method)
                assert inspect.iscoroutinefunction(call)
                fields = dict(case["params"])
                if case["name"] == "mmpaysptrans.payBank":
                    fields["public_key"] = BankAPI(client).get_public_key()
                    with pytest.raises(RequestError):
                        method(
                            **{
                                **fields,
                                "public_key": fields["public_key"].model_copy(),
                            }
                        )
                    async with v2.Client(
                        credentials=CREDENTIALS, async_certificate_client=b
                    ) as other:
                        with pytest.raises(RequestError):
                            await AsyncBankAPI(other).create(**fields)
                before = len(requests)
                with pytest.raises(error):
                    method(**{**fields, **case["invalid"]})
                with pytest.raises(error):
                    method(**fields, nonce_str="forbidden")
                with pytest.raises(error):
                    await call(**{**fields, **case["invalid"]})
                assert len(requests) == before
                result = method(**fields)
                check_result(case, result, client)
                actual = await call(**fields)
                check_result(case, actual, client)
                assert type(actual) is type(result)
                assert len(requests) == before + 2
                if case["name"] == "mmpaysptrans.payBank":
                    fields["public_key"] = await AsyncBankAPI(client).get_public_key()
                count = len(requests)
                case["fail"] = True
                with pytest.raises(v2.V2APIError) as caught:
                    method(**fields)
                assert caught.value.signed and len(requests) == count + 1
                with pytest.raises(v2.V2APIError) as caught:
                    await call(**fields)
                assert caught.value.signed and len(requests) == count + 2
            assert not a.is_closed and not b.is_closed
            assert not first.is_closed and not second.is_closed
            with pytest.raises(ConfigurationError):
                method(**fields)
            with pytest.raises(ConfigurationError):
                await call(**fields)

    with (
        httpx.Client(transport=ordinary) as first,
        httpx.Client(transport=cert) as second,
    ):
        asyncio.run(execute(first, second))


def test_sandbox(monkeypatch):
    monkeypatch.setattr("secrets.token_hex", lambda size: SANDBOX["nonce"])
    seen = []
    negative = "MICROPAY_USERPAYING"

    def mock(cert):
        def respond(req):
            kind = ("open", "micropay", "get", "reverse")[len(seen) % 4]
            seen.append(kind)
            row = SANDBOX[kind]
            assert (
                cert == row["cert"]
                and req.method == "POST"
                and str(req.url) == HOST + row["target"]
            )
            assert req.headers.get("Wechatpay-Negative-Test") == (
                negative if kind in ("get", "micropay") else None
            )
            assert unpack(req.content) == {k: str(v) for k, v in row["request"].items()}
            return httpx.Response(200, content=row["response"].encode())

        return httpx.MockTransport(respond)

    fields = {
        "micro_pay": SANDBOX["micropay"]["params"],
        "order_query": SANDBOX["get"]["params"],
        "reverse": SANDBOX["reverse"]["params"],
    }
    with (
        httpx.Client(transport=mock(False)) as a,
        httpx.Client(transport=mock(True)) as b,
        v2.SandboxClient(
            credentials=CREDENTIALS,
            http_client=a,
            certificate_client=b,
            negative_test=negative,
        ) as client,
    ):
        assert not hasattr(SandboxOrderAPI(client), "create")
        assert not hasattr(client, "pay")
        with pytest.raises(ConfigurationError):
            SandboxOrderAPI(client).query(out_trade_no="X")
        SignKeyAPI(client).initialize()
        with pytest.raises(RequestError):
            SandboxOrderAPI(client).query(out_trade_no="X")
        with pytest.raises(RequestError):
            SandboxOrderAPI(client).query(**fields["order_query"], sub_mch_id="123")
        assert SandboxOrderAPI(client).micro_pay(**fields["micro_pay"]).sandbox
        assert (
            SandboxOrderAPI(client).query(**fields["order_query"]).trade_state
            == "SUCCESS"
        )
        assert SandboxOrderAPI(client).reverse(**fields["reverse"]).sandbox

    async def run():
        async with (
            httpx.AsyncClient(transport=mock(False)) as a,
            httpx.AsyncClient(transport=mock(True)) as b,
            v2.SandboxClient(
                credentials=CREDENTIALS,
                async_http_client=a,
                async_certificate_client=b,
                negative_test=negative,
            ) as client,
        ):
            await AsyncSignKeyAPI(client).initialize()
            with pytest.raises(RequestError):
                await AsyncSandboxOrderAPI(client).query(out_trade_no="A@B123")
            assert (
                await AsyncSandboxOrderAPI(client).micro_pay(**fields["micro_pay"])
            ).sandbox
            assert (
                await AsyncSandboxOrderAPI(client).query(**fields["order_query"])
            ).trade_state == "SUCCESS"
            assert (
                await AsyncSandboxOrderAPI(client).reverse(**fields["reverse"])
            ).sandbox

    asyncio.run(run())
    assert len(seen) == 8


@pytest.mark.parametrize("async_init", [False, True])
def test_shared_sandbox_key(monkeypatch, async_init):
    monkeypatch.setattr("secrets.token_hex", lambda size: SANDBOX["nonce"])
    seen = []

    def respond(request):
        row = SANDBOX["get" if seen else "open"]
        seen.append(request.url.path)
        assert request.url.path == row["target"]
        assert unpack(request.content) == row["request"]
        return httpx.Response(200, content=row["response"].encode())

    async def run(sync):
        async with (
            httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http,
            v2.SandboxClient(
                credentials=CREDENTIALS, http_client=sync, async_http_client=http
            ) as client,
        ):
            params = SANDBOX["get"]["params"]
            if async_init:
                await AsyncSignKeyAPI(client).initialize()
                result = SandboxOrderAPI(client).query(**params)
                with pytest.raises(ConfigurationError):
                    SignKeyAPI(client).initialize()
            else:
                SignKeyAPI(client).initialize()
                result = await AsyncSandboxOrderAPI(client).query(**params)
                with pytest.raises(ConfigurationError):
                    await AsyncSignKeyAPI(client).initialize()
            assert result.sandbox and result.trade_state == "SUCCESS"

    with httpx.Client(transport=httpx.MockTransport(respond)) as sync:
        asyncio.run(run(sync))
    assert len(seen) == 2


def test_owned_pools(monkeypatch):
    created = {}
    loaded = []
    sent = []
    paths = ("synthetic.pem", "synthetic-key.pem")

    def load_chain(context, cert, key, *, password):
        assert (cert, key) == paths and password == b""
        loaded.append(context)

    def instrument(cls, mode):
        init = cls.__init__

        def tracked(pool, **kwargs):
            assert kwargs["trust_env"] is False
            verify = kwargs["verify"]
            cert = verify is not True
            if cert:
                assert verify is loaded[0]
            assert (mode, cert) not in created
            created[mode, cert] = pool
            op = "secapi.pay.reverse" if cert else "pay.orderQuery"
            item = next(r for r in SAMPLES if r["name"] == op)
            kwargs["transport"] = httpx.MockTransport(handler(item, None, sent, cert))
            init(pool, **kwargs)

        monkeypatch.setattr(cls, "__init__", tracked)

    monkeypatch.setattr(ssl.SSLContext, "load_cert_chain", load_chain)
    instrument(httpx.Client, "sync")
    instrument(httpx.AsyncClient, "async")

    async def run():
        async with v2.Client(credentials=CREDENTIALS, certificate=paths) as client:
            sync, aio = OrderAPI(client), AsyncOrderAPI(client)
            assert not created
            sync.query(out_trade_no="ORDER123")
            assert set(created) == {("sync", False)}
            await aio.reverse(out_trade_no="ORDER123")
            assert set(created) == {("sync", False), ("async", True)}
            with pytest.raises(ConfigurationError, match="aclose"):
                client.close()
            assert all(not p.is_closed for p in created.values())
            sync.reverse(out_trade_no="ORDER123")
            await aio.query(out_trade_no="ORDER123")
            await aio.reverse(out_trade_no="ORDER123")
            assert len(created) == 4 and len(sent) == 5 and len(loaded) == 1
        assert all(p.is_closed for p in created.values())
        await client.aclose()
        client.close()
        with pytest.raises(ConfigurationError):
            await aio.query(out_trade_no="ORDER123")

    asyncio.run(run())


def test_sync_scope_and_injected_pools():
    def unexpected(request):
        pytest.fail("Incorrect V2 transport selected")

    transport = httpx.MockTransport(unexpected)

    async def run(sync):
        async with httpx.AsyncClient(transport=transport) as aio:
            for options in (
                {"async_http_client": sync},
                {"http_client": aio},
                {"certificate_client": aio},
                {"async_certificate_client": sync},
                {"http_client": sync, "certificate_client": sync},
                {"async_http_client": aio, "async_certificate_client": aio},
                {"certificate": ("a", "b"), "certificate_client": sync},
                {"certificate": ("a", "b"), "async_certificate_client": aio},
            ):
                with pytest.raises(ConfigurationError):
                    v2.Client(credentials=CREDENTIALS, **options)
            with v2.Client(credentials=CREDENTIALS, async_http_client=aio) as client:
                with pytest.raises(ConfigurationError, match="async with"):
                    await AsyncOrderAPI(client).query(out_trade_no="ORDER123")
            client.close()
            async with v2.Client(
                credentials=CREDENTIALS, certificate_client=sync, async_http_client=aio
            ) as client:
                with pytest.raises(ConfigurationError, match="certificate"):
                    await AsyncOrderAPI(client).reverse(out_trade_no="ORDER123")
            async with v2.Client(
                credentials=CREDENTIALS, async_certificate_client=aio, http_client=sync
            ) as client:
                with pytest.raises(ConfigurationError, match="certificate"):
                    OrderAPI(client).reverse(out_trade_no="ORDER123")
            assert not sync.is_closed and not aio.is_closed

    with httpx.Client(transport=transport) as sync:
        asyncio.run(run(sync))


@pytest.mark.parametrize(
    "status,reply,error",
    [
        (302, b"", TransportError),
        (200, b"<xml><return_code>SUCCESS</return_code></xml>", SignatureError),
        (200, b"<xml><return_code>FAIL</return_code><sign/></xml>", SignatureError),
        (
            200,
            b"<xml><return_code>FAIL</return_code><err_code>PAYERROR</err_code></xml>",
            v2.V2APIError,
        ),
        (200, b"<xml><a/><a/></xml>", ResponseError),
        (
            200,
            b'<!DOCTYPE xml [<!ENTITY e "x">]><xml><foo>&e;</foo></xml>',
            ResponseError,
        ),
        (200, b"<xml><a><b/></a></xml>", ResponseError),
        (200, b"<xml><a key='2'/></xml>", ResponseError),
    ],
)
def test_failures(status, reply, error):
    count = []

    def respond(req):
        count.append(1)
        return httpx.Response(
            status, content=reply, headers={"Location": "https://other.example"}
        )

    with (
        httpx.Client(
            transport=httpx.MockTransport(respond), follow_redirects=True
        ) as http,
        v2.Client(credentials=CREDENTIALS, http_client=http) as client,
    ):
        with pytest.raises(ConfigurationError):
            OrderAPI(client).reverse(out_trade_no="T1")
        with pytest.raises(error):
            OrderAPI(client).close(out_trade_no="ORDER1")
    assert count == [1]


def test_notifications():
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives.padding import PKCS7

    credentials = v2.Credentials(**CONFIG, sign_type="HMAC-SHA256")
    with (
        v2.Client(credentials=credentials) as client,
        v2.PartnerClient(credentials=credentials) as partner,
    ):
        callback = client.notifications
        base = dict(
            return_code="SUCCESS",
            appid=CONFIG["app_id"],
            mch_id=CONFIG["mch_id"],
            nonce_str="test",
        )
        order = dict(out_trade_no="order", transaction_id="wx", total_fee="101")
        payment = dict(
            **base,
            **order,
            cash_fee="100",
            coupon_fee="1",
            trade_type="JSAPI",
            openid="test",
            result_code="SUCCESS",
            promotion_detail=json.dumps(
                [{"promotion_id": "id", "activity_id": "a", "amount": 1}]
            ),
        )
        raw = xml(payment, "HMAC-SHA256")
        assert v2.parse_promotions(callback.parse("payment", raw))[0]["amount"] == 1
        assert (
            callback.parse("contract_payment", xml(payment, "MD5")).total_fee == "101"
        )
        with pytest.raises(SignatureError):
            callback.parse("payment", xml(payment, "MD5"))
        with pytest.raises(SignatureError):
            callback.parse("payment", raw.replace(b"101", b"102"))
        with pytest.raises(ResponseError):
            callback.parse("payment", xml({**payment, "cash_fee": "0"}, "HMAC-SHA256"))
        with pytest.raises(RequestError):
            callback.parse("payment", raw, sub_mch_id="99")
        with pytest.raises(ResponseError):
            partner.notifications.parse("payment", raw, sub_mch_id="99")
        with pytest.raises(ResponseError):
            callback.parse("payment", xml({**payment, "mch_id": "1"}, "HMAC-SHA256"))
        inner = (
            xml(
                dict(
                    **order,
                    refund_fee="99",
                    refund_id="rid",
                    out_refund_no="refund",
                    refund_status="SUCCESS",
                )
            )
            .replace(b"<xml>", b"<root>")
            .replace(b"</xml>", b"</root>")
        )
        padder = PKCS7(128).padder()
        cipher = Cipher(
            algorithms.AES(hashlib.md5(KEY.encode()).hexdigest().encode()), modes.ECB()
        ).encryptor()
        encrypted = (
            cipher.update(padder.update(inner) + padder.finalize()) + cipher.finalize()
        )
        fields = dict(
            **base, req_info=base64.b64encode(encrypted).decode(), sub_mch_id="99"
        )
        with pytest.raises(RequestError):
            callback.parse("refund", xml(fields), sub_mch_id="99")
        for receiver in (
            partner.notifications,
            v2.Notifications(credentials=credentials),
        ):
            assert (
                receiver.parse("refund", xml(fields), sub_mch_id="99").refund_id
                == "rid"
            )
            with pytest.raises(ResponseError):
                receiver.parse(
                    "refund", xml({**fields, "req_info": "broken"}), sub_mch_id="99"
                )
        assert unpack(callback.acknowledge())["return_code"] == "SUCCESS"
        assert unpack(callback.reject())["return_code"] == "FAIL"


def test_local_roles():
    def check(merchant, partner):
        app = {"channel": "app", "prepay_id": "wx123"}
        with pytest.raises(TypeError):
            merchant.frontend.payment(**app, sub_mch_id="99")
        with pytest.raises(RequestError):
            partner.frontend.payment(**app)
        params = partner.frontend.payment(**app, sub_mch_id="99", sub_appid="wxSub")
        assert params["partnerid"] == "99" and params["appid"] == "wxSub"
        assert params["sign"] == digest(params)
        assert not hasattr(partner.frontend, "red_packet")
        with pytest.raises(RequestError):
            partner.notifications.parse("payment", b"")
        with pytest.raises(RequestError):
            merchant.notifications.parse("payment", b"", sub_mch_id="99")
        payment = {
            "appid": CONFIG["app_id"],
            "mch_id": CONFIG["mch_id"],
            "sub_mch_id": "99",
            "sub_appid": "wxSub",
            "return_code": "SUCCESS",
            "result_code": "SUCCESS",
            "out_trade_no": "ORDER123",
            "transaction_id": "TX123",
            "total_fee": "101",
            "cash_fee": "101",
            "trade_type": "JSAPI",
            "nonce_str": "test",
            "openid": "test",
        }
        raw = xml(payment, "MD5")
        result = partner.notifications.parse(
            "payment", raw, sub_mch_id="99", sub_app_id="wxSub"
        )
        assert result.transaction_id == "TX123"
        with pytest.raises(ResponseError):
            partner.notifications.parse("payment", raw, sub_mch_id="98")
        with pytest.raises(ResponseError):
            merchant.notifications.parse("payment", raw)

    with (
        v2.Client(credentials=CREDENTIALS) as merchant,
        v2.PartnerClient(credentials=CREDENTIALS) as partner,
    ):
        check(merchant, partner)

    async def run():
        async with (
            v2.Client(credentials=CREDENTIALS) as merchant,
            v2.PartnerClient(credentials=CREDENTIALS) as partner,
        ):
            check(merchant, partner)

    asyncio.run(run())


@pytest.mark.parametrize(
    "case",
    [
        json.loads(line)
        for line in (ROOT / "v2-papay-notifications.jsonl").read_text().splitlines()
    ],
)
def test_papay_notification(case):
    with v2.Client(credentials=CREDENTIALS) as client:
        event = client.notifications.parse(case["scenario"], case["raw"].encode())
        assert event.model_dump() == case["data"]
        with pytest.raises(SignatureError):
            client.notifications.parse(
                case["scenario"],
                case["raw"].replace("1900000001", "1900000002").encode(),
            )
    fields = {**case["data"], "sub_mch_id": "99"}
    fields.pop("sign", None)
    if case["scenario"] == "papay_payment":
        fields["sub_appid"] = "wxSub"
    raw = xml(fields, "MD5")
    with v2.PartnerClient(credentials=CREDENTIALS) as partner:
        receiver = partner.notifications
        event = receiver.parse(case["scenario"], raw, sub_mch_id="99")
        assert event.contract_id == fields["contract_id"]
        with pytest.raises(ResponseError):
            receiver.parse(case["scenario"], raw, sub_mch_id="98")
        with pytest.raises(RequestError):
            receiver.parse("contract_payment", raw, sub_mch_id="99")


@pytest.mark.parametrize(
    "case",
    [
        json.loads(line)
        for line in (ROOT / "v2-papay-launches.jsonl").read_text().splitlines()
    ],
)
def test_papay_launch(case, monkeypatch):
    monkeypatch.setattr("time.time", lambda: case.get("timestamp", 0))
    with v2.Client(
        credentials=v2.Credentials(**CONFIG, sign_type=case.get("algorithm"))
    ) as client:
        papay = client.frontend.papay
        channel = case["channel"]
        if channel in ("ios", "android", "app"):
            order = v2.Result.model_validate(case["params"])
            actual = (
                papay.app(order)
                if channel == "app"
                else papay.legacy_app(order, channel)
            )
        else:
            actual = getattr(papay, channel)(**case["params"])
        assert actual == case["result"]


def test_local_launches():
    with v2.Client(credentials=CREDENTIALS) as client:
        front = client.frontend
        for channel in ("jsapi", "miniapp", "app"):
            params = front.payment(channel=channel, prepay_id="wx123")
            if channel == "app":
                assert params["sign"] == digest(params)
            else:
                sig = params.pop("paySign")
                assert sig == digest({"appId": CONFIG["app_id"], **params})
        for channel in ("jsapi", "miniapp", "miniapp_legacy", "app"):
            params = front.score_detail(
                channel=channel, service_id="1" * 32, out_order_no="order"
            )
            fields = params.get("extraData") or dict(
                parse_qsl(params.get("query") or params["queryString"])
            )
            assert fields["sign"] == digest(fields, "HMAC-SHA256")
        coupon = dict(stock_id="stock", out_request_no="issue1")
        grant = front.coupon_plugin(coupons=[coupon])
        assert grant["sign"] == digest(
            dict(
                stock_id0="stock",
                out_request_no0="issue1",
                send_coupon_merchant=CONFIG["mch_id"],
            ),
            "HMAC-SHA256",
        )
        with pytest.raises(RequestError):
            front.coupon_plugin(coupons=[coupon, coupon])
        url = front.coupon_url(**coupon, open_id="user")
        fields = dict(parse_qsl(url.split("?")[1].split("#")[0]))
        assert fields["sign"] == digest(fields, "HMAC-SHA256")


def test_bills():
    valid = """记账时间,收支类型,收支金额（元）,资金流水单号,微信支付业务单号
`2026-01-01 08:00:00,`收入,`12.32,`a,`b
资金流水总笔数,收入笔数,收入金额,支出笔数,支出金额
`1,`1,`12.32,`0,`0"""
    v2.validate_bill("fund_flow", gzip.compress(valid.encode()))
    with pytest.raises(ResponseError):
        v2.validate_bill("fund_flow", valid.replace("12.32", "12.33", 1).encode())
    with pytest.raises(ResponseError):
        v2.validate_bill(
            "fund_flow", gzip.compress(valid.encode()), max_output_bytes=20
        )
    trade = """交易时间,商户号,微信订单号,商户订单号,应结订单金额,手续费,订单金额
2026-01-01 08:00:00,1,wx1,t1,1.01,0.01,1.02
总交易单数,应结订单总金额,退款总金额,充值券退款总金额,手续费总金额,订单总金额,申请退款总金额
1,1.01,0,0,0.01,1.02,0"""
    v2.validate_bill("trade", trade.encode())


def test_v2_response_binding_and_ambiguity():
    base = {
        "return_code": "SUCCESS",
        "result_code": "SUCCESS",
        "appid": CONFIG["app_id"],
        "mch_id": CONFIG["mch_id"],
        "nonce_str": "response",
    }
    query = {
        **base,
        "out_trade_no": "ORDER123",
        "trade_state": "NOTPAY",
        "sub_mch_id": "900",
    }
    replies = [
        xml(query, "HMAC-SHA256"),
        xml({**query, "sub_mch_id": "901"}, "HMAC-SHA256"),
        xml({**query, "out_trade_no": "OTHER"}, "HMAC-SHA256"),
        xml(query, "MD5"),
        xml(
            {**base, "result_code": "FAIL", "recall": "N", "err_code": "USERPAYING"},
            "HMAC-SHA256",
        ),
        xml(
            {
                "return_code": "SUCCESS",
                "result_code": "SUCCESS",
                "redirect_url": "https://example.test/",
            }
        ),
        xml({"return_code": "SUCCESS", "result_code": "SUCCESS", "sign": "INVALID"}),
    ]
    attempts = []

    def send(request):
        attempts.append(request.url.path)
        if not replies:
            raise httpx.ReadTimeout("test")
        return httpx.Response(200, content=replies.pop(0))

    with (
        httpx.Client(transport=httpx.MockTransport(send)) as http,
        v2.PartnerClient(
            credentials=v2.Credentials(**CONFIG, sign_type="HMAC-SHA256"),
            http_client=http,
        ) as partner,
        v2.Client(
            credentials=v2.Credentials(**CONFIG, sign_type="HMAC-SHA256"),
            http_client=http,
        ) as client,
    ):
        opts = {"out_trade_no": "ORDER123", "sub_mch_id": "900"}
        assert PartnerOrderAPI(partner).query(**opts).trade_state == "NOTPAY"
        for error in (ResponseError, ResponseError, SignatureError):
            with pytest.raises(error):
                PartnerOrderAPI(partner).query(**opts)
        with pytest.raises(v2.V2APIError) as failure:
            OrderAPI(client).query(out_trade_no="ORDER123")
        assert (
            failure.value.signed
            and failure.value.code == "USERPAYING"
            and failure.value.recall == "N"
        )
        params = next(r for r in SAMPLES if r["name"] == "papay.h5EntrustWeb")["params"]
        for error in (ResponseError, SignatureError):
            with pytest.raises(error):
                ContractAPI(client).h5_entrust_web(**params)
        with pytest.raises(TransportError):
            OrderAPI(client).close(out_trade_no="ORDER123")
        assert attempts.count("/pay/closeorder") == 1


def _call_v2(
    asynchronous,
    resource,
    fields,
    respond,
    *,
    closed_pool=None,
    credentials=CREDENTIALS,
):
    """Exercise the same public call with independent regular and mTLS pools."""
    transport = httpx.MockTransport(respond)
    partner = ".Partner" in resource
    client_type = v2.PartnerClient if partner else v2.Client

    async def run():
        async with (
            httpx.AsyncClient(transport=transport) as regular,
            httpx.AsyncClient(transport=transport) as cert,
            client_type(
                credentials=credentials,
                async_http_client=regular,
                async_certificate_client=cert,
            ) as c,
        ):
            if closed_pool is not None:
                await (cert if closed_pool == "cert" else regular).aclose()
            return await bind(c, resource, asynchronous=True)(**fields)

    if asynchronous:
        return asyncio.run(run())
    with (
        httpx.Client(transport=transport) as regular,
        httpx.Client(transport=transport) as cert,
        client_type(
            credentials=credentials, http_client=regular, certificate_client=cert
        ) as c,
    ):
        if closed_pool is not None:
            (cert if closed_pool == "cert" else regular).close()
        return bind(c, resource)(**fields)


def _call_v2_case(asynchronous, row, params, success):
    case = {**row, "params": params, "success": success}
    respond = handler(case, None, [], row["cert"])
    return _call_v2(asynchronous, row["resource"], params, respond)


def _unexpected_request(*args, **kwargs):
    pytest.fail("Invalid fields reached signing or transport")


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("samples", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
@pytest.mark.parametrize(
    "operation",
    ["pay.orderQuery", "pay.closeOrder", "secapi.pay.refund", "pay.refundQuery"],
)
def test_purchase_number(asynchronous, samples, operation, monkeypatch):
    row = next(x for x in samples if x["name"] == operation)
    fields = dict(row["params"])
    if operation == "pay.refundQuery":
        fields.pop("out_refund_no")
    for number in ("Ab_-|*", "1" * 32):
        ids = {"out_trade_no": number}
        if operation == "secapi.pay.refund":
            ids["out_refund_no"] = "R@1"
        reply = dict(row["success"])
        if operation != "pay.closeOrder":
            reply.update(ids)
        result = _call_v2_case(asynchronous, row, {**fields, **ids}, reply)
        assert result.result_code == "SUCCESS"
        if operation != "pay.closeOrder":
            assert result.out_trade_no == number

    monkeypatch.setattr("wechatpay_next.v2._request.sign", _unexpected_request)
    for number in ("x", "12345", "1" * 33, "A@B123", "A汉B123"):
        params = {**fields, "out_trade_no": number}
        with pytest.raises(RequestError):
            _call_v2(asynchronous, row["resource"], params, _unexpected_request)


PAP_OPERATIONS = ("papay.orderQuery", "papay.refund", "papay.refundQuery")


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("samples", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
def test_papay_order_lifecycle(asynchronous, samples):
    cases = {row["name"]: row for row in samples}
    apply = cases["pay.papPayApply"]
    for number in ("P", "P123", "PAP001", "A_-|*B", "1" * 32, "P@P001"):
        if "@" not in number:
            fields = {**apply["params"], "out_trade_no": number}
            result = _call_v2_case(asynchronous, apply, fields, apply["success"])
            assert result.result_code == "SUCCESS"
        for name in PAP_OPERATIONS:
            row = cases[name]
            fields = {**row["params"], "out_trade_no": number}
            reply = {**row["success"], "out_trade_no": number}
            result = _call_v2_case(asynchronous, row, fields, reply)
            assert result.out_trade_no == number

    fields = {**apply["params"], "out_trade_no": "P123"}
    accepted = {**apply["success"], "result_code": "FAIL", "err_code": "ORDER_ACCEPTED"}
    requests = []
    respond = handler(
        {**apply, "params": fields, "success": accepted}, None, requests, False
    )
    with pytest.raises(v2.V2APIError) as caught:
        _call_v2(asynchronous, apply["resource"], fields, respond)
    assert caught.value.signed and caught.value.code == "ORDER_ACCEPTED"
    assert len(requests) == 1

    # A pending order may have neither a transaction ID nor payment details.
    query = cases["papay.orderQuery"]
    pending = {**apply["success"], "out_trade_no": "P123", "trade_state": "ACCEPT"}
    fields = {k: v for k, v in query["params"].items() if k != "sub_appid"}
    fields["out_trade_no"] = "P123"
    result = _call_v2_case(asynchronous, query, fields, pending)
    assert result.trade_state == "ACCEPT"


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("samples", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
@pytest.mark.parametrize("operation", PAP_OPERATIONS)
def test_papay_boundaries(asynchronous, samples, operation, monkeypatch):
    row = next(x for x in samples if x["name"] == operation)
    fields = row["params"]
    reply = row["success"]
    partner = samples is PARTNERS

    def signed_request(request):
        payload = unpack(request.content)
        expected = {k: str(v) for k, v in fields.items()}
        expected.update(appid=CONFIG["app_id"], mch_id=CONFIG["mch_id"])
        algorithm = (
            "MD5" if partner and operation == "papay.orderQuery" else "HMAC-SHA256"
        )
        if algorithm != "MD5":
            expected["sign_type"] = algorithm
        assert len(payload["nonce_str"]) == 32
        expected["nonce_str"] = payload["nonce_str"]
        assert payload == {**expected, "sign": digest(expected, algorithm)}
        return httpx.Response(200, content=xml(reply, algorithm))

    result = _call_v2(
        asynchronous,
        row["resource"],
        fields,
        signed_request,
        credentials=v2.Credentials(**CONFIG, sign_type="HMAC-SHA256"),
    )
    assert result.out_trade_no == fields["out_trade_no"]
    with pytest.raises(SignatureError):
        _call_v2(
            asynchronous,
            row["resource"],
            fields,
            lambda _: httpx.Response(200, content=xml(reply)),
        )

    # A valid signature cannot make a receipt for another order or sub-merchant valid.
    changes = [{"out_trade_no": "other"}, {"sub_mch_id": "99"}, {"cash_fee": "101"}]
    if partner:
        changes.append({"sub_appid": "wxOther"})
    if operation == "papay.orderQuery":
        changes.extend([{"transaction_id": ""}, {"time_end": ""}, {"trade_type": ""}])
        if partner:
            changes.append({"openid": ""})
    elif operation == "papay.refund":
        changes.extend([{"refund_fee": "49"}, {"out_refund_no": "other"}])
        with pytest.raises(ConfigurationError):
            _call_v2(
                asynchronous,
                row["resource"],
                fields,
                _unexpected_request,
                closed_pool="cert",
            )
    else:
        changes.append({"refund_count": "2"})
        by_id = {k: v for k, v in fields.items() if k not in ("out_trade_no", "offset")}
        with pytest.raises(ResponseError):
            _call_v2_case(asynchronous, row, {**by_id, "refund_id": "other"}, reply)
    for change in changes:
        with pytest.raises(ResponseError):
            _call_v2_case(asynchronous, row, fields, {**reply, **change})

    monkeypatch.setattr("wechatpay_next.v2._request.sign", _unexpected_request)
    incompatible = dict(fields)
    if partner:
        incompatible.pop("sub_mch_id")
        incompatible.pop("sub_appid")
    else:
        incompatible["sub_mch_id"] = "99"
    bad = ["", "x" * 33, "P?1", "代扣", None, False]
    invalid_fields = [{**fields, "out_trade_no": n} for n in bad]
    for invalid in [incompatible, *invalid_fields]:
        with pytest.raises(RequestError):
            _call_v2(asynchronous, row["resource"], invalid, _unexpected_request)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("samples", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
@pytest.mark.parametrize(
    "operation",
    [
        "secapi.pay.profitSharing",
        "secapi.pay.multiProfitSharing",
        "pay.profitSharingQuery",
    ],
)
def test_sharing_receiver_format(asynchronous, samples, operation):
    row = next(x for x in samples if x["name"] == operation)
    receiver = json.loads(row["success"]["receivers"])[0]
    query = operation == "pay.profitSharingQuery"
    direct = samples is SAMPLES and not query
    field, alias = (
        ("receiver_account", "account") if direct else ("account", "receiver_account")
    )
    iso, compact = "2026-12-01T12:34:56.000+08:00", "20261201123456"
    assert alias not in receiver and receiver[field] == "1900000109"
    assert receiver["finish_time"] == (iso if direct else compact)

    def call(item):
        success = {
            **row["success"],
            "receivers": json.dumps([item], ensure_ascii=False),
        }
        return _call_v2_case(asynchronous, row, row["params"], success)

    result = call(receiver)
    assert v2.parse_sharing_receivers(result) == [
        {**receiver, "account": receiver[field]}
    ]
    assert json.loads(result.receivers) == [receiver]
    if direct:
        utc = "2026-12-01T04:34:56.1Z"
        adapted = call({**receiver, "finish_time": utc})
        assert v2.parse_sharing_receivers(adapted)[0]["finish_time"] == utc
    wrong_key = receiver.copy()
    wrong_key[alias] = wrong_key.pop(field)
    for bad in (
        wrong_key,
        {**receiver, alias: "1900000800"},
        {**receiver, "finish_time": compact if direct else iso},
        {**receiver, "finish_time": iso.replace("T", " ")},
        {
            **receiver,
            "finish_time": "2026-02-30T12:34:56Z" if direct else "20260230123456",
        },
        {**receiver, "receiver_mchid": "1900000800"},
        {**receiver, "amount": False},
        {**receiver, "result": "PENDING"},
    ):
        with pytest.raises(ResponseError):
            call(bad)
        with pytest.raises(ResponseError):
            v2.parse_sharing_receivers(
                result.model_copy(update={"receivers": json.dumps([bad])})
            )

    minimal = {k: v for k, v in receiver.items() if k not in ("amount", "description")}
    if query:
        assert v2.parse_sharing_receivers(call(minimal)) == [minimal]
    else:
        for bad in (minimal, {**receiver, "amount": receiver["amount"] + 1}):
            with pytest.raises(ResponseError):
                call(bad)


@pytest.mark.parametrize("asynchronous", [False, True])
def test_partner_sharing_payer(asynchronous):
    def send(request):
        seen.append(request.url.path)
        return httpx.Response(200, content=xml({"return_code": "FAIL"}, "HMAC-SHA256"))

    seen = []
    for op in ("secapi.pay.profitSharing", "secapi.pay.multiProfitSharing"):
        row = next(x for x in PARTNERS if x["name"] == op)
        fields = row["params"]
        for account in (fields["sub_mch_id"], CONFIG["mch_id"]):
            payload = {
                **fields,
                "receivers": [{**fields["receivers"][0], "account": account}],
            }
            allowed = op.endswith("multiProfitSharing") or account == CONFIG["mch_id"]
            with pytest.raises(v2.V2APIError if allowed else RequestError):
                _call_v2(asynchronous, row["resource"], payload, send)
    assert (
        seen == ["/secapi/pay/profitsharing"] + ["/secapi/pay/multiprofitsharing"] * 2
    )


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    "operation", ["pay.profitSharingAddReceiver", "pay.profitSharingRemoveReceiver"]
)
def test_partner_brand_receiver(asynchronous, operation):
    row = next(x for x in PARTNERS if x["name"] == operation)
    brand = "1900000333"
    receiver = dict(row["params"]["receiver"])
    if operation == "pay.profitSharingAddReceiver":
        receiver["relation_type"] = "PLATFORM"
    fields = {"receiver": receiver, "brand_mch_id": brand}
    reply = {**row["success"], "brand_mch_id": brand}
    del reply["sub_mch_id"]
    seen = []

    def send(request):
        seen.append(unpack(request.content))
        return httpx.Response(200, content=xml(reply, "HMAC-SHA256"))

    for invalid in (
        {"receiver": fields["receiver"]},
        {**fields, "sub_mch_id": "99"},
        {**fields, "sub_appid": "wxSub"},
    ):
        with pytest.raises(RequestError):
            _call_v2(asynchronous, row["resource"], invalid, send)
    assert not seen
    result = _call_v2(asynchronous, row["resource"], fields, send)
    assert result.brand_mch_id == seen[0]["brand_mch_id"] == brand
    assert "sub_mch_id" not in seen[0]
    reply["brand_mch_id"] = "99"
    with pytest.raises(ResponseError):
        _call_v2(asynchronous, row["resource"], fields, send)
    del reply["brand_mch_id"]
    reply["sub_mch_id"] = "99"
    with pytest.raises(ResponseError):
        _call_v2(asynchronous, row["resource"], fields, send)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("compressed", [False, True])
def test_fund_flow_integrity(asynchronous, compressed):
    sample = next(x for x in SAMPLES if x["name"] == "pay.downloadFundFlow")
    fields = dict(sample["params"])
    if not compressed:
        del fields["tar_type"]
    rows = sample["success"].splitlines()

    def call(lines, kind="valid"):
        data = "\n".join(lines).encode()
        raw = gzip.compress(data) if compressed else data
        digest = "SHA=" + hashlib.sha1(data).hexdigest()
        headers = {
            "valid": {"Digest": digest},
            "raw": {"Digest": "SHA=" + hashlib.sha1(raw).hexdigest()},
            "missing": {},
            "wrong": {"Digest": "SHA=" + "0" * 40},
            "duplicate": [("Digest", digest), ("Digest", digest)],
        }[kind]

        def respond(request):
            return httpx.Response(200, content=raw, headers=headers)

        result = _call_v2(asynchronous, sample["resource"], fields, respond)
        assert result == raw

    call(rows)
    call(rows, "raw")
    call([rows[0], rows[-2], "0,0,0.00,0,0.00"])
    for mode in ("missing", "wrong", "duplicate"):
        with pytest.raises(ResponseError):
            call(rows, mode)
    for malformed in (
        rows[:-1],
        rows[:-2],
        rows + ["trailing"],
        [*rows[:-1], "2,1,1.23,1,0.35"],
        [*rows[:-1], "3,1,1.23,1,0.34"],
        ["记账时间,金额", "1,2"],
        [rows[0], rows[1].replace("FLOW1", ""), *rows[2:]],
        [rows[0], rows[1].replace("1.23,`system", "invalid,`system"), *rows[2:]],
        [
            "记账时间,收支类型,收支金额（元）,资金流水单号,微信支付业务单号",
            rows[-2],
            "0,0,0.00,0,0.00",
        ],
    ):
        with pytest.raises(ResponseError):
            call(malformed)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("samples", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
@pytest.mark.parametrize("operation", ["pay.unifiedOrder", "pay.microPay"])
@pytest.mark.parametrize("as_json", [False, True])
def test_unversioned_goods_arrays(
    asynchronous, samples, operation, as_json, monkeypatch
):
    row = next(x for x in samples if x["name"] == operation)
    item = {"goods_id": "demo", "quantity": 1, "price": 100, "goods_name": "茶<&>"}
    group = {"goods_detail": [item]}

    def encode(value):
        return json.dumps(value, ensure_ascii=False) if as_json else value

    for value in (group, [group]):
        original = json.dumps(value)
        params = {**row["params"], "detail": encode(value)}
        result = _call_v2_case(asynchronous, row, params, row["success"])
        assert result.result_code == "SUCCESS"
        assert json.dumps(value) == original

    monkeypatch.setattr("wechatpay_next.v2._request.sign", _unexpected_request)
    for invalid in (
        {"detail": encode([])},
        {"detail": encode([1])},
        {"detail": encode([{}])},
        {"detail": encode([{"goods_detail": {}}])},
        {"detail": encode([group, {**group, "cost_price": -1}])},
        {"detail": encode([group, {"goods_detail": [{**item, "quantity": 0}]}])},
        {"detail": encode([group, {"goods_detail": [{**item, "price": False}]}])},
        {"detail": encode([group]), "version": "1.0"},
        {"scene_info": encode([group])},
    ):
        with pytest.raises(RequestError):
            _call_v2(
                asynchronous,
                row["resource"],
                {**row["params"], **invalid},
                _unexpected_request,
            )


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("operation", ["pay.unifiedOrder", "pay.microPay"])
@pytest.mark.parametrize("as_json", [False, True])
def test_goods_numeric_types(asynchronous, operation, as_json, monkeypatch):
    sample = next(x for x in SAMPLES if x["name"] == operation)

    def fail(*args, **kwargs):
        pytest.fail("Invalid goods passed validation")

    with monkeypatch.context() as m:
        m.setattr("wechatpay_next.v2._request.sign", fail)
        for bad_name in (None, False, 1, "x" * 257):
            detail = {
                "goods_detail": [
                    {
                        "goods_id": "A",
                        "quantity": 1,
                        "price": 100,
                        "goods_name": bad_name,
                    }
                ]
            }
            fields = {
                **sample["params"],
                "version": "1.0",
                "detail": json.dumps(detail) if as_json else detail,
            }
            with pytest.raises(RequestError):
                _call_v2(asynchronous, sample["resource"], fields, fail)
        for version in ({}, {"version": "1.0"}):
            for name in ("cost_price", "price", "quantity"):
                for value in (None, -1, 1.1, True, False, 2**31):
                    item = {"goods_id": "product", "quantity": 1, "price": 100}
                    detail = {"goods_detail": [item]}
                    (detail if name == "cost_price" else item)[name] = value
                    fields = {
                        **sample["params"],
                        **version,
                        "detail": json.dumps(detail) if as_json else detail,
                    }
                    with pytest.raises(RequestError):
                        _call_v2(asynchronous, sample["resource"], fields, fail)

    def respond(request):
        assert json.loads(unpack(request.content)["detail"]) == detail
        return httpx.Response(200, content=xml(sample["success"], "MD5"))

    for version in ({}, {"version": "1.0"}):
        item = {"goods_id": "product", "goods_name": "", "quantity": 1, "price": 0}
        if not version:
            item["goods_category"] = "books"
        detail = {"goods_detail": [item], "cost_price": 2**31 - 1}
        result = _call_v2(
            asynchronous,
            sample["resource"],
            {
                **sample["params"],
                **version,
                "detail": json.dumps(detail) if as_json else detail,
            },
            respond,
        )
        assert result.result_code == "SUCCESS"


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    "pool,resource",
    [("regular", "pay.order.OrderAPI.query"), ("cert", "pay.order.OrderAPI.reverse")],
)
def test_closed_external_pool(asynchronous, pool, resource):
    def respond(request):
        pytest.fail("Closed client reached transport")

    with pytest.raises(ConfigurationError):
        _call_v2(
            asynchronous,
            resource,
            {"out_trade_no": "ORDER01"},
            respond,
            closed_pool=pool,
        )


def test_grants_cleanup_and_isolation():
    import gc

    from wechatpay_next.v2._protocol import Grants

    grants = Grants()
    records = [v2.Result(package="test") for _ in range(500)]
    for result in records:
        grants.remember(result, "test")
    assert grants.get(result, "package") == "test"
    assert len(grants._values) == 500
    with pytest.raises(RequestError):
        grants.get(result.model_copy(), "package")
    with pytest.raises(RequestError):
        Grants().get(result, "package")
    del records
    gc.collect()
    assert len(grants._values) == 1
    del result
    gc.collect()
    assert not grants._values


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("cases", [SAMPLES, PARTNERS], ids=["merchant", "partner"])
def test_h5_log_filter(caplog, asynchronous, cases):
    sample = next(x for x in cases if x["name"] == "papay.h5EntrustWeb")
    logger = logging.getLogger("httpx")
    scrub = v2.H5EntrustLogFilter()
    requests = []
    logger.addFilter(scrub)
    try:
        with caplog.at_level(logging.INFO, logger="httpx"):
            _call_v2(
                asynchronous,
                sample["resource"],
                sample["params"],
                handler(sample, None, requests, False),
            )
            logger.info("ordinary %s", "message")
    finally:
        logger.removeFilter(scrub)
    assert len(requests) == 1
    assert b"sign=" in requests[0].url.query
    assert sample["path"] + "?[REDACTED]" in caplog.text
    assert "ordinary message" in caplog.text
    for name in ("sign", "clientip", "contract_display_account", "contract_code"):
        assert name + "=" not in caplog.text


@pytest.mark.parametrize(
    "operation,choices",
    [
        ("pay.orderQuery", ["out_trade_no", "transaction_id"]),
        ("secapi.pay.reverse", ["out_trade_no", "transaction_id"]),
        ("secapi.pay.refund", ["out_trade_no", "transaction_id"]),
        ("papay.orderQuery", ["out_trade_no", "transaction_id"]),
        ("papay.refund", ["out_trade_no", "transaction_id"]),
        (
            "papay.refundQuery",
            ["out_trade_no", "transaction_id", "out_refund_no", "refund_id"],
        ),
        (
            "pay.refundQuery",
            [
                "out_trade_no",
                "transaction_id",
                "out_refund_no",
                "refund_id",
                "transaction_id refund_id",
            ],
        ),
        ("pay.profitSharingReturnQuery", ["order_id", "out_order_no"]),
        ("secapi.pay.profitSharingReturn", ["order_id", "out_order_no"]),
        ("papay.queryContract", ["contract_id", "plan_id contract_code"]),
        ("papay.deleteContract", ["contract_id", "plan_id contract_code"]),
        (
            "cgiBin.mch.customs.customDeclareQuery",
            ["out_trade_no", "transaction_id", "sub_order_no", "sub_order_id"],
        ),
        (
            "cgiBin.mch.newCustoms.customDeclareRedeclare",
            ["out_trade_no", "transaction_id"],
        ),
    ],
)
def test_v2_identifier_sets(operation, choices):
    from itertools import combinations
    from typing import get_args, get_type_hints

    from typing_extensions import get_overloads

    expected = {frozenset(choice.split()) for choice in choices}
    keys = set.union(*(set(choice) for choice in expected))

    def check_overloads(method):
        actual = set()
        for stub in get_overloads(method):
            hints = get_type_hints(stub, include_extras=True)
            (shape,) = get_args(hints["fields"])
            assert not keys.intersection(shape.__optional_keys__)
            actual.add(shape.__required_keys__ & keys)
        assert actual == expected

    for client, cases in ((v2.Client, SAMPLES), (v2.PartnerClient, PARTNERS)):
        sample = next((x for x in cases if x["name"] == operation), None)
        if sample is None:
            assert client is v2.PartnerClient and operation.startswith("cgiBin.")
            continue
        fields = {k: v for k, v in sample["params"].items() if k not in keys}
        with (
            httpx.Client(transport=httpx.MockTransport(_unexpected_request)) as cert,
            client(credentials=CREDENTIALS, certificate_client=cert) as sync,
        ):
            for asynchronous in (False, True):
                check_overloads(
                    bind(sync, sample["resource"], asynchronous=asynchronous)
                )
            for size in range(len(keys) + 1):
                for variant in combinations(sorted(keys), size):
                    args = {**fields, **dict.fromkeys(variant, "123456")}
                    if frozenset(variant) in expected:
                        sync._build(operation, args)
                    else:
                        with pytest.raises(RequestError):
                            sync._build(operation, args)

    if operation in ("pay.orderQuery", "secapi.pay.reverse"):
        sample = next(x for x in SAMPLES if x["name"] == operation)
        with v2.SandboxClient(credentials=CREDENTIALS) as sandbox:
            for asynchronous in (False, True):
                check_overloads(
                    bind(sandbox, sample["resource"], asynchronous=asynchronous)
                )
