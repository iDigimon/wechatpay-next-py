"""Check the examples without opening real connections."""

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

from examples.payments import jsapi_payment, query_partner_order
from wechatpay_next import Client, PartnerClient


def test_jsapi_parameters():
    client = Mock(spec=Client)
    client.frontend = Mock()
    client._execute.return_value = SimpleNamespace(prepay_id="wxTest")
    result = jsapi_payment(
        client,
        number="ORDER001",
        openid="openid",
        total=25,
        notify_url="https://example.org/notify",
    )
    assert result is client.frontend.payment.return_value
    client.frontend.payment.assert_called_once_with(channel="jsapi", prepay_id="wxTest")
    assert client._execute.call_args.args[1]["amount"] == {
        "total": 25,
        "currency": "CNY",
    }


def test_partner_query():
    client = Mock(spec=PartnerClient)
    client._aexecute = AsyncMock()
    asyncio.run(query_partner_order(client, sub_mchid="123", number="ORDER001"))
    client._aexecute.assert_awaited_once_with(
        "v3.partner.transactions.getByOutTradeNo",
        {"sub_mchid": "123", "out_trade_no": "ORDER001"},
    )
