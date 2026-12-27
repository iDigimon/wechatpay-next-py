"""Static consumer examples for both API modes, checked by tools/check_typing.py."""

from typing import TYPE_CHECKING, Any, Union

from pydantic import BaseModel
from typing_extensions import assert_type

from wechatpay_next import (
    Client,
    PartnerClient,
    V3Credentials,
    v2,
    x402,
)
from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
from wechatpay_next.aio_api.pay.order import PartnerOrderAPI as AsyncPartnerOrderAPI
from wechatpay_next.aio_api.pay.refund import RefundAPI as AsyncRefundAPI
from wechatpay_next.aio_api.pay.score.refund import RefundAPI as AsyncScoreRefundAPI
from wechatpay_next.api.pay.order import OrderAPI, PartnerOrderAPI
from wechatpay_next.api.pay.refund import RefundAPI
from wechatpay_next.api.pay.score.refund import RefundAPI as ScoreRefundAPI
from wechatpay_next.callback import Notification, Notifications
from wechatpay_next.models import requests, responses
from wechatpay_next.v2 import models as legacy_models
from wechatpay_next.v2.aio_api.papay import order as async_papay_order
from wechatpay_next.v2.aio_api.papay import refund as async_papay_refund
from wechatpay_next.v2.aio_api.papay.contract import (
    ContractAPI as LegacyAsyncContractAPI,
)
from wechatpay_next.v2.aio_api.pay.order import OrderAPI as LegacyAsyncOrderAPI
from wechatpay_next.v2.aio_api.pay.order import (
    PartnerOrderAPI as LegacyAsyncPartnerOrderAPI,
)
from wechatpay_next.v2.api.papay import order as papay_order
from wechatpay_next.v2.api.papay import refund as papay_refund
from wechatpay_next.v2.api.pay.order import OrderAPI as LegacyOrderAPI
from wechatpay_next.v2.api.pay.order import PartnerOrderAPI as LegacyPartnerOrderAPI
from wechatpay_next.v2.api.pay.refund import RefundAPI as LegacyRefundAPI
from wechatpay_next.x402.aio_api.order import OrderAPI as AsyncDeveloperOrderAPI
from wechatpay_next.x402.api.order import OrderAPI as DeveloperOrderAPI

