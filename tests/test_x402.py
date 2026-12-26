"""Test the x402 contract with offline vectors and an ephemeral developer key."""

import asyncio
import base64
import json
import re
from pathlib import Path

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next_py.exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    TransportError,
)
from wechatpay_next_py.x402 import AsyncClient, Client, X402APIError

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


@pytest.fixture
def vector(monkeypatch):
    row = json.loads(_FIXTURE.read_text(encoding="utf8"))
    monkeypatch.setattr(
        "wechatpay_next_py.x402.client.time.time", lambda: row["timestamp"]
    )
    monkeypatch.setattr(
        "wechatpay_next_py.x402.client.secrets.token_hex", lambda _: row["nonce"]
    )
    return row


@pytest.mark.parametrize("asynchronous", [False, True])
def test_preorder(config, vector, private_key, asynchronous):
    def handler(request):
        assert str(request.url) == "https://aipay.wxpapp.weixin.qq.com/aipay/preorder"
        assert request.method == "POST"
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

    def deliver(client, result):
        assert result.payment_code == vector["success"]["payment_code"]
        assert result.payment_code not in repr(result)
        with pytest.raises(RequestError):
            client.payment_required(result, status=500)
        response = client.payment_required(result, include_body=True)
        assert response.status_code == 402
        assert response.headers["cache-control"] == "no-store"
        assert (
            response.headers["weixinpay-required"] == vector["success"]["payment_code"]
        )
        assert response.json() == {
            "WeixinPay-Required": response.headers["weixinpay-required"]
        }
        with pytest.raises(RequestError):
            client.payment_required(result)
        with pytest.raises(RequestError):
            _ = result.payment_code

    async def run():
        async with AsyncClient(
            **config, transport=httpx.MockTransport(handler)
        ) as client:
            deliver(client, await client.preorder(**vector["params"]))

    if asynchronous:
        asyncio.run(run())
    else:
        with Client(**config, transport=httpx.MockTransport(handler)) as client:
            deliver(client, client.preorder(**vector["params"]))


def test_preorder_isolation_and_expiration(config, vector):
    def handler(request):
        return httpx.Response(200, json=vector["success"])

    with (
        Client(**config, transport=httpx.MockTransport(handler)) as client,
        Client(**config, transport=httpx.MockTransport(handler)) as second,
    ):
        result = client.preorder(**vector["params"])
        with pytest.raises(RequestError):
            second.payment_required(result)
        alternate = client.payment_required(result, status=200)
        assert alternate.status_code == 200 and not alternate.content
        result = client.preorder(**vector["params"])
        vector["timestamp"] += 900
        with pytest.raises(RequestError):
            client.payment_required(result)


def test_invalid_request(config, vector):
    def handler(request):
        pytest.fail("invalid input reached transport")

    with pytest.raises(ConfigurationError):
        Client(**{**config, "pub_key_id": "bad\r\nheader"})
    with Client(**config, transport=httpx.MockTransport(handler)) as client:
        required = vector["params"]["payment_required"]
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
                client.preorder(payment_required={**required, **change})


@pytest.mark.parametrize(
    "case", ["redirect", "api", "transport", "duplicate", "size", "unknown"]
)
def test_failure(config, vector, case):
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
        if case == "duplicate":
            return httpx.Response(
                200, content=b'{"payment_code":"sensitive","payment_code":"another"}'
            )
        if case == "size":
            return httpx.Response(200, content=b"x" * 16385)
        return httpx.Response(200, json={**vector["success"], "unknown": "sensitive"})

    with Client(**config, transport=httpx.MockTransport(handler)) as client:
        error = {
            "transport": TransportError,
            "api": X402APIError,
            "redirect": X402APIError,
        }.get(case, ResponseError)
        with pytest.raises(error) as exc:
            client.preorder(**vector["params"])
        assert "sensitive" not in str(exc.value)
        if case == "api":
            assert exc.value.code == "SYSTEM_ERROR"
        assert count == 1


@pytest.mark.parametrize("asynchronous", [False, True])
def test_pay_data_value_boundary_and_v3_links(config, vector, asynchronous):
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
        kind = AsyncClient if asynchronous else Client
        client = kind(**config, transport=httpx.MockTransport(handler))
        try:
            for value in [*links, good + "X", good]:
                data["value"] = value
                if value == good:
                    result = client.preorder(**vector["params"])
                    if asynchronous:
                        await result
                else:
                    with pytest.raises(RequestError) as error:
                        result = client.preorder(**vector["params"])
                        if asynchronous:
                            await result
                    message = str(error.value)
                    assert "pay_items[2].pay_data.value" in message
                    assert str(len(value)) in message and "64" in message
                    assert "https" not in message and "prepay_id" not in message
                    assert data["value"] == value
                    assert sent == []
        finally:
            if asynchronous:
                await client.aclose()
            else:
                client.close()

    asyncio.run(run())
    assert sent == [good]
