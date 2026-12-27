"""Test the x402 contract with offline vectors and an ephemeral developer key."""

import asyncio
import base64
import inspect
import json
import pickle
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import FrozenInstanceError
from pathlib import Path

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next import v2, x402
from wechatpay_next._generated.x402 import ROUTE
from wechatpay_next.exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    TransportError,
)
from wechatpay_next.x402 import (
    Client,
    Credentials,
    PaymentRequired,
    PreorderResult,
    X402APIError,
)
from wechatpay_next.x402.aio_api.order import OrderAPI as AsyncOrderAPI
from wechatpay_next.x402.api.order import OrderAPI

_FIXTURE = Path(__file__).parent / "fixtures" / "x402.json"


@pytest.fixture(scope="module")
def private_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


@pytest.fixture(scope="module")
def config(private_key):
    return {
        "developer_id": "dev_test",
        "pub_key_id": "developer_pubkey",
        "developer_private_key": private_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
    }


@pytest.fixture(scope="module")
def credentials(config):
    return Credentials(**config)


def test_credentials(config, credentials):
    assert config["developer_id"] not in repr(credentials)
    assert config["pub_key_id"] not in repr(credentials)
    assert not hasattr(credentials, "developer_private_key")
    with pytest.raises(FrozenInstanceError):
        credentials.pub_key_id = "changed"
    for field, value in (
        ("developer_id", 'bad"header'),
        ("pub_key_id", "bad\r\nheader"),
        ("developer_private_key", b"bad key"),
        ("developer_private_key", bytearray(config["developer_private_key"])),
    ):
        with pytest.raises(ConfigurationError) as exc:
            Credentials(**{**config, field: value})
        assert "bad" not in str(exc.value)
    with pytest.raises(TypeError):
        Client(**config)
    with pytest.raises(ConfigurationError):
        Client(credentials=config)
    with pytest.raises(ConfigurationError):
        Client(credentials=object.__new__(v2.Credentials))
    assert not hasattr(x402, "AsyncClient")
    assert not hasattr(Client, "preorder")
    assert not hasattr(Client, "payment_required")


def test_order_api_contract():
    assert ROUTE["id"] == "x402.preorder"
    assert ROUTE["role"] == "developer"
    assert inspect.signature(OrderAPI.preorder) == inspect.signature(
        AsyncOrderAPI.preorder
    )
    assert inspect.signature(OrderAPI.payment_required) == inspect.signature(
        AsyncOrderAPI.payment_required
    )
    for api, asynchronous in ((OrderAPI, False), (AsyncOrderAPI, True)):
        assert inspect.signature(api).parameters["client"].annotation is Client
        assert inspect.iscoroutinefunction(api.preorder) == asynchronous
        assert not inspect.iscoroutinefunction(api.payment_required)
        signature = inspect.signature(api.preorder)
        assert signature.parameters["payment_required"].annotation is PaymentRequired
        assert signature.return_annotation is PreorderResult
        with pytest.raises(ConfigurationError):
            api(object.__new__(v2.Client))


@pytest.fixture
def vector(monkeypatch):
    row = json.loads(_FIXTURE.read_text(encoding="utf8"))
    monkeypatch.setattr(
        "wechatpay_next.x402.client.time.time", lambda: row["timestamp"]
    )
    monkeypatch.setattr(
        "wechatpay_next.x402.client.secrets.token_hex", lambda _: row["nonce"]
    )
    return row


