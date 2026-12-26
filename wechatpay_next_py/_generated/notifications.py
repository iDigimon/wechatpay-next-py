"""Generated notification signatures from verified callback scenarios."""

from __future__ import annotations

from typing import Literal, Mapping, Optional, Protocol, Union, overload

from pydantic import BaseModel

from ..callback import Notification
from ..models import responses as res


class ParseNotification(Protocol):
    """Map a trusted endpoint name to its possible plaintext types."""

    @overload
    def __call__(
        self,
        scenario: Literal["payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PaidTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.RefundNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerPaidTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerRefundNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["combine"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PaidCombineTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_combine"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerPaidCombineTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["security"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.SecurityNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_security"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerSecurityNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["profitsharing"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.ProfitSharingNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_profitsharing"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerProfitSharingNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["transfer"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TransferNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["transfer_authorization"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TransferAuthorizationNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_merchant_notify"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MerchantSubscriptionData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["complaint"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.ComplaintNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_complaint"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerComplaintNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_ecommerce_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerEcommercePaidTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_ecommerce_combine"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerEcommercePaidCombineTransaction]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_ecommerce_profitsharing"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerEcommerceProfitSharingNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_ecommerce_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerEcommerceRefundNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_ecommerce_withdrawal"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerEcommerceWithdrawalNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["favor_use"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MarketingFavorUseData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["business_circle_authorization"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MarketingCircleAuthorizationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["business_circle_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MarketingCirclePaymentData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["business_circle_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MarketingCircleRefundData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_favor_use"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerMarketingFavorUseData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_business_circle_authorization"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerMarketingCircleAuthorizationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_business_circle_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerMarketingCirclePaymentData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_business_circle_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerMarketingCircleRefundData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_brand_member"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[
        Union[
            res.PartnerBrandMemberCardNotificationData,
            res.PartnerBrandMemberExchangeNotificationData,
            res.PartnerBrandMemberPointsNotificationData,
        ]
    ]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_brand_profitsharing"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerBrandProfitSharingNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_delivery_plan"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerDeliveryPlanNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_product_coupon"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[
        Union[
            res.PartnerProductCouponNotificationData,
            res.PartnerProductImageNotificationData,
        ]
    ]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_parking_fee"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerParkingFeeQueryData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["mobile_plus_contract"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficMobileContractNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["mobile_plus_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficMobilePaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["pay_score_order"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficPayScoreNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["parking_entry"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficParkingEntryNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["parking_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficParkingPaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["traffic_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TrafficRefundNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_mobile_plus_contract"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficMobileContractNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_mobile_plus_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficMobilePaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_pay_score_order"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficPayScoreNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_parking_entry"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficParkingEntryNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_parking_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficParkingPaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_traffic_refund"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerTrafficRefundNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["medical_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.MedicalPaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_medical_payment"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.PartnerMedicalPaymentNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice_title"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.InvoiceTitleNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[
        Union[
            res.InvoiceDiscardNotificationData,
            res.InvoiceInsertNotificationData,
            res.InvoiceIssueNotificationData,
            res.InvoiceReverseNotificationData,
            res.InvoiceTitleNotificationData,
        ]
    ]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice_issue"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.InvoiceIssueNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice_reverse"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.InvoiceReverseNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice_insert"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.InvoiceInsertNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_invoice_discard"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.InvoiceDiscardNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["partner_legacy_violation"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.LegacyViolationData]: ...
    @overload
    def __call__(
        self,
        scenario: Literal["transfer_batch"],
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[res.TransferBatchNotificationData]: ...
    @overload
    def __call__(
        self,
        scenario: str,
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[BaseModel]: ...
