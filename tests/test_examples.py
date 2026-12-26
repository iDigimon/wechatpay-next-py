"""Check the examples without opening real connections."""

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

from examples.payments import jsapi_payment, query_partner_order


def test_jsapi_parameters():
    client = Mock()
    client.pay.transactions.jsapi.return_value = SimpleNamespace(prepay_id="wxTest")
    result = jsapi_payment(
        client,
        number="ORDER001",
        openid="openid",
        total=25,
        notify_url="https://example.org/notify",
    )
    assert result is client.frontend.payment.return_value
    client.frontend.payment.assert_called_once_with(channel="jsapi", prepay_id="wxTest")
    assert client.pay.transactions.jsapi.call_args.kwargs["amount"] == {
        "total": 25,
        "currency": "CNY",
    }


def test_partner_query():
    client = AsyncMock()
    asyncio.run(query_partner_order(client, sub_mchid="123", number="ORDER001"))
    client.pay.partner.transactions.assert_awaited_once_with(
        sub_mchid="123", out_trade_no="ORDER001"
    )