@pytest.mark.parametrize("asynchronous", [False, True])
def test_preorder(credentials, vector, private_key, asynchronous):
    def handler(request):
        assert str(request.url) == "https://aipay.wxpapp.weixin.qq.com/aipay/preorder"
        assert request.method == "POST"
        assert (
            request.headers["content-type"]
            == request.headers["accept"]
            == "application/json"
        )
        assert request.content == vector["body"].encode()
        match = re.fullmatch(
            r'SKILLHUB-SHA256-RSA2048 developer_platform="SKILLHUB",'
            r'developer_id="dev_test",pub_key_id="developer_pubkey",'
            rf'nonce_str="{vector["nonce"]}",timestamp="{vector["timestamp"]}",'
            r'signature="([^"]+)"',
            request.headers["authorization"],
        )
        assert match and "wechatpay-serial" not in request.headers
        private_key.public_key().verify(
            base64.b64decode(match[1], validate=True),
            vector["message"].encode(),
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
        return httpx.Response(200, json=vector["success"])

    def deliver(order, result):
        assert result.payment_code == vector["success"]["payment_code"]
        assert result.payment_code not in repr(result)
        with pytest.raises(RequestError):
            order.payment_required(result, status=500)
        with pytest.raises(TypeError):
            pickle.dumps(result)
        response = order.payment_required(result, include_body=True)
        assert response.status_code == 402
        assert response.headers["cache-control"] == "no-store"
        assert (
            response.headers["weixinpay-required"] == vector["success"]["payment_code"]
        )
        assert response.json() == {
            "WeixinPay-Required": response.headers["weixinpay-required"]
        }
        with pytest.raises(RequestError):
            order.payment_required(result)
        with pytest.raises(RequestError):
            _ = result.payment_code

    async def run():
        async with Client(
            credentials=credentials, async_transport=httpx.MockTransport(handler)
        ) as client:
            assert client.credentials is credentials and client.role == "developer"
            result = await AsyncOrderAPI(client).preorder(**vector["params"])
            deliver(OrderAPI(client), result)
            with pytest.raises(RequestError):
                AsyncOrderAPI(client).payment_required(result)
        with pytest.raises(ConfigurationError):
            await AsyncOrderAPI(client).preorder(**vector["params"])

    if asynchronous:
        asyncio.run(run())
    else:
        with Client(
            credentials=credentials, transport=httpx.MockTransport(handler)
        ) as client:
            assert client.credentials is credentials and client.role == "developer"
            with pytest.raises(AttributeError):
                client.credentials = credentials
            with pytest.raises(AttributeError):
                client.role = "merchant"
            result = OrderAPI(client).preorder(**vector["params"])
            deliver(AsyncOrderAPI(client), result)
            with pytest.raises(RequestError):
                OrderAPI(client).payment_required(result)
        with pytest.raises(ConfigurationError):
            OrderAPI(client).preorder(**vector["params"])


def test_preorder_isolation_and_expiration(credentials, vector):
    def handler(request):
        return httpx.Response(200, json=vector["success"])

    with (
        Client(
            credentials=credentials, transport=httpx.MockTransport(handler)
        ) as client,
        Client(
            credentials=credentials, transport=httpx.MockTransport(handler)
        ) as second,
    ):
        order = OrderAPI(client)
        result = order.preorder(**vector["params"])
        with pytest.raises(RequestError):
            AsyncOrderAPI(second).payment_required(result)
        alternate = order.payment_required(result, status=200)
        assert alternate.status_code == 200 and not alternate.content
        result = order.preorder(**vector["params"])
        vector["timestamp"] += 900
        with pytest.raises(RequestError):
            AsyncOrderAPI(client).payment_required(result)


def test_concurrent_delivery(credentials, vector):
    def handler(request):
        return httpx.Response(200, json=vector["success"])

    with Client(
        credentials=credentials, transport=httpx.MockTransport(handler)
    ) as client:
        result = OrderAPI(client).preorder(**vector["params"])

        def deliver(index):
            api = AsyncOrderAPI if index % 2 else OrderAPI
            try:
                return api(client).payment_required(result).status_code
            except RequestError:
                return None

        with ThreadPoolExecutor(max_workers=4) as pool:
            statuses = list(pool.map(deliver, range(12)))
        assert statuses.count(402) == 1 and statuses.count(None) == 11


def test_mixed_preorders_and_owned_connections(credentials, vector):
    events = []

    class SyncMock(httpx.MockTransport):
        def close(self):
            events.append("closed sync")

    class AsyncMock(httpx.MockTransport):
        async def aclose(self):
            events.append("closed async")

    def handler(request):
        events.append("sync")
        return httpx.Response(200, json=vector["success"])

    async def async_handler(request):
        events.append("async")
        return httpx.Response(200, json=vector["success"])

    async def run():
        async with Client(
            credentials=credentials,
            transport=SyncMock(handler),
            async_transport=AsyncMock(async_handler),
        ) as client:
            sync, aio = OrderAPI(client), AsyncOrderAPI(client)
            assert events == []
            first = sync.preorder(**vector["params"])
            second = await aio.preorder(**vector["params"])
            assert events == ["sync", "async"]
            assert sync.payment_required(second).status_code == 402
            assert aio.payment_required(first).status_code == 402
            with pytest.raises(RequestError):
                sync.payment_required(first)
            with pytest.raises(RequestError):
                aio.payment_required(second)
            with pytest.raises(ConfigurationError):
                client.close()
        await client.aclose()
        with pytest.raises(ConfigurationError):
            sync.preorder(**vector["params"])
        with pytest.raises(ConfigurationError):
            await aio.preorder(**vector["params"])
        assert sorted(events[2:]) == ["closed async", "closed sync"]

    asyncio.run(run())


def test_borrowed_http_clients(credentials, vector):
    def unexpected_auth(request):
        pytest.fail("Borrowed client must not replace the developer signature")

    def handler(request):
        assert request.headers["authorization"].startswith("SKILLHUB-SHA256-RSA2048 ")
        assert request.extensions["timeout"] == httpx.Timeout(4.0).as_dict()
        return httpx.Response(200, json=vector["success"])

    async def run(http):
        async with httpx.AsyncClient(
            auth=unexpected_auth, transport=httpx.MockTransport(handler)
        ) as aio:
            for invalid in (
                {"http_client": aio},
                {"async_http_client": http},
                {"http_client": http, "transport": httpx.MockTransport(handler)},
                {
                    "async_http_client": aio,
                    "async_transport": httpx.MockTransport(handler),
                },
                {"transport": object()},
                {"async_transport": object()},
                {"timeout": float("nan")},
            ):
                with pytest.raises(ConfigurationError):
                    Client(credentials=credentials, **invalid)
            async with Client(
                credentials=credentials,
                timeout=4.0,
                http_client=http,
                async_http_client=aio,
            ) as client:
                OrderAPI(client).preorder(**vector["params"])
                await AsyncOrderAPI(client).preorder(**vector["params"])
            assert not http.is_closed and not aio.is_closed

    with httpx.Client(
        auth=unexpected_auth, transport=httpx.MockTransport(handler)
    ) as http:
        asyncio.run(run(http))


def test_sync_scope_does_not_open_async_pool(credentials, vector):
    def unexpected(request):
        pytest.fail("Synchronous scope must not send asynchronous requests")

    with Client(
        credentials=credentials, async_transport=httpx.MockTransport(unexpected)
    ) as client:
        with pytest.raises(ConfigurationError):
            asyncio.run(AsyncOrderAPI(client).preorder(**vector["params"]))


def test_invalid_request(credentials, vector):
    def handler(request):
        pytest.fail("invalid input reached transport")

    with Client(
        credentials=credentials, transport=httpx.MockTransport(handler)
    ) as client:
        order = OrderAPI(client)
        required = vector["params"]["payment_required"]
        with pytest.raises(RequestError):
            client._execute("v3.transaction.jsapi", required)
        for change in (
            {"pay_type": "OTHER"},
            {"expires_at": str(vector["timestamp"] + 901)},
            {"expires_at": str(vector["timestamp"])},
            {"pay_items": []},
            {"skill_info": {**required["skill_info"], "unknown": "oops"}},
            {
                "pay_items": [
                    {
                        "pay_data": {"type": "h5_url", "value": "https://user@host/"},
                        "product_id": "a",
                    }
                ]
            },
            {
                "pay_items": [
                    {
                        "pay_data": {
                            "type": "code_url",
                            "value": "weixin://wxpay/bizpayurl?pr=1&pr=2",
                        },
                        "product_id": "a",
                    }
                ]
            },
        ):
            with pytest.raises(RequestError):
                order.preorder(payment_required={**required, **change})


@pytest.mark.parametrize(
    "case",
    ["redirect", "api", "bad_input", "transport", "duplicate", "size", "unknown"],
)
@pytest.mark.parametrize("asynchronous", [False, True])
def test_failure(credentials, vector, case, asynchronous):
    count = 0

    def handler(request):
        nonlocal count
        count += 1
        if case == "redirect":
            return httpx.Response(302, headers={"location": "https://example.org/"})
        if case == "transport":
            raise httpx.ReadError("sensitive")
        if case == "api":
            return httpx.Response(500, json={**vector["error"], "message": "sensitive"})
        if case == "bad_input":
            return httpx.Response(
                400, json={"code": "PARAM_ERROR", "message": "sensitive"}
            )
        if case == "duplicate":
            return httpx.Response(
                200, content=b'{"payment_code":"sensitive","payment_code":"another"}'
            )
        if case == "size":
            return httpx.Response(200, content=b"x" * 16385)
        return httpx.Response(200, json={**vector["success"], "unknown": "sensitive"})

    async def run():
        async with Client(
            credentials=credentials, async_transport=httpx.MockTransport(handler)
        ) as client:
            await AsyncOrderAPI(client).preorder(**vector["params"])

    error = {
        "transport": TransportError,
        "api": X402APIError,
        "bad_input": X402APIError,
        "redirect": X402APIError,
    }.get(case, ResponseError)
    with pytest.raises(error) as exc:
        if asynchronous:
            asyncio.run(run())
        else:
            with Client(
                credentials=credentials, transport=httpx.MockTransport(handler)
            ) as client:
                OrderAPI(client).preorder(**vector["params"])
    assert "sensitive" not in str(exc.value)
    if case == "api":
        assert exc.value.code == "SYSTEM_ERROR"
    if case == "bad_input":
        assert exc.value.code == "PARAM_ERROR"
    assert count == 1


@pytest.mark.parametrize("asynchronous", [False, True])
def test_pay_data_value_boundary_and_v3_links(credentials, vector, asynchronous):
    cases = map(json.loads, (_FIXTURE.parent / "routes.jsonl").read_text().splitlines())
    links = [
        row["success"]["h5_url"]
        for row in cases
        if isinstance(row["success"], dict) and "h5_url" in row["success"]
    ]
    assert len(links) == 7 and {len(value) for value in links} == {86, 90}
    payload = vector["params"]["payment_required"]
    data = payload["pay_items"][2]["pay_data"]
    assert data["type"] == "h5_url"
    good = data["value"].ljust(64, "x")
    sent = []

    def handler(request):
        sent.append(
            json.loads(request.content)["payment_required"]["pay_items"][2]["pay_data"][
                "value"
            ]
        )
        return httpx.Response(200, json=vector["success"])

    async def run():
        async with Client(
            credentials=credentials,
            transport=httpx.MockTransport(handler),
            async_transport=httpx.MockTransport(handler),
        ) as client:
            order = AsyncOrderAPI(client) if asynchronous else OrderAPI(client)
            for value in [*links, good + "X", good]:
                data["value"] = value
                if value == good:
                    result = order.preorder(**vector["params"])
                    if asynchronous:
                        await result
                else:
                    with pytest.raises(RequestError) as error:
                        result = order.preorder(**vector["params"])
                        if asynchronous:
                            await result
                    message = str(error.value)
                    assert "pay_items[2].pay_data.value" in message
                    assert str(len(value)) in message and "64" in message
                    assert "https" not in message and "prepay_id" not in message
                    assert data["value"] == value
                    assert sent == []

    asyncio.run(run())
    assert sent == [good]
