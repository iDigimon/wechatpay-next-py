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

from wechatpay_next_py import AsyncClient, Client, ConfigurationError, PartnerClient
from wechatpay_next_py._generated.operations import OPERATIONS
from wechatpay_next_py._generated.rules import RULES

credentials = wire.credentials


@pytest.mark.parametrize("api", ["api", "aio_api"])
def test_cold_imports(api):
    probe = """
import sys
import typing
import wechatpay_next_py as sdk
assert "Client" in dir(sdk)
assert "wechatpay_next_py.client" not in sys.modules
assert sdk.Client is vars(sdk)["Client"]
from wechatpay_next_py import {api} as resources
root = resources.MerchantResources()
assert "pay" in dir(root)
assert "wechatpay_next_py.{api}.merchant_pay" not in sys.modules
resource = root.pay.transactions
assert root.pay.transactions is resource
from wechatpay_next_py.models import requests, responses
assert "JsapiPrepayParams" in dir(requests)
assert "Transaction" in dir(responses)
def models():
    return set(k.split(".")[-1] for k in sys.modules if k.startswith("wechatpay_next_py.models._"))
assert not models(), models()
assert not hasattr(requests,"__invalid") and not hasattr(responses,"Unknown")
assert not models()
hints = typing.get_type_hints(resource.jsapi)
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
    from wechatpay_next_py.models import requests, responses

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
    from wechatpay_next_py.models.responses import Transaction

    handler = Mock(side_effect=AssertionError("preload must never send"))
    options = dict(**credentials[0], transport=httpx.MockTransport(handler))
    with Client(**options) as first, Client(**options) as second:
        with ThreadPoolExecutor(max_workers=6) as pool:
            paths = list(pool.map(lambda _: first.pay.transactions, range(24)))
        assert all(value is first.pay.transactions for value in paths)
        for bad in (
            (),
            ("pay",),
            ("pay.transactions", "unknown"),
            ("close",),
            ("_http",),
            (None,),
        ):
            with pytest.raises(ConfigurationError):
                second.preload(*bad)
        assert "pay" not in vars(second)
        second.preload("pay.transactions", "pay.transactions.jsapi")
        assert "transactions" in vars(vars(second)["pay"])
        assert Transaction.__pydantic_complete__
        assert first.pay.transactions is not second.pay.transactions
        assert second.pay.transactions._client is second
    with pytest.raises(ConfigurationError):
        second.preload("pay.transactions")
    with PartnerClient(**options, partner_type="bank") as partner:
        with pytest.raises(ConfigurationError):
            partner.preload("pay.partner.transactions")

    async def run():
        async with AsyncClient(**options) as client:
            client.preload("pay.transactions", "refund.domestic.refunds.create")
            assert "pay" in vars(client) and "refund" in vars(client)
            assert get_type_hints(client.pay.transactions.jsapi)["return"]

    asyncio.run(run())
    handler.assert_not_called()


def test_documentation_matches_wire_contracts():
    from wechatpay_next_py.models import requests, responses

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
