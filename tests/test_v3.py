"""Verify every operation against independent synthetic V3 requests and responses."""

import asyncio
import base64
import copy
import inspect
import json
import keyword
import re
import time
from functools import cached_property
from operator import attrgetter
from pathlib import Path
from unittest.mock import Mock
from urllib.parse import parse_qsl, urlencode

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next import (
    APIError,
    AsyncClient,
    AsyncPartnerClient,
    Client,
    ConfigurationError,
    PartnerClient,
    RequestError,
    ResponseError,
    SignatureError,
    TransportError,
    __version__,
)
from wechatpay_next._generated.operations import OPERATIONS
from wechatpay_next.core.resource import Resource

FIXTURES = Path(__file__).parent / "fixtures"
ROUTES = [
    json.loads(line) for line in (FIXTURES / "routes.jsonl").read_text().splitlines()
]
CONTRACTS = {
    c["id"]: c
    for c in map(json.loads, (FIXTURES / "contracts.jsonl").read_text().splitlines())
}
PLATFORM_ID = "PUB_KEY_ID_12345"
MCH = "1900000001"
APP = "wx0000000000000001"


def public_path(contract):
    """Resolve the independent consumer contract without reading SDK metadata."""
    parts = []
    for segment in contract["name"].split("."):
        name = re.sub(r"(?<!^)(?=[A-Z])", "_", segment).lower()
        parts.append(name + "_" if keyword.iskeyword(name) else name)
    return ".".join(parts)


def test_inventory():
    assert len(ROUTES) == 805
    assert len(OPERATIONS) == len(CONTRACTS) == 446
    assert OPERATIONS.keys() == CONTRACTS.keys()
    assert {(r["id"], r["variant"]) for r in ROUTES} == {
        (k, v) for k, c in CONTRACTS.items() for v in c["variants"]
    }
    assert len({(op["method"], op["path"]) for op in OPERATIONS.values()}) == 331
    for identifier, c in CONTRACTS.items():
        op = OPERATIONS[identifier]
        assert op["name"].removeprefix("partner.") == c["name"]
        assert op["resource"] == public_path(c)
        for field in (
            "method",
            "path",
            "role",
            "partnerTypes",
            "status",
            "retry",
            "verify",
            "auth",
            "downloadTTL",
        ):
            assert op.get(field) == c.get(field), (identifier, field)


