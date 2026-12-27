"""Public imports, reflection and client-local caches without any network I/O."""

import asyncio
import pickle
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import get_type_hints
from unittest.mock import Mock

import httpx
import pytest
import test_v3 as wire

from wechatpay_next import Client, ConfigurationError, PartnerClient
from wechatpay_next._generated.operations import OPERATIONS
from wechatpay_next._generated.rules import RULES

credentials = wire.credentials
sessions = wire.sessions


@pytest.mark.parametrize("api", ["api", "aio_api"])
def test_cold_imports(api):
    probe = """
import sys
import typing
import wechatpay_next as sdk
assert "Client" in dir(sdk)
assert "V3Credentials" in dir(sdk)
assert "wechatpay_next.credentials" not in sys.modules
assert "wechatpay_next.client" not in sys.modules
assert sdk.V3Credentials is vars(sdk)["V3Credentials"]
assert "wechatpay_next.client" not in sys.modules
assert sdk.Client is vars(sdk)["Client"]
assert "wechatpay_next.{api}.pay.order" not in sys.modules
from wechatpay_next.{api}.pay.order import OrderAPI
assert "wechatpay_next.{api}.pay.refund" not in sys.modules
assert "wechatpay_next.{api}.pay.score.order" not in sys.modules
from wechatpay_next.models import requests, responses
assert "JsapiPrepayParams" in dir(requests)
assert "Transaction" in dir(responses)
def models():
    return set(k.split(".")[-1] for k in sys.modules if k.startswith("wechatpay_next.models._"))
assert not models(), models()
assert not hasattr(requests,"__invalid") and not hasattr(responses,"Unknown")
assert not models()
hints = typing.get_type_hints(OrderAPI.jsapi)
assert hints["return"] is responses.JsapiPrepayResponse
assert typing.get_args(hints["fields"])[0] is requests.JsapiPrepayParams
assert "_requests_pay" in models()
assert not any("refund" in name or "marketing" in name for name in models())
assert requests.JsapiPrepayParams is vars(requests)["JsapiPrepayParams"]
"""
    subprocess.run(
        [sys.executable, "-W", "error", "-c", probe.format(api=api)], check=True
    )


def test_public_model_identity_and_signatures():
    from wechatpay_next.models import requests, responses

    for module in (requests, responses):
        for name in module.__all__:
            typ = getattr(module, name)
            assert typ.__name__ == name
            assert typ.__module__ == module.__name__
            assert pickle.loads(pickle.dumps(typ)) is typ
            assert set(typ.__annotations__) <= get_type_hints(typ).keys()
    variants = [op for op in OPERATIONS.values() if "requestTypes" in op]
    assert len(variants) == 29 and len({op["params"] for op in variants}) == 21
    for op in variants:
        group = set(RULES[op["params"]]["$oneOf"])
        choices = [getattr(requests, name) for name in op["requestTypes"]]
        assert len(group) == len(choices)
        assert {frozenset(group & c.__required_keys__) for c in choices} == {
            frozenset([key]) for key in group
        }
        assert all(not group.intersection(c.__optional_keys__) for c in choices)


