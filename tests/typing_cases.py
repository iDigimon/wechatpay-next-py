"""Static consumer examples for both clients, checked by tools/check_typing.py."""

from typing import TYPE_CHECKING, Union

from pydantic import BaseModel
from typing_extensions import assert_type

from wechatpay_next_py import AsyncClient, Client, v2
from wechatpay_next_py.callback import Notification, Notifications
from wechatpay_next_py.models import requests, responses

if TYPE_CHECKING:

    async def consumer(
        client: Client,
        other: AsyncClient,
        legacy: v2.Client,
        async_legacy: v2.AsyncClient,
        receiver: Notifications,
        scenario: str,
    ) -> None:
        amount: requests.RefundRequestAmount = {
            "refund": 1,
            "total": 2,
            "currency": "CNY",
        }
        client.refund.domestic.refunds.create(
            out_trade_no="ORDER1", out_refund_no="REF1", amount=amount
        )
        await other.refund.domestic.refunds.create(
            transaction_id="TX100", out_refund_no="REF1", amount=amount
        )
        client.refund.domestic.refunds.create(  # expect: reportCallIssue
            out_refund_no="REF1", amount=amount
        )
        await other.refund.domestic.refunds.create(  # expect: reportCallIssue
            transaction_id="TX100",
            out_trade_no="ORDER1",
            out_refund_no="REF1",
            amount=amount,
        )
        client.pay.transactions(  # expect: reportCallIssue
            out_trade_no="ORDER1", transaction_id="TX100"
        )
        await other.pay.transactions()  # expect: reportCallIssue
        assert_type(
            client.pay.transactions(out_trade_no="ORDER1"), responses.Transaction
        )
        assert_type(
            await other.pay.transactions(transaction_id="TX100"),
            responses.TransactionById,
        )
        client.wrong_resource  # expect: reportAttributeAccessIssue
        requests.UnknownParams  # expect: reportAttributeAccessIssue
        responses.UnknownModel  # expect: reportAttributeAccessIssue

        legacy.pay.order_query(out_trade_no="ORDER1")
        await async_legacy.pay.order_query(transaction_id="TX100")
        legacy.pay.refund_query(transaction_id="TX100", refund_id="R100")
        await async_legacy.papay.query_contract(plan_id="1", contract_code="C")
        legacy.pay.order_query()  # expect: reportCallIssue
        await async_legacy.pay.order_query(  # expect: reportCallIssue
            out_trade_no="ORDER1", transaction_id="TX100"
        )
        legacy.pay.refund_query(  # expect: reportCallIssue
            out_trade_no="ORDER1", refund_id="R100"
        )
        await async_legacy.papay.query_contract(plan_id="1")  # expect: reportCallIssue
        assert_type(
            receiver.parse("payment", {}, b"").plaintext, responses.PaidTransaction
        )
        assert_type(
            receiver.parse("partner_product_coupon", {}, b"").plaintext,
            Union[
                responses.PartnerProductCouponNotificationData,
                responses.PartnerProductImageNotificationData,
            ],
        )
        assert_type(receiver.parse(scenario, {}, b""), Notification[BaseModel])
