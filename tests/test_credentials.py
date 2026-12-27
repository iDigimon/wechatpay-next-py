"""V3 credential isolation and explicit merchant, partner and I/O boundaries."""

import asyncio
from dataclasses import FrozenInstanceError
from unittest.mock import Mock

import httpx
import pytest
import test_v3 as wire
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from wechatpay_next import (
    Client,
    ConfigurationError,
    PartnerClient,
    RequestError,
    ResponseError,
    V3Credentials,
)
from wechatpay_next.models import responses

credentials = wire.credentials
sessions = wire.sessions


@pytest.fixture(scope="module")
def fields():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    platform = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return {
        "app_id": "wxExample",
        "mch_id": "1900000001",
        "merchant_serial_no": "FA",
        "merchant_private_key": key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
        "platform_keys": {
            "PUB_KEY_ID_01": platform.public_key().public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        },
    }


def test_credential_snapshot_and_redaction(fields):
    mapping = dict(fields["platform_keys"])
    credentials = V3Credentials(**{**fields, "platform_keys": mapping})
    mapping.clear()
    assert credentials.platform_keys == fields["platform_keys"]
    assert not hasattr(credentials, "merchant_private_key")
    for value in ("PRIVATE KEY", "PUBLIC KEY", fields["mch_id"], fields["app_id"]):
        assert value not in repr(credentials)
    with pytest.raises(FrozenInstanceError):
        credentials.mch_id = "1"
    with pytest.raises(TypeError):
        credentials.platform_keys["PUB_KEY_ID_01"] = b"changed"
    message = b"malformed-private-material"
    with pytest.raises(ConfigurationError) as error:
        V3Credentials(**{**fields, "merchant_private_key": message})
    assert message.decode() not in str(error.value)


@pytest.mark.parametrize(
    "change",
    [
        {"mch_id": "invalid"},
        {"app_id": ""},
        {"merchant_serial_no": "a1"},
        {"merchant_private_key": bytearray(b"mutable")},
        {"platform_keys": None},
        {"platform_keys": {}},
        {"platform_keys": {"PUB_KEY_ID_01": bytearray(b"mutable")}},
        {"active_platform_id": "PUB_KEY_ID_02"},
    ],
)
def test_invalid_credentials(fields, change):
    with pytest.raises(ConfigurationError):
        V3Credentials(**{**fields, **change})


def test_active_platform_key_is_bound_to_each_client(fields, credentials):
    from wechatpay_next.api.pay.order import OrderAPI

    keys = {**fields["platform_keys"], **credentials[0]["credentials"].platform_keys}
    settings = dict(fields, platform_keys=keys, app_id=wire.APP)
    handler = Mock(side_effect=AssertionError("no request expected"))
    transport = httpx.MockTransport(handler)
    with pytest.raises(ConfigurationError, match="active platform key"):
        Client(credentials=V3Credentials(**settings), transport=transport)
    handler.side_effect = None
    row = _route("v3.transactions.getByOutTradeNo")
    for active in keys:
        identity = V3Credentials(**settings, active_platform_id=active)
        handler.return_value = wire.signed(credentials[2], row["success"])
        with Client(credentials=identity, transport=transport) as client:
            OrderAPI(client).query(**row["params"])
        assert handler.call_args.args[0].headers["Wechatpay-Serial"] == active
    assert handler.call_count == len(keys)


@pytest.mark.parametrize("factory", [Client, PartnerClient])
def test_reject_old_and_mixed_constructor_arguments(fields, credentials, factory):
    config = credentials[0]
    with pytest.raises(TypeError):
        factory(**fields)
    with pytest.raises(TypeError):
        factory(**config, **fields)
    with pytest.raises(ConfigurationError):
        factory(credentials=fields)
    with pytest.raises(ConfigurationError):
        factory(**config, max_retries=True)
    if factory is Client:
        with pytest.raises(TypeError):
            factory(**config, partner_type="platform")
    else:
        with pytest.raises(ConfigurationError):
            factory(**config, partner_type="unknown")


def test_partner_and_merchant_bindings(credentials):
    from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
    from wechatpay_next.aio_api.pay.order import PartnerOrderAPI as AsyncPartnerOrderAPI
    from wechatpay_next.api.pay.order import OrderAPI, PartnerOrderAPI

    handler = Mock(side_effect=AssertionError("no request expected"))
    identity = credentials[0]["credentials"]

    def check(client, role):
        assert client.credentials is identity
        assert client.role == role
        assert client.mch_id == identity.mch_id
        assert client.app_id == identity.app_id
        assert client.partner_type == (
            "service_provider" if role == "partner" else None
        )
        with pytest.raises(AttributeError):
            client.role = "other"
        with pytest.raises(AttributeError):
            client.credentials = credentials
        for old in ("pay", "bill", "download", "refund"):
            assert not hasattr(client, old)
        for cls in (OrderAPI, PartnerOrderAPI, AsyncOrderAPI, AsyncPartnerOrderAPI):
            if (cls in (OrderAPI, AsyncOrderAPI)) == (role == "merchant"):
                assert cls(client)._client is client
            else:
                with pytest.raises(ConfigurationError):
                    cls(client)

    with httpx.Client(transport=httpx.MockTransport(handler)) as pool:
        with Client(credentials=identity, http_client=pool) as client:
            check(client, "merchant")
        with PartnerClient(credentials=identity, http_client=pool) as partner:
            check(partner, "partner")
        assert not pool.is_closed

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as pool:
            async with Client(credentials=identity, async_http_client=pool) as client:
                check(client, "merchant")
            async with PartnerClient(
                credentials=identity, async_http_client=pool
            ) as partner:
                check(partner, "partner")
            assert not pool.is_closed

    asyncio.run(run())
    handler.assert_not_called()


