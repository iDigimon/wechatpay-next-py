"""Verify every operation against independent synthetic V3 requests and responses."""

import asyncio
import base64
import copy
import inspect
import json
import pkgutil
import re
import time
from importlib import import_module
from pathlib import Path
from unittest.mock import Mock
from urllib.parse import parse_qsl, urlencode

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next import (
    APIError,
    Client,
    ConfigurationError,
    PartnerClient,
    RequestError,
    ResponseError,
    SignatureError,
    TransportError,
    V3Credentials,
    __version__,
)
from wechatpay_next._generated.operations import OPERATIONS
from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
from wechatpay_next.aio_api.transfer.order import OrderAPI as AsyncTransferAPI
from wechatpay_next.api.marketing.partnership import PartnershipAPI
from wechatpay_next.api.merchant.service.image import ImageAPI
from wechatpay_next.api.pay.order import OrderAPI, PartnerOrderAPI
from wechatpay_next.api.pay.refund import RefundAPI
from wechatpay_next.api.transfer.order import OrderAPI as TransferAPI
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


ENTRIES = json.loads((FIXTURES / "v3-entities.json").read_text())


def public_path(contract):
    """Resolve the independent consumer contract without reading SDK metadata."""
    return ENTRIES[contract["id"]]


def bind(client, path, asynchronous=False):
    """Choose the API by module independently from the role client."""
    folder = "aio_api" if asynchronous else "api"
    module, cls, action = path.rsplit(".", 2)
    entity = getattr(import_module(f"wechatpay_next.{folder}.{module}"), cls)
    return getattr(entity(client), action)


def test_inventory():
    assert len(ROUTES) == 805
    assert len(OPERATIONS) == len(CONTRACTS) == 446
    assert OPERATIONS.keys() == CONTRACTS.keys() == ENTRIES.keys()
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


@pytest.mark.parametrize("asynchronous", [False, True])
def test_entities(sessions, asynchronous):
    """Verify both exported surfaces, including every bound download."""
    get, handler, *_ = sessions
    handler.reset_mock()
    folder = "aio_api" if asynchronous else "api"
    root = import_module(f"wechatpay_next.{folder}")
    roles = {public_path(c): c["role"] for c in CONTRACTS.values()}
    for line in (FIXTURES / "catalog-launches.jsonl").read_text().splitlines():
        row = json.loads(line)
        if "via" in row:
            roles[row["entry"]] = row["source"]
            if row["target"] != "download.invoice":
                roles[row["entry"] + "_to_file"] = row["source"]
    assert len(roles) == 426 + 15
    paths = set()
    modules = set()
    for info in pkgutil.walk_packages(root.__path__, root.__name__ + "."):
        if info.ispkg:
            continue
        module = import_module(info.name)
        name = info.name.removeprefix(root.__name__ + ".")
        modules.add(name)
        assert set(module.__all__) == {
            cls
            for cls, obj in vars(module).items()
            if inspect.isclass(obj) and obj.__module__ == info.name
        }
        for cls in module.__all__:
            entity = getattr(module, cls)
            assert issubclass(entity, Resource)
            actions = {key for key in dir(entity) if not key.startswith("_")}
            assert actions
            for key in actions:
                path = f"{name}.{cls}.{key}"
                role = roles[path]
                client = get(role, None)
                bound = entity(client)
                assert bound._client is client and not callable(bound)
                assert inspect.iscoroutinefunction(getattr(bound, key)) == asynchronous
                paths.add(path)
            wrong = "merchant" if role == "partner" else "partner"
            with pytest.raises(ConfigurationError):
                entity(get(wrong, None))

    assert paths == roles.keys()
    assert len(modules) == 81
    handler.assert_not_called()


def test_shared_methods_reject_ambiguous_identifiers(sessions):
    get, handler, _, _, run = sessions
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
            client = get(role, left.get("partnerType"))
            method = bind(client, path, asynchronous)
            for params in (both, neither):
                with pytest.raises(RequestError):
                    if asynchronous:
                        run(method(**params))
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
    return {"credentials": V3Credentials(**config)}, private.public_key(), platform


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

    def get(role, category):
        key = (role, category)
        if key not in clients:
            options = dict(
                config,
                transport=httpx.MockTransport(respond),
                async_transport=httpx.MockTransport(respond),
            )
            if role == "partner":
                options["partner_type"] = category
                cls = PartnerClient
            else:
                cls = Client
            clients[key] = cls(**options)
        return clients[key]

    loop = asyncio.new_event_loop()
    try:
        yield get, handler, merchant, platform, loop.run_until_complete
    finally:
        for client in clients.values():
            loop.run_until_complete(client.aclose())
        loop.close()