if TYPE_CHECKING:

    def medical_launch(
        merchant: Client,
        partner: PartnerClient,
        direct: responses.MedicalOrder,
        indirect: responses.PartnerMedicalOrder,
    ) -> None:
        assert_type(
            merchant.frontend.medical_payment(direct, channel="jsapi"), dict[str, str]
        )
        launch = partner.frontend.medical_payment
        assert_type(launch(indirect, channel="miniapp"), dict[str, str])
        launch(indirect, channel="app")  # expect: reportArgumentType
        launch("prepay", channel="jsapi")  # expect: reportArgumentType

    async def consumer(
        client: Client,
        legacy: v2.Client,
        receiver: Notifications,
        scenario: str,
    ) -> None:
        amount: requests.RefundRequestAmount = {
            "refund": 1,
            "total": 2,
            "currency": "CNY",
        }
        RefundAPI(client).create(
            out_trade_no="ORDER1", out_refund_no="REF1", amount=amount
        )
        await AsyncRefundAPI(client).create(
            transaction_id="TX100", out_refund_no="REF1", amount=amount
        )
        RefundAPI(client).create(  # expect: reportCallIssue
            out_refund_no="REF1", amount=amount
        )
        await AsyncRefundAPI(client).create(  # expect: reportCallIssue
            transaction_id="TX100",
            out_trade_no="ORDER1",
            out_refund_no="REF1",
            amount=amount,
        )
        OrderAPI(client).query(  # expect: reportCallIssue
            out_trade_no="ORDER1", transaction_id="TX100"
        )
        await AsyncOrderAPI(client).query()  # expect: reportCallIssue
        assert_type(
            OrderAPI(client).query(out_trade_no="ORDER1"), responses.Transaction
        )
        assert_type(
            await AsyncOrderAPI(client).query(transaction_id="TX100"),
            responses.TransactionById,
        )
        client.wrong_resource  # expect: reportAttributeAccessIssue
        requests.UnknownParams  # expect: reportAttributeAccessIssue
        responses.UnknownModel  # expect: reportAttributeAccessIssue

        LegacyOrderAPI(legacy).query(out_trade_no="ORDER1")
        await LegacyAsyncOrderAPI(legacy).query(transaction_id="TX100")
        LegacyRefundAPI(legacy).query(transaction_id="TX100", refund_id="R100")
        await LegacyAsyncContractAPI(legacy).query(plan_id="1", contract_code="C")
        LegacyOrderAPI(legacy).query()  # expect: reportCallIssue
        await LegacyAsyncOrderAPI(legacy).query(  # expect: reportCallIssue
            out_trade_no="ORDER1", transaction_id="TX100"
        )
        LegacyRefundAPI(legacy).query(  # expect: reportCallIssue
            out_trade_no="ORDER1", refund_id="R100"
        )
        await LegacyAsyncContractAPI(legacy).query(  # expect: reportCallIssue
            plan_id="1"
        )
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

    async def papay_orders(merchant: v2.Client, partner: v2.PartnerClient) -> None:
        assert_type(
            papay_order.OrderAPI(merchant).query(out_trade_no="P123"),
            legacy_models.PapayOrderQueryResponse,
        )
        assert_type(
            await async_papay_order.PartnerOrderAPI(partner).query(
                sub_mch_id="123", transaction_id="TX100"
            ),
            legacy_models.PartnerPapayOrderQueryResponse,
        )
        assert_type(
            await async_papay_refund.RefundAPI(merchant).create(
                out_trade_no="P@P001", out_refund_no="R", total_fee=2, refund_fee=1
            ),
            legacy_models.PapayRefundResponse,
        )
        assert_type(
            papay_refund.PartnerRefundAPI(partner).create(
                sub_mch_id="123",
                transaction_id="TX",
                out_refund_no="R",
                total_fee=2,
                refund_fee=1,
            ),
            legacy_models.PartnerPapayRefundResponse,
        )
        assert_type(
            papay_refund.RefundAPI(merchant).query(out_refund_no="R"),
            legacy_models.PapayRefundQueryResponse,
        )
        assert_type(
            await async_papay_refund.PartnerRefundAPI(partner).query(
                sub_mch_id="123", refund_id="ID"
            ),
            legacy_models.PartnerPapayRefundQueryResponse,
        )
        papay_order.OrderAPI(partner)  # expect: reportArgumentType
        await async_papay_order.OrderAPI(merchant).query(  # expect: reportCallIssue
            out_trade_no="P123", version="1.0"
        )
        papay_order.PartnerOrderAPI(partner).query(  # expect: reportCallIssue
            transaction_id="TX"
        )
        papay_refund.RefundAPI(merchant).create(  # expect: reportCallIssue
            out_refund_no="R", total_fee=2, refund_fee=1
        )
        await async_papay_refund.RefundAPI(merchant).query(  # expect: reportCallIssue
            transaction_id="TX", refund_id="ID"
        )
        papay_refund.PartnerRefundAPI(partner).query(  # expect: reportCallIssue
            refund_id="ID"
        )

    async def legacy_goods(
        merchant: v2.Client,
        partner: v2.PartnerClient,
        order: legacy_models.UnifiedOrderRequest,
        micro: legacy_models.MicroPayRequest,
        sub_order: legacy_models.PartnerUnifiedOrderRequest,
        sub_micro: legacy_models.PartnerMicroPayRequest,
    ) -> None:
        detail: list[dict[str, Any]] = [
            {"goods_detail": [{"goods_id": "demo", "quantity": 1, "price": 1}]}
        ]
        order["detail"] = detail
        micro["detail"] = detail
        sub_order["detail"] = detail
        sub_micro["detail"] = detail
        LegacyOrderAPI(merchant).create(**order)
        await LegacyAsyncOrderAPI(merchant).micro_pay(**micro)
        LegacyPartnerOrderAPI(partner).micro_pay(**sub_micro)
        await LegacyAsyncPartnerOrderAPI(partner).create(**sub_order)
        order["detail"] = [1]  # expect: reportGeneralTypeIssues
        sub_micro["scene_info"] = detail  # expect: reportGeneralTypeIssues

    async def identities(
        client: Client,
        partner: PartnerClient,
        legacy: v2.Client,
        developer: x402.Client,
        payload: x402.PaymentRequired,
        credentials: V3Credentials,
    ) -> None:
        assert_type(
            PartnerOrderAPI(partner).query(sub_mchid="123", out_trade_no="N"),
            responses.PartnerTransaction,
        )
        assert_type(
            await AsyncPartnerOrderAPI(partner).query(
                sub_mchid="123", transaction_id="T"
            ),
            responses.PartnerTransactionById,
        )
        assert_type(RefundAPI(client).query(out_refund_no="N"), responses.Refund)
        assert_type(
            await AsyncRefundAPI(client).query(out_refund_no="N"), responses.Refund
        )
        assert_type(
            ScoreRefundAPI(client).query(out_refund_no="N"), responses.PayScoreRefund
        )
        assert_type(
            await AsyncScoreRefundAPI(client).query(out_refund_no="N"),
            responses.PayScoreRefund,
        )
        result = DeveloperOrderAPI(developer).preorder(payment_required=payload)
        assert_type(result, x402.PreorderResult)
        assert_type(
            await AsyncDeveloperOrderAPI(developer).preorder(payment_required=payload),
            x402.PreorderResult,
        )
        AsyncOrderAPI(partner)  # expect: reportArgumentType
        OrderAPI(partner)  # expect: reportArgumentType
        PartnerOrderAPI(client)  # expect: reportArgumentType
        AsyncPartnerOrderAPI(client)  # expect: reportArgumentType
        LegacyOrderAPI(client)  # expect: reportArgumentType
        LegacyPartnerOrderAPI(legacy)  # expect: reportArgumentType
        DeveloperOrderAPI(client)  # expect: reportArgumentType
        AsyncDeveloperOrderAPI(legacy)  # expect: reportArgumentType
        DeveloperOrderAPI(developer).payment_required(
            result,
            status=401,  # expect: reportArgumentType
        )
        Client(credentials=developer.credentials)  # expect: reportArgumentType
        v2.Client(credentials=credentials)  # expect: reportArgumentType
        x402.Client(credentials=credentials)  # expect: reportArgumentType
        client.pay  # expect: reportAttributeAccessIssue
        legacy.pay  # expect: reportAttributeAccessIssue
        developer.preorder  # expect: reportAttributeAccessIssue