@pytest.mark.parametrize("role,roots", [("merchant", 19), ("partner", 33)])
@pytest.mark.parametrize("asynchronous", [False, True])
def test_resource_tree(sessions, role, roots, asynchronous):
    """Compare all public URL prefixes and callable resources to the contract."""
    paths = {public_path(c) for c in CONTRACTS.values() if c["role"] == role}
    for line in (FIXTURES / "catalog-launches.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row["source"] == role and "via" in row:
            paths.add(row["entry"])
            if row["target"] != "download.invoice":
                paths.add(row["entry"] + "_to_file")

    client = sessions[0](role, None, asynchronous)
    root_keys = {
        key
        for key, value in inspect.getmembers(type(client))
        if isinstance(value, cached_property)
    }
    assert len(root_keys) == roots
    assert root_keys == {path.split(".")[0] for path in paths}

    def check(parent, prefix):
        target = attrgetter(prefix)(client)
        assert callable(target) == (prefix in paths), prefix
        if isinstance(target, Resource):
            assert target is attrgetter(prefix)(client)
            assert target._client is client
            children = {
                path[len(prefix) + 1 :].split(".")[0]
                for path in paths
                if path.startswith(prefix + ".")
            }
            assert children == {key for key in dir(target) if not key.startswith("_")}
            for key in children:
                check(target, f"{prefix}.{key}")
        else:
            assert inspect.ismethod(target) and target.__self__ is parent
            assert inspect.iscoroutinefunction(target) == asynchronous

    for key in root_keys:
        check(client, key)


def test_shared_methods_reject_ambiguous_identifiers(sessions):
    get, handler, *_ = sessions
    grouped = {}
    for contract in CONTRACTS.values():
        key = (contract["role"], public_path(contract))
        grouped.setdefault(key, []).append(contract["id"])
    shared = {key: ids for key, ids in grouped.items() if len(ids) > 1}
    assert len(grouped) == 426 and len(shared) == 20
    handler.reset_mock()
    for (role, path), ids in shared.items():
        left, right = (next(r for r in ROUTES if r["id"] == i) for i in ids)
        both = {**left["params"], **right["params"]}
        neither = {k: v for k, v in left["params"].items() if k in right["params"]}
        for asynchronous in (False, True):
            client = get(role, left.get("partnerType"), asynchronous)
            method = attrgetter(path)(client)
            for params in (both, neither):
                with pytest.raises(RequestError):
                    if asynchronous:
                        asyncio.run(method(**params))
                    else:
                        method(**params)
    handler.assert_not_called()


@pytest.fixture(scope="module")
def credentials():
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    platform = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    config = {
        "app_id": APP,
        "mch_id": MCH,
        "merchant_serial_no": "A023",
        "merchant_private_key": private.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
        "platform_keys": {
            PLATFORM_ID: platform.public_key().public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        },
    }
    return config, private.public_key(), platform


def signed(key, data, status=200, offset=0):
    raw = json.dumps(data, ensure_ascii=False).encode() if data is not None else b""
    stamp = str(int(time.time()) + offset)
    signature = key.sign(
        stamp.encode() + b"\nnonce\n" + raw + b"\n", padding.PKCS1v15(), hashes.SHA256()
    )
    return httpx.Response(
        status,
        content=raw,
        headers={
            "Wechatpay-Serial": PLATFORM_ID,
            "Wechatpay-Signature": base64.b64encode(signature).decode(),
            "Wechatpay-Nonce": "nonce",
            "Wechatpay-Timestamp": stamp,
            "Request-Id": "test-request",
        },
    )


def check_request(request, row, merchant, platform):
    def plain(cipher):
        return platform.decrypt(
            base64.b64decode(cipher),
            padding.OAEP(
                mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
            ),
        ).decode()

    assert request.url.host == "api.mch.weixin.qq.com" and request.url.scheme == "https"
    assert request.method == CONTRACTS[row["id"]]["method"]
    assert request.headers["User-Agent"] == f"wechatpay-next/{__version__}"
    assert request.headers["Wechatpay-Serial"] == PLATFORM_ID
    assert request.headers.get("Idempotency-Key") == row.get("idempotencyKey")
    target = request.url.raw_path.decode()
    actual = target
    if "encryptedQuery" in row:
        path, query = target.split("?", 1)
        pairs = [
            (k, plain(v) if k in row["encryptedQuery"] else v)
            for k, v in parse_qsl(query)
        ]
        actual = path + "?" + urlencode(pairs)
    assert actual == row["target"]
    signed_bytes = request.content
    if "multipart" in row:
        boundary = (
            b"--" + request.headers["content-type"].split("boundary=")[1].encode()
        )
        _, meta, file, _ = request.content.split(boundary)
        signed_bytes = meta.split(b"\r\n\r\n", 1)[1][:-2]
        assert file.split(b"\r\n\r\n", 1)[1][:-2] == base64.b64decode(
            row["params"]["file"]
        )
        assert row["multipart"].encode() in file
    else:
        assert request.headers.get("content-type") == (
            "application/json" if row["body"] is not None else None
        )
    data = json.loads(signed_bytes) if signed_bytes else None
    for path in row.get("encryptedFields", []):
        *keys, last = path.split(".")
        item = data
        for key in keys:
            item = item[int(key) if key.isdigit() else key]
        idx = int(last) if last.isdigit() else last
        item[idx] = plain(item[idx])
    assert data == row["body"]
    auth = request.headers["authorization"]
    assert auth.startswith("WECHATPAY2-SHA256-RSA2048 ")
    values = dict(re.findall(r'(\w+)="([^"]+)"', auth))
    assert values["mchid"] == MCH and values["serial_no"] == "A023"
    text = f"{request.method}\n{target}\n{values['timestamp']}\n{values['nonce_str']}\n".encode()
    merchant.verify(
        base64.b64decode(values["signature"]),
        text + signed_bytes + b"\n",
        padding.PKCS1v15(),
        hashes.SHA256(),
    )


@pytest.fixture(scope="module")
def sessions(credentials):
    config, merchant, platform = credentials
    clients = {}
    handler = Mock()

    def respond(request):
        return handler(request)

    def get(role, category, async_):
        key = (role, category, async_)
        if key not in clients:
            options = dict(config, transport=httpx.MockTransport(respond))
            if role == "partner":
                options["partner_type"] = category
                cls = AsyncPartnerClient if async_ else PartnerClient
            else:
                cls = AsyncClient if async_ else Client
            clients[key] = cls(**options)
        return clients[key]

    yield get, handler, merchant, platform
    for (_, _, async_), client in clients.items():
        if async_:
            asyncio.run(client.aclose())
        else:
            client.close()


@pytest.mark.parametrize(
    "row", ROUTES, ids=lambda row: row["id"] + "-" + row["variant"]
)
def test_wire(row, sessions):
    get, handler, merchant, platform = sessions
    contract = CONTRACTS[row["id"]]
    method = attrgetter(public_path(contract))

    def resolve(async_):
        return method(get(contract["role"], row.get("partnerType"), async_))

    sync, async_method = resolve(False), resolve(True)
    sync_fn = sync if inspect.ismethod(sync) else sync.__call__
    async_fn = async_method if inspect.ismethod(async_method) else async_method.__call__
    assert inspect.iscoroutinefunction(async_fn)
    assert inspect.signature(sync_fn) == inspect.signature(async_fn)
    assert sync_fn.__doc__ == async_fn.__doc__
    fields = copy.deepcopy(row["params"])
    if "multipart" in row:
        fields["file"] = base64.b64decode(fields["file"])
    before = copy.deepcopy(fields)
    expected = row["success"]
    if "binary" in row:
        expected = base64.b64decode(expected["base64"])
        response = httpx.Response(
            200, content=expected, headers={"Content-Type": row["binary"]}
        )
    else:
        response = signed(platform, expected, contract["status"])
    failure = row["failure"]
    handler.reset_mock()
    for call in (lambda: sync(**fields), lambda: asyncio.run(async_method(**fields))):
        handler.return_value = httpx.Response(
            response.status_code, headers=response.headers, content=response.content
        )
        result = call()
        check_request(handler.call_args.args[0], row, merchant, platform)
        if isinstance(expected, dict):
            result = result.model_dump(by_alias=True, exclude_unset=True)
        assert result == expected
        handler.return_value = signed(platform, failure["body"], failure["status"])
        with pytest.raises(APIError) as error:
            call()
        assert error.value.code == failure["body"]["code"]
        assert error.value.status == failure["status"]
        assert error.value.request_id == "test-request"
    assert handler.call_count == 4
    assert fields == before


def test_rejections(sessions):
    get, handler, *_ = sessions
    client = get("merchant", None, False)
    handler.reset_mock()
    for params in (
        {},
        {"out_trade_no": "A/B"},
        {"out_trade_no": "abc", "transaction_id": "123"},
        {"transaction_id": ""},
        {"out_trade_no": "abc", "mchid": "12"},
    ):
        with pytest.raises(RequestError):
            client.pay.transactions(**params)
    for amount in (True, 1.2, "1", -1, 0):
        with pytest.raises(RequestError):
            client.pay.transactions.native(
                out_trade_no="test01",
                description="测试",
                notify_url="https://example.org/pay",
                amount={"total": amount},
            )
    with pytest.raises(RequestError):
        client.refund.domestic.refunds.create(
            out_trade_no="abc",
            out_refund_no="REF1",
            amount={"total": 10, "refund": 11, "currency": "CNY"},
        )
    with pytest.raises(RequestError):
        get("partner", "platform", False).pay.partner.transactions.native(
            **ROUTES[3]["params"]
        )
    assert not hasattr(client, "ecommerce")
    handler.assert_not_called()


def test_verification_and_redaction(sessions):
    get, handler, _, platform = sessions
    client = get("merchant", None, False)
    good = ROUTES[0]["success"]
    tampered = signed(platform, good)
    tampered.headers["Wechatpay-Nonce"] = "other"
    duplicate = signed(platform, good)
    duplicate.headers["wechatpay-timestamp"] += ", 1"
    for response in (
        tampered,
        duplicate,
        signed(platform, good, offset=-301),
        httpx.Response(200, json=good),
    ):
        handler.return_value = httpx.Response(
            response.status_code, headers=response.headers, content=response.content
        )
        with pytest.raises(SignatureError):
            client.pay.transactions(**ROUTES[0]["params"])
    for value in (
        dict(good, mchid="1001"),
        dict(good, out_trade_no="different"),
        {"code": "FAIL", "message": "private data"},
    ):
        handler.return_value = signed(platform, value)
        with pytest.raises(ResponseError) as error:
            client.pay.transactions(**ROUTES[0]["params"])
        assert "private data" not in str(error.value)


def test_external_pool_and_retry_policy(credentials):
    config, _, platform = credentials
    calls = []

    def handle(request):
        calls.append(request)
        if len(calls) == 2:
            return signed(platform, ROUTES[0]["success"])
        raise httpx.ReadTimeout("secret")

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        with Client(http_client=http, max_retries=1, **config) as client:
            assert (
                client.pay.transactions(**ROUTES[0]["params"]).trade_state == "NOTPAY"
            )
            assert (
                calls[0].headers["Authorization"] != calls[1].headers["Authorization"]
            )
            with pytest.raises(TransportError) as error:
                client.pay.transactions.native(**ROUTES[3]["params"])
            assert "secret" not in str(error.value)
            assert len(calls) == 3
        assert not http.is_closed
        with pytest.raises(ConfigurationError):
            client.pay.transactions(**ROUTES[0]["params"])


@pytest.mark.parametrize(
    "amount",
    [
        {"total": -1, "currency": "CNY"},
        {"total": 0, "currency": "CNY"},
        {"payer_total": 2},
        {"total": 1, "currency": "CNY", "payer_total": 2},
        {"total": True, "currency": "CNY"},
    ],
)
def test_inconsistent_success(sessions, amount):
    get, handler, _, platform = sessions
    row = ROUTES[1]
    handler.return_value = signed(platform, dict(row["success"], amount=amount))
    with pytest.raises(ResponseError):
        get("merchant", None, False).pay.transactions(**row["params"])


def test_refund_accounting(sessions):
    get, handler, _, platform = sessions
    client = get("merchant", None, False)
    row = next(r for r in ROUTES if r["id"] == "v3.refunds.create")
    fields = copy.deepcopy(row["params"])
    fields["amount"]["from_"] = [{"account": "AVAILABLE", "amount": 50}]
    for change in (
        {"refund": 126},
        {"payer_refund": 51},
        {"settlement_refund": 80},
        {"from": [{"account": "UNAVAILABLE", "amount": 50}]},
    ):
        data = copy.deepcopy(row["success"])
        data["amount"].update(change)
        handler.return_value = signed(platform, data)
        with pytest.raises(ResponseError):
            client.refund.domestic.refunds.create(**fields)


def test_read_retry_keeps_initial_nested_query(credentials):
    config, _, platform = credentials
    row = next(r for r in ROUTES if r["id"] == "v3.marketing.partnerships.list")
    params = copy.deepcopy(row["params"])
    targets = []

    def handle(request):
        targets.append(request.url.raw_path)
        if len(targets) == 1:
            params["authorized_data"]["stock_id"] = "other"
            return httpx.Response(503)
        return signed(platform, row["success"])

    with Client(
        **config, max_retries=1, transport=httpx.MockTransport(handle)
    ) as client:
        client.marketing.partnerships.list(**params)
    assert targets == [row["target"].encode()] * 2


def test_permissions_for_all_partner_types(sessions):
    get, handler, *_ = sessions
    handler.reset_mock()
    for op in OPERATIONS.values():
        if op["role"] != "partner":
            continue
        for role in (
            "service_provider",
            "platform",
            "channel",
            "bank",
            "payment_institution",
            "clearing",
        ):
            if role not in op["partnerTypes"]:
                with pytest.raises(RequestError, match="identity"):
                    attrgetter(op["resource"])(get("partner", role, False))()
                with pytest.raises(RequestError, match="identity"):
                    asyncio.run(
                        attrgetter(op["resource"])(get("partner", role, True))()
                    )
    handler.assert_not_called()


def test_signature_policy_and_redirects(sessions):
    get, handler, _, platform = sessions
    client = get("merchant", None, False)
    image = next(r for r in ROUTES if r["id"] == "v3.complaints.images.download")
    handler.return_value = httpx.Response(
        200,
        content=base64.b64decode(image["success"]["base64"]),
        headers={"Wechatpay-Nonce": "partial"},
    )
    with pytest.raises(SignatureError):
        client.merchant_service.images.download(**image["params"])
    handler.return_value = httpx.Response(
        307, headers={"Location": "https://example.org/"}
    )
    handler.reset_mock()
    with pytest.raises(APIError):
        client.pay.transactions(**ROUTES[0]["params"])
    handler.assert_called_once()
    handler.return_value = signed(platform, {"code_url": "https://example.org/"})
    with pytest.raises(ResponseError):
        client.pay.transactions.native(**ROUTES[3]["params"])
    handler.return_value = httpx.Response(204)
    with pytest.raises(SignatureError):
        client.pay.transactions.close(**ROUTES[2]["params"])


def test_model_types():
    from typing import get_type_hints

    from wechatpay_next.callback import Notifications
    from wechatpay_next.frontend import Frontend
    from wechatpay_next.models.requests import (
        NativePrepayParams,
        TransactionGetByOutTradeNoParams,
    )

    assert NativePrepayParams.__required_keys__ == {
        "out_trade_no",
        "description",
        "notify_url",
        "amount",
    }
    assert TransactionGetByOutTradeNoParams.__required_keys__ == {"out_trade_no"}
    for method in [Frontend.payment, Notifications.parse, Client.__init__]:
        assert get_type_hints(method)


@pytest.mark.parametrize(
    ("operation", "method"),
    [
        ("v3.transfers.create", "create"),
        ("v3.transfers.createWithAuthorization", "pre_transfer_with_authorization"),
        ("v3.transfers.createAuthorized", "transfer"),
    ],
)
@pytest.mark.parametrize("asynchronous", [False, True])
def test_recipient_encrypted_before_signing(
    credentials, operation, method, asynchronous
):
    config, merchant, platform = credentials
    row = copy.deepcopy(
        next(r for r in ROUTES if r["id"] == operation and r["variant"] == "default")
    )
    name = "Synthetic Recipient"
    row["params"]["user_name"] = row["body"]["user_name"] = name
    row["encryptedFields"] = ["user_name"]
    expected = copy.deepcopy(row["params"])

    def respond(request):
        assert name.encode() not in request.content
        check_request(request, row, merchant, platform)
        return signed(platform, row["success"])

    transport = httpx.MockTransport(respond)

    async def run():
        async with AsyncClient(**config, transport=transport) as client:
            resource = client.fund_app.mch_transfer.transfer_bills
            return await getattr(resource, method)(**row["params"])

    if asynchronous:
        result = asyncio.run(run())
    else:
        with Client(**config, transport=transport) as client:
            resource = client.fund_app.mch_transfer.transfer_bills
            result = getattr(resource, method)(**row["params"])
    assert result.transfer_bill_no == row["success"]["transfer_bill_no"]
    assert row["params"] == expected


def test_early_external_pool_close(credentials):
    config, _, _ = credentials
    handler = Mock(side_effect=AssertionError("unexpected send"))
    transport = httpx.MockTransport(handler)
    pool = httpx.Client(transport=transport)
    with Client(**config, http_client=pool) as client:
        pool.close()
        with pytest.raises(ConfigurationError, match="HTTPX"):
            client.pay.transactions(**ROUTES[0]["params"])

    async def run():
        pool = httpx.AsyncClient(transport=transport)
        async with AsyncClient(**config, http_client=pool) as client:
            await pool.aclose()
            with pytest.raises(ConfigurationError, match="HTTPX"):
                await client.pay.transactions(**ROUTES[0]["params"])

    asyncio.run(run())
    handler.assert_not_called()


def test_async_retry_and_cancellation(credentials, monkeypatch):
    config, _, platform = credentials
    requests = []
    delays = []

    async def backoff(seconds):
        delays.append(seconds)

    async def handler(request):
        requests.append(request)
        if len(requests) == 1:
            raise httpx.ReadTimeout("sensitive")
        if len(requests) == 2:
            return signed(platform, {"code": "SYSTEM_ERROR"}, 503)
        if len(requests) == 3:
            return signed(platform, ROUTES[0]["success"])
        if len(requests) == 4:
            raise asyncio.CancelledError
        if len(requests) == 5:
            raise RuntimeError("caller bug")
        raise OSError("sensitive")

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as pool:
            async with AsyncClient(**config, http_client=pool, max_retries=2) as client:
                order = await client.pay.transactions(**ROUTES[0]["params"])
                assert order.trade_state == "NOTPAY"
                assert len({r.headers["Authorization"] for r in requests}) == 3
                with pytest.raises(asyncio.CancelledError):
                    await client.pay.transactions(**ROUTES[0]["params"])
                with pytest.raises(RuntimeError, match="caller bug"):
                    await client.pay.transactions(**ROUTES[0]["params"])
                with pytest.raises(TransportError) as error:
                    await client.pay.transactions.native(**ROUTES[3]["params"])
                assert "sensitive" not in str(error.value)
            assert not pool.is_closed

    monkeypatch.setattr("wechatpay_next.async_client.asyncio.sleep", backoff)
    asyncio.run(run())
    assert delays == [0.1, 0.2] and len(requests) == 6