@pytest.mark.parametrize(
    "row", ROUTES, ids=lambda row: row["id"] + "-" + row["variant"]
)
def test_wire(row, sessions):
    get, handler, merchant, platform, run = sessions
    contract = CONTRACTS[row["id"]]
    client = get(contract["role"], row.get("partnerType"))
    sync = bind(client, public_path(contract))
    async_method = bind(client, public_path(contract), True)
    assert sync.__self__._client is async_method.__self__._client
    assert inspect.iscoroutinefunction(async_method)
    assert inspect.signature(sync) == inspect.signature(async_method)
    assert sync.__doc__ == async_method.__doc__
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
    for call in (lambda: sync(**fields), lambda: run(async_method(**fields))):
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
    client = get("merchant", None)
    handler.reset_mock()
    for params in (
        {},
        {"out_trade_no": "A/B"},
        {"out_trade_no": "abc", "transaction_id": "123"},
        {"transaction_id": ""},
        {"out_trade_no": "abc", "mchid": "12"},
    ):
        with pytest.raises(RequestError):
            OrderAPI(client).query(**params)
    for amount in (True, 1.2, "1", -1, 0):
        with pytest.raises(RequestError):
            OrderAPI(client).native(
                out_trade_no="test01",
                description="测试",
                notify_url="https://example.org/pay",
                amount={"total": amount},
            )
    with pytest.raises(RequestError):
        RefundAPI(client).create(
            out_trade_no="abc",
            out_refund_no="REF1",
            amount={"total": 10, "refund": 11, "currency": "CNY"},
        )
    with pytest.raises(RequestError):
        PartnerOrderAPI(get("partner", "platform")).native(**ROUTES[3]["params"])
    assert not hasattr(client, "ecommerce")
    handler.assert_not_called()


def test_verification_and_redaction(sessions):
    get, handler, _, platform, _ = sessions
    client = get("merchant", None)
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
            OrderAPI(client).query(**ROUTES[0]["params"])
    for value in (
        dict(good, mchid="1001"),
        dict(good, out_trade_no="different"),
        {"code": "FAIL", "message": "private data"},
    ):
        handler.return_value = signed(platform, value)
        with pytest.raises(ResponseError) as error:
            OrderAPI(client).query(**ROUTES[0]["params"])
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
            assert OrderAPI(client).query(**ROUTES[0]["params"]).trade_state == "NOTPAY"
            assert (
                calls[0].headers["Authorization"] != calls[1].headers["Authorization"]
            )
            with pytest.raises(TransportError) as error:
                OrderAPI(client).native(**ROUTES[3]["params"])
            assert "secret" not in str(error.value)
            assert len(calls) == 3
        assert not http.is_closed
        with pytest.raises(ConfigurationError):
            OrderAPI(client).query(**ROUTES[0]["params"])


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
    get, handler, _, platform, _ = sessions
    row = ROUTES[1]
    handler.return_value = signed(platform, dict(row["success"], amount=amount))
    with pytest.raises(ResponseError):
        OrderAPI(get("merchant", None)).query(**row["params"])


def test_refund_accounting(sessions):
    get, handler, _, platform, _ = sessions
    client = get("merchant", None)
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
            RefundAPI(client).create(**fields)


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
        PartnershipAPI(client).list(**params)
    assert targets == [row["target"].encode()] * 2


def test_permissions_for_all_partner_types(sessions):
    get, handler, _, _, run = sessions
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
                    bind(get("partner", role), ENTRIES[op["id"]])()
                with pytest.raises(RequestError, match="identity"):
                    run(bind(get("partner", role), ENTRIES[op["id"]], True)())
    handler.assert_not_called()


def test_signature_policy_and_redirects(sessions):
    get, handler, _, platform, _ = sessions
    client = get("merchant", None)
    image = next(r for r in ROUTES if r["id"] == "v3.complaints.images.download")
    handler.return_value = httpx.Response(
        200,
        content=base64.b64decode(image["success"]["base64"]),
        headers={"Wechatpay-Nonce": "partial"},
    )
    with pytest.raises(SignatureError):
        ImageAPI(client).download(**image["params"])
    handler.return_value = httpx.Response(
        307, headers={"Location": "https://example.org/"}
    )
    handler.reset_mock()
    with pytest.raises(APIError):
        OrderAPI(client).query(**ROUTES[0]["params"])
    handler.assert_called_once()
    handler.return_value = signed(platform, {"code_url": "https://example.org/"})
    with pytest.raises(ResponseError):
        OrderAPI(client).native(**ROUTES[3]["params"])
    handler.return_value = httpx.Response(204)
    with pytest.raises(SignatureError):
        OrderAPI(client).close(**ROUTES[2]["params"])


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
        async with Client(**config, async_transport=transport) as client:
            resource = AsyncTransferAPI(client)
            return await getattr(resource, method)(**row["params"])

    if asynchronous:
        result = asyncio.run(run())
    else:
        with Client(**config, transport=transport) as client:
            resource = TransferAPI(client)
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
            OrderAPI(client).query(**ROUTES[0]["params"])

    async def run():
        pool = httpx.AsyncClient(transport=transport)
        async with Client(**config, async_http_client=pool) as client:
            await pool.aclose()
            with pytest.raises(ConfigurationError, match="HTTPX"):
                await AsyncOrderAPI(client).query(**ROUTES[0]["params"])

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
            async with Client(
                **config, async_http_client=pool, max_retries=2
            ) as client:
                order = await AsyncOrderAPI(client).query(**ROUTES[0]["params"])
                assert order.trade_state == "NOTPAY"
                assert len({r.headers["Authorization"] for r in requests}) == 3
                with pytest.raises(asyncio.CancelledError):
                    await AsyncOrderAPI(client).query(**ROUTES[0]["params"])
                with pytest.raises(RuntimeError, match="caller bug"):
                    await AsyncOrderAPI(client).query(**ROUTES[0]["params"])
                with pytest.raises(TransportError) as error:
                    await AsyncOrderAPI(client).native(**ROUTES[3]["params"])
                assert "sensitive" not in str(error.value)
            assert not pool.is_closed

    monkeypatch.setattr("wechatpay_next.client.asyncio.sleep", backoff)
    asyncio.run(run())
    assert delays == [0.1, 0.2] and len(requests) == 6
