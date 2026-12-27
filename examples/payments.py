"""Reusable examples using an existing client or trusted callback configuration."""

from typing import Mapping

from wechatpay_next import Client, PartnerClient
from wechatpay_next.aio_api.pay.order import PartnerOrderAPI
from wechatpay_next.api.pay.order import OrderAPI
from wechatpay_next.callback import Notifications
from wechatpay_next.models.responses import PaidTransaction, PartnerTransaction


def jsapi_payment(
    client: Client, *, number: str, openid: str, total: int, notify_url: str
) -> dict[str, str]:
    """Create a JSAPI order and return the parameters to deliver to the payer."""
    order = OrderAPI(client).jsapi(
        description="订单支付",
        out_trade_no=number,
        payer={"openid": openid},
        amount={"total": total, "currency": "CNY"},
        notify_url=notify_url,
    )
    return client.frontend.payment(channel="jsapi", prepay_id=order.prepay_id)


async def query_partner_order(
    client: PartnerClient, *, sub_mchid: str, number: str
) -> PartnerTransaction:
    """Query an existing order with the trusted sub-merchant ID."""
    return await PartnerOrderAPI(client).query(sub_mchid=sub_mchid, out_trade_no=number)


def verify_payment(
    receiver: Notifications,
    headers: Mapping[str, str],
    body: bytes,
    *,
    number: str,
    total: int,
) -> tuple[str, PaidTransaction]:
    """Match a verified payment with the merchant's original order.

    The caller must record the event and transaction atomically and idempotently
    before acknowledging the notification.
    """
    event = receiver.parse("payment", headers, body)
    payment = event.plaintext
    if (
        not isinstance(payment, PaidTransaction)
        or payment.out_trade_no != number
        or payment.trade_state != "SUCCESS"
        or payment.amount.total != total
        or payment.amount.currency != "CNY"
    ):
        raise ValueError("payment does not match the local order")
    return event.id, payment