def test_cross_protocol_credentials_and_orders(fields, credentials):
    from wechatpay_next import v2, x402
    from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
    from wechatpay_next.api.pay.order import OrderAPI
    from wechatpay_next.v2.aio_api.pay.order import OrderAPI as AsyncV2OrderAPI
    from wechatpay_next.v2.api.pay.order import OrderAPI as V2OrderAPI
    from wechatpay_next.x402.aio_api.order import OrderAPI as AsyncDeveloperOrderAPI
    from wechatpay_next.x402.api.order import OrderAPI as DeveloperOrderAPI

    merchant = credentials[0]["credentials"]
    legacy = v2.Credentials(fields["app_id"], fields["mch_id"], "a" * 32)
    developer = x402.Credentials("developer", "pub", fields["merchant_private_key"])
    for matrix in (
        (
            (merchant, Client, OrderAPI),
            (legacy, v2.Client, V2OrderAPI),
            (developer, x402.Client, DeveloperOrderAPI),
        ),
        (
            (merchant, Client, AsyncOrderAPI),
            (legacy, v2.Client, AsyncV2OrderAPI),
            (developer, x402.Client, AsyncDeveloperOrderAPI),
        ),
    ):
        for identity, client_type, order in matrix:
            for other, other_client, _ in matrix:
                if other is identity:
                    continue
                with pytest.raises(ConfigurationError):
                    client_type(credentials=other)
                # Binding must fail by type before inspecting any connection state.
                with pytest.raises(ConfigurationError):
                    order(object.__new__(other_client))


def _route(identifier):
    return next(row for row in wire.ROUTES if row["id"] == identifier)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("role", ["merchant", "partner"])
def test_same_refund_request_uses_the_bound_product(sessions, asynchronous, role):
    get, handler, _, platform, run = sessions
    client = get(role, None)
    partner = role == "partner"
    entity = "PartnerRefundAPI" if partner else "RefundAPI"
    regular = wire.bind(client, f"pay.refund.{entity}.query", asynchronous)
    score = wire.bind(client, f"pay.score.refund.{entity}.query", asynchronous)
    score_model = (
        responses.PartnerPayScoreRefund if partner else responses.PayScoreRefund
    )
    row = _route("v3.partner.refunds.get" if partner else "v3.refunds.get")

    def query(method, data):
        handler.return_value = wire.signed(platform, data)
        result = method(**row["params"])
        return run(result) if asynchronous else result

    handler.reset_mock()
    assert type(query(regular, row["success"])) is responses.Refund
    assert type(query(score, row["success"])) is score_model
    missing = dict(row["success"])
    del missing["funds_account"]
    with pytest.raises(ResponseError, match="invalid Refund response"):
        query(regular, missing)
    if partner:
        with pytest.raises(
            ResponseError, match="invalid PartnerPayScoreRefund response"
        ):
            query(score, missing)
    else:
        assert query(score, missing).funds_account is None
    assert handler.call_count == 4
    for call in handler.call_args_list:
        assert call.args[0].url.raw_path.decode() == row["target"]


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("role", ["merchant", "partner"])
def test_order_identifiers_follow_the_bound_role(sessions, asynchronous, role):
    get, handler, _, platform, run = sessions
    client = get(role, None)
    partner = role == "partner"
    name = "PartnerOrderAPI" if partner else "OrderAPI"
    method = wire.bind(client, f"pay.order.{name}.query", asynchronous)
    prefix = "v3.partner" if partner else "v3"
    model = "PartnerTransaction" if partner else "Transaction"

    def query(params):
        result = method(**params)
        return run(result) if asynchronous else result

    handler.reset_mock()
    for key, suffix in (("OutTradeNo", ""), ("TransactionId", "ById")):
        row = _route(f"{prefix}.transactions.getBy{key}")
        handler.return_value = wire.signed(platform, row["success"])
        assert type(query(row["params"])) is getattr(responses, model + suffix)
        assert handler.call_args.args[0].url.raw_path.decode() == row["target"]
        other = dict(row["params"])
        if partner:
            del other["sub_mchid"]
        else:
            other["sub_mchid"] = "1900000109"
        with pytest.raises(RequestError):
            query(other)
    assert handler.call_count == 2