def test_resource_preload(credentials):
    from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
    from wechatpay_next.aio_api.pay.refund import RefundAPI as AsyncRefundAPI
    from wechatpay_next.api.pay.bill import BillAPI
    from wechatpay_next.api.pay.order import OrderAPI, PartnerOrderAPI
    from wechatpay_next.models.responses import (
        JsapiPrepayResponse,
        Refund,
        Transaction,
        TransactionById,
    )

    handler = Mock(side_effect=AssertionError("preload must never send"))
    options = dict(**credentials[0], transport=httpx.MockTransport(handler))
    with Client(**options) as first, Client(**options) as second:
        orders = OrderAPI(first)
        others = OrderAPI(second)
        for bad in (
            (),
            ("pay.transactions",),
            (OrderAPI.query,),
            (first.close,),
            (orders,),
            (orders.query, others.query),
            (orders.query, AsyncOrderAPI(second).query),
            (BillAPI(first).download,),
            (None,),
        ):
            with pytest.raises(ConfigurationError):
                first.preload(*bad)
        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(first.preload, [orders.query] * 24))
        first.preload(orders.query, orders.jsapi, orders.query)
        second.preload(others.query)
        assert Transaction.__pydantic_complete__
        assert TransactionById.__pydantic_complete__
        assert JsapiPrepayResponse.__pydantic_complete__
        assert orders._client is first and others._client is second
    with pytest.raises(ConfigurationError, match="closed"):
        second.preload(others.query)
    with PartnerClient(**options, partner_type="bank") as partner:
        with pytest.raises(ConfigurationError, match="identity"):
            partner.preload(PartnerOrderAPI(partner).query)
    with PartnerClient(**options, partner_type="platform") as partner:
        partner_orders = PartnerOrderAPI(partner)
        partner.preload(partner_orders.query)
        with pytest.raises(ConfigurationError, match="identity"):
            partner.preload(partner_orders.jsapi)

    async def run():
        async with Client(**options) as client:
            orders = AsyncOrderAPI(client)
            client.preload(
                OrderAPI(client).query, orders.query, AsyncRefundAPI(client).create
            )
            assert Refund.__pydantic_complete__
            assert get_type_hints(orders.jsapi)["return"] is JsapiPrepayResponse

    asyncio.run(run())
    handler.assert_not_called()


@pytest.mark.parametrize("asynchronous", [False, True])
def test_preload_all_advertised_operations(sessions, asynchronous):
    from wechatpay_next.models import responses

    get, handler, *_ = sessions
    handler.reset_mock()
    for identifier, contract in wire.CONTRACTS.items():
        category = (contract.get("partnerTypes") or [None])[0]
        client = get(contract["role"], category)
        method = wire.bind(client, wire.public_path(contract), asynchronous)
        client.preload(method)
        result = OPERATIONS[identifier]["result"]
        if result not in ("void", "Buffer"):
            assert getattr(responses, result).__pydantic_complete__
    handler.assert_not_called()


def test_documentation_matches_wire_contracts():
    from wechatpay_next.models import requests, responses

    counts = [0, 0]
    for name, shape in RULES.items():
        response = name in responses.__all__
        cls = getattr(responses if response else requests, name)
        for key, rule in shape.items():
            if key.startswith("$"):
                continue
            field = key.rstrip("?")
            if field == "from":
                field = "from_"
            counts[int(response)] += 1
            description = next(
                line.split(": ", 1)[1]
                for line in cls.__doc__.splitlines()
                if line.strip().startswith(field + ": ")
            )
            assert not description.startswith(field + "。"), (name, field)
            if (
                field == "amount"
                and isinstance(rule, str)
                and rule in {"positive", "uint", "integer", "int32", "positiveInt32"}
            ):
                assert "金额对象" not in description
    assert counts == [2890, 3350]
    assert "6144 字节" in requests.JsapiPrepayParams.__doc__
    assert "最多 127 个字符" in requests.JsapiPrepayParams.__doc__
    name_info = next(
        line
        for line in requests.TransferCreateParams.__doc__.splitlines()
        if "user_name:" in line
    )
    assert "加密" in name_info and "选填" not in name_info
    assert "30 分" in name_info and "200000 分" in name_info
    assert "必须且只能选一项" in requests.RefundCreateParams.__doc__
    assert "填写时还需提供 mchid" in requests.ProductUserPayment.__doc__


def test_generator_refuses_missing_business_descriptions():
    from tools.generate_models import field_doc

    with pytest.raises(ValueError, match="Missing description for Example.amount"):
        field_doc("Example", {"amount": "uint"}, "amount", "uint", {}, {}, set(), False)
