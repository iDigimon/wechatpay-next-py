"""Generated public model names. Resolve each product only on first use."""

from importlib import import_module
from typing import TYPE_CHECKING

from . import Response as Response

_GROUPS = {
    "LegacyBatchCreated": "transfer",
    "LegacyBatchSummary": "transfer",
    "LegacyBatchDetailStatus": "transfer",
    "LegacyBatchQuery": "transfer",
    "LegacyBatchDetail": "transfer",
    "LegacyBatchReceipt": "transfer",
    "LegacyDetailReceipt": "transfer_detail",
    "AppPrepayResponse": "shared",
    "H5PrepayResponse": "shared",
    "NativePrepayResponse": "shared",
    "JsapiPrepayResponse": "shared",
    "TransactionAmount": "pay",
    "TransactionPayer": "shared",
    "TransactionScene": "shared",
    "DeviceScene": "shared",
    "DiscountGoods": "shared",
    "Promotion": "shared",
    "Transaction": "pay",
    "TransactionById": "pay",
    "PaidAmount": "callback",
    "PaidPayer": "callback",
    "PaymentPromotion": "shared",
    "PaidTransaction": "callback",
    "PartnerTransactionPayer": "pay",
    "PartnerTransaction": "pay",
    "PartnerTransactionById": "pay",
    "PartnerPaidPayer": "callback",
    "PartnerPaidTransaction": "callback",
    "RefundAccount": "refund",
    "RefundNotificationAmount": "callback",
    "RefundAmount": "refund",
    "RefundPromotionGoods": "refund",
    "RefundPromotion": "refund",
    "Refund": "refund",
    "RefundNotificationData": "callback",
    "PartnerRefundNotificationData": "callback",
    "CombineTransactionAmount": "combine_transactions",
    "PaidCombineAmount": "shared",
    "CombineTransactionOrder": "combine_transactions",
    "PartnerCombineTransactionOrder": "combine_transactions",
    "PaidCombineOrder": "callback",
    "PartnerPaidCombineOrder": "callback",
    "CombineTransaction": "combine_transactions",
    "PartnerCombineTransaction": "combine_transactions",
    "PaidCombineTransaction": "callback",
    "PartnerPaidCombineTransaction": "callback",
    "SecurityEcho": "security",
    "SecurityNotificationData": "callback",
    "PartnerSecurityNotificationData": "callback",
    "EncryptedPlatformCertificate": "certificates",
    "PlatformCertificateEntry": "certificates",
    "PlatformCertificates": "certificates",
    "Bill": "shared",
    "SubMerchantBill": "shared",
    "BillPart": "shared",
    "ProfitSharingRemaining": "profit_sharing",
    "ProfitSharingMaxRatio": "profit_sharing",
    "ProfitSharingDetail": "profit_sharing",
    "PartnerProfitSharingDetail": "profit_sharing",
    "ProfitSharingOrder": "profit_sharing",
    "PartnerProfitSharingOrder": "profit_sharing",
    "ProfitSharingBill": "profit_sharing",
    "ProfitSharingReceiverDeleteResponse": "profit_sharing",
    "PartnerProfitSharingReceiverDeleteResponse": "profit_sharing",
    "ProfitSharingReceiverAddResponse": "profit_sharing",
    "PartnerProfitSharingReceiverAddResponse": "profit_sharing",
    "ProfitSharingReturn": "profit_sharing",
    "PartnerProfitSharingReturn": "profit_sharing",
    "ProfitSharingNotificationReceiver": "callback",
    "ProfitSharingNotificationData": "callback",
    "PartnerProfitSharingNotificationData": "callback",
    "Transfer": "fund_app",
    "TransferCreateResponse": "fund_app",
    "TransferCancelResponse": "fund_app",
    "TransferCreateWithAuthorizationResponse": "fund_app",
    "TransferAuthorizationCreateResponse": "fund_app",
    "TransferAuthorizationCloseInfo": "shared",
    "ClosedTransferAuthorization": "fund_app",
    "TransferAuthorization": "fund_app",
    "AuthorizedTransfer": "fund_app",
    "TransferReceiptApplication": "fund_app",
    "TransferReceipt": "fund_app",
    "TransferBatchNotificationData": "callback",
    "TransferNotificationData": "callback",
    "TransferAuthorizationNotificationData": "callback",
    "PartnerMedia": "merchant",
    "InactiveVerificationCreated": "compliance",
    "InactiveVerification": "compliance",
    "BankPageLinks": "capital",
    "BankInfo": "capital",
    "BankBranch": "capital",
    "BankList": "capital",
    "BankBranchList": "capital",
    "SubApplicationCreated": "applyment4sub",
    "SubApplicationAuditDetail": "applyment4sub",
    "SubApplication": "applyment4sub",
    "SubSettlementModifyResponse": "apply4sub",
    "SubSettlement": "apply4sub",
    "SubSettlementApplication": "apply4sub",
    "SubMerchantRecoverySpecification": "mch_operation_manage",
    "SubMerchantLimitations": "mch_operation_manage",
    "MerchantSubscriptionTopic": "callback",
    "MerchantSubscriptionContent": "callback",
    "MerchantSubscriptionData": "callback",
    "ComplaintOrder": "merchant_service",
    "ComplaintEvidence": "merchant_service",
    "ComplaintServiceOrder": "merchant_service",
    "ComplaintReturnAddress": "merchant_service",
    "ComplaintSharePower": "merchant_service",
    "ComplaintAdditionalInfo": "merchant_service",
    "ComplaintSummary": "merchant_service",
    "PartnerComplaintSummary": "merchant_service",
    "Complaint": "merchant_service",
    "PartnerComplaint": "merchant_service",
    "ComplaintList": "merchant_service",
    "PartnerComplaintList": "merchant_service",
    "ComplaintHistoryText": "merchant_service",
    "ComplaintHistoryImage": "merchant_service",
    "ComplaintHistoryMiniProgram": "merchant_service",
    "ComplaintHistoryMessageInfo": "merchant_service",
    "ComplaintHistoryAction": "merchant_service",
    "ComplaintHistoryInvalidInfo": "merchant_service",
    "ComplaintHistoryControl": "merchant_service",
    "ComplaintHistoryFAQ": "merchant_service",
    "ComplaintHistoryFAQList": "merchant_service",
    "ComplaintHistoryButton": "merchant_service",
    "ComplaintHistoryButtonGroup": "merchant_service",
    "ComplaintHistoryBlock": "merchant_service",
    "ComplaintHistoryMessage": "merchant_service",
    "ComplaintHistoryClick": "merchant_service",
    "ComplaintHistoryEntry": "merchant_service",
    "ComplaintHistory": "merchant_service",
    "ComplaintNotificationAddress": "merchant_service",
    "ComplaintNotificationData": "callback",
    "PartnerComplaintNotificationData": "callback",
    "ComplaintImmediateResponse": "merchant_service",
    "ComplaintImageUploaded": "merchant_service",
    "EcommerceApplicationCreated": "ecommerce",
    "EcommerceApplicationRevoked": "ecommerce",
    "EcommerceApplicationValidation": "ecommerce",
    "EcommerceApplicationAudit": "ecommerce",
    "EcommerceApplication": "ecommerce",
    "EcommerceCancellationEligibility": "ecommerce",
    "EcommerceCancellationBalance": "ecommerce",
    "EcommerceCancellationBlockReason": "ecommerce",
    "EcommerceCancellationCreated": "ecommerce",
    "EcommerceCancellation": "ecommerce",
    "EcommerceCancellationWithdrawal": "ecommerce",
    "EcommerceCancellationConfirmation": "ecommerce",
    "EcommerceSubjectList": "ecommerce",
    "EcommerceSubjectListItem": "ecommerce",
    "EcommerceSubjectChangeCreated": "mch_alter_apply",
    "EcommerceSubjectChangeRevoked": "mch_alter_apply",
    "EcommerceSubjectChange": "mch_alter_apply",
    "EcommerceSubjectChangeRejection": "mch_alter_apply",
    "PartnerEcommerceCombineTransactionOrder": "combine_transactions",
    "PartnerEcommerceCombineTransaction": "combine_transactions",
    "EcommerceSharingDetail": "ecommerce",
    "EcommerceSharingCreated": "ecommerce",
    "EcommerceSharingOrder": "ecommerce",
    "EcommerceSharingReturn": "ecommerce",
    "EcommerceSharingUnfrozen": "ecommerce",
    "EcommerceSharingRemaining": "ecommerce",
    "EcommerceSharingReceiver": "ecommerce",
    "EcommerceSubsidyCanceled": "ecommerce",
    "EcommerceSubsidy": "ecommerce",
    "EcommerceSubsidySource": "ecommerce",
    "EcommerceSubsidyReturn": "ecommerce",
    "EcommerceRefundSource": "ecommerce",
    "EcommerceRefundAmount": "ecommerce",
    "EcommerceRefundPromotion": "ecommerce",
    "EcommerceRefundCreated": "ecommerce",
    "EcommerceRefund": "ecommerce",
    "EcommerceRefundAdvanceReturn": "ecommerce",
    "PartnerEcommercePaidTransaction": "callback",
    "PartnerEcommercePaidCombineOrder": "callback",
    "PartnerEcommercePaidCombineTransaction": "callback",
    "PartnerEcommerceProfitSharingNotificationData": "callback",
    "PartnerEcommerceRefundNotificationData": "callback",
    "EcommerceBalance": "merchant",
    "EcommerceSubMerchantBalance": "ecommerce",
    "EcommerceSubMerchantDayEndBalance": "ecommerce",
    "PartnerEcommerceWithdrawalNotificationData": "callback",
    "EcommerceWithdrawalSubMerchantCreated": "ecommerce",
    "EcommerceWithdrawalSubMerchantDetail": "ecommerce",
    "EcommerceWithdrawalCreated": "merchant",
    "EcommerceWithdrawalDetail": "merchant",
    "EcommerceWithdrawalDayEndDetail": "plat_solution",
    "EcommerceOverseasRemaining": "funds_to_oversea",
    "EcommerceOverseasOrder": "funds_to_oversea",
    "FavorStockCreated": "marketing",
    "FavorStockStarted": "marketing",
    "FavorStockPaused": "marketing",
    "FavorStockRestarted": "marketing",
    "FavorNormalCouponInfo": "marketing",
    "FavorDiscountInfo": "marketing",
    "FavorCutToInfo": "marketing",
    "FavorStockRules": "marketing",
    "FavorRegion": "marketing",
    "FavorStock": "marketing",
    "FavorStockPage": "marketing",
    "FavorStockMerchants": "marketing",
    "FavorStockItems": "marketing",
    "FavorCouponSent": "marketing",
    "FavorCoupon": "marketing",
    "FavorCouponPage": "marketing",
    "FavorCallback": "marketing",
    "FavorCallbackUpdated": "marketing",
    "BusinessCircleAuthorization": "business_circle",
    "BusinessCirclePointsStatus": "business_circle",
    "SmartGuidePage": "smart_guide",
    "SmartGuideInfo": "smart_guide",
    "SmartGuideCreated": "smart_guide",
    "MarketingUseSingleItem": "callback",
    "MarketingUseDiscountTo": "callback",
    "MarketingUseNormalCoupon": "callback",
    "MarketingUseGoods": "callback",
    "MarketingUseConsumption": "callback",
    "MarketingFavorUseData": "callback",
    "MarketingCircleAuthorizationData": "callback",
    "MarketingCirclePaymentData": "callback",
    "MarketingCircleRefundData": "callback",
    "PartnerMarketingFavorUseData": "callback",
    "PartnerMarketingCircleAuthorizationData": "callback",
    "PartnerMarketingCirclePaymentData": "callback",
    "PartnerMarketingCircleRefundData": "callback",
    "MarketingImage": "marketing",
    "FavorFlow": "marketing",
    "MarketingPartnerInfo": "marketing",
    "MarketingAuthorizedStock": "marketing",
    "MarketingPartnership": "marketing",
    "MarketingPartnershipEntry": "marketing",
    "MarketingPartnershipPage": "marketing",
    "BusiFavorInfoDayRange": "marketing",
    "BusiFavorInfoWeek": "marketing",
    "BusiFavorInfoDateRange": "marketing",
    "BusiFavorInfoAvailability": "marketing",
    "BusiFavorInfoFixed": "marketing",
    "BusiFavorInfoDiscount": "marketing",
    "BusiFavorInfoExchange": "marketing",
    "BusiFavorInfoUseRule": "marketing",
    "BusiFavorInfoMiniProgram": "marketing",
    "BusiFavorInfoEntrance": "marketing",
    "BusiFavorInfoFinder": "marketing",
    "BusiFavorInfoDisplay": "marketing",
    "BusiFavorStockCreated": "marketing",
    "BusiFavorCoupon": "marketing",
    "BusiFavorCouponPage": "marketing",
    "BrandApplicationReceipt": "brand",
    "BrandApplication": "brand",
    "BrandCardPreview": "brand",
    "BrandCardPublication": "brand",
    "BrandCardCancellation": "brand",
    "BrandCardConfiguration": "brand",
    "BrandCardLinkCreated": "brand",
    "BrandCardLinkUnbound": "brand",
    "BrandCardLinkCanceled": "brand",
    "BrandCardLink": "brand",
    "BrandCardActiveLink": "brand",
    "BrandCardLinkPage": "brand",
    "BrandStoreBasicsInfo": "brand",
    "BrandStoreAddressInfo": "brand",
    "BrandStoreBusinessInfo": "brand",
    "BrandStoreRecipient": "brand",
    "BrandStore": "brand",
    "BrandStorePage": "brand",
    "BrandStoreState": "brand",
    "BrandAuthority": "brand_basic",
    "BrandSharingDetail": "brand",
    "BrandSharingCreated": "brand",
    "BrandSharingOrder": "brand",
    "BrandSharingReturn": "brand",
    "BrandSharingUnfrozen": "brand",
    "BrandSharingRemaining": "brand",
    "BrandSharingRatio": "brand",
    "BrandSharingReceiver": "brand",
    "BrandMemberValidityInfo": "brand",
    "BrandMemberCenterInfo": "brand",
    "BrandMemberJumpInfo": "brand",
    "BrandMemberPurchaseInfo": "brand",
    "BrandMemberCustomFieldInfo": "brand",
    "BrandMemberFormInfo": "brand",
    "BrandMemberCard": "brand",
    "BrandMemberCardPage": "brand",
    "BrandMemberPersonalFieldInfo": "brand",
    "BrandMemberChoiceInfo": "brand",
    "BrandMemberPersonalDetails": "brand",
    "BrandMemberUserCard": "brand",
    "BrandMemberUserCardPage": "brand",
    "BrandMemberPreAuthToken": "brand",
    "BrandMemberFeed": "brand",
    "BrandMemberExchange": "brand",
    "BrandMemberPoints": "brand",
    "BrandMemberSingleCouponRuleInfo": "brand",
    "BrandMemberMultiCouponRuleInfo": "brand",
    "BrandMemberGiftStockInfo": "brand",
    "BrandMemberGiftRuleInfo": "brand",
    "BrandMemberDiscountActivity": "brand",
    "BrandMemberNoticeValidity": "callback",
    "BrandMemberNoticeCommonField": "callback",
    "BrandMemberNoticeCustomField": "callback",
    "BrandMemberNoticeUserInformation": "callback",
    "PartnerBrandMemberCardNotificationData": "callback",
    "PartnerBrandMemberExchangeNotificationData": "callback",
    "PartnerBrandMemberPointsNotificationData": "callback",
    "PartnerBrandProfitSharingNotificationData": "callback",
    "GoldPlanMerchant": "gold_plan",
    "DeliveryPlan": "marketing",
    "DeliveryPlanResult": "marketing",
    "DeliveryPlanPage": "marketing",
    "DeliveryPlanCallback": "marketing",
    "ProductCouponImage": "marketing",
    "ProductCouponChoiceInfo": "marketing",
    "ProductCouponPackageInfo": "marketing",
    "ProductCouponDisplayInfo": "marketing",
    "ProductCouponSingleInfo": "marketing",
    "ProductCouponProgressiveInfo": "marketing",
    "ProductCoupon": "marketing",
    "ProductCouponCreated": "marketing",
    "ProductCouponCallback": "marketing",
    "ProductCouponImageReceipt": "marketing",
    "ProductCouponImageResult": "marketing",
    "ProductCouponImageTask": "marketing",
    "ProductStockDayPeriodInfo": "marketing",
    "ProductStockWeeklyInfo": "marketing",
    "ProductStockIntervalInfo": "marketing",
    "ProductStockPeriodInfo": "marketing",
    "ProductStockNormalInfo": "marketing",
    "ProductStockDiscountInfo": "marketing",
    "ProductStockExchangeInfo": "marketing",
    "ProductStockSingleRuleInfo": "marketing",
    "ProductStockSendRuleInfo": "marketing",
    "ProductStockStoreDisplayInfo": "marketing",
    "ProductStockUsageInfo": "marketing",
    "ProductStockMiniProgramInfo": "marketing",
    "ProductStockOfficialAccountInfo": "marketing",
    "ProductStockDisplayInfo": "marketing",
    "ProductStockNotifyInfo": "marketing",
    "ProductStockStoreInfo": "marketing",
    "ProductStockSent": "marketing",
    "ProductStockCodeCount": "marketing",
    "ProductStockBundleInfo": "marketing",
    "ProductStock": "marketing",
    "ProductStockDetail": "marketing",
    "ProductStockBundleItem": "marketing",
    "ProductStockBundle": "marketing",
    "ProductStockPage": "marketing",
    "ProductStockStoreFailure": "marketing",
    "ProductStockStoreResult": "marketing",
    "ProductStockStorePage": "marketing",
    "ProductStockCodeFailure": "marketing",
    "ProductStockCodeResult": "marketing",
    "ProductUserTagInfo": "marketing",
    "ProductUserPaymentInfo": "marketing",
    "ProductUserScorePaymentInfo": "marketing",
    "ProductUserUsage": "marketing",
    "ProductUserBundleInfo": "marketing",
    "ProductUserCoupon": "marketing",
    "ProductUserConfirmed": "marketing",
    "ProductUserReturned": "marketing",
    "ProductUserBundleItem": "marketing",
    "ProductUserBundle": "marketing",
    "ProductUserPreSendToken": "marketing",
    "ProductUserPage": "marketing",
    "PartnerDeliveryPlanNotificationData": "callback",
    "PartnerProductCouponNotificationData": "callback",
    "ProductImageNoticeResult": "callback",
    "PartnerProductImageNotificationData": "callback",
    "PayScoreOrderPaymentInfo": "pay_score",
    "PayScoreOrderDiscountInfo": "pay_score",
    "PayScoreOrderRiskInfo": "pay_score",
    "PayScoreOrderTimeRangeInfo": "pay_score",
    "PayScoreOrderLocationInfo": "pay_score",
    "PayScoreOrderCreated": "pay_score",
    "PayScoreOrderGoodsInfo": "pay_score",
    "PayScoreOrderPromotionInfo": "pay_score",
    "PayScoreOrderPaymentDetailInfo": "pay_score",
    "PayScoreOrderCollectionInfo": "pay_score",
    "PayScoreOrderDetail": "pay_score",
    "PayScoreOrderCanceled": "pay_score",
    "PayScoreOrderEndLocationInfo": "pay_score",
    "PayScoreOrderCompleted": "pay_score",
    "PayScoreOrderModifiedPaymentInfo": "pay_score",
    "PayScoreOrderModified": "pay_score",
    "PayScoreOrderSyncedDiscountInfo": "pay_score",
    "PayScoreOrderSyncedPaymentDetailInfo": "pay_score",
    "PayScoreOrderSyncedCollectionInfo": "pay_score",
    "PayScoreOrderSynced": "pay_score",
    "PartnerPayScoreOrderCreated": "pay_score",
    "PartnerPayScoreOrderDetail": "pay_score",
    "MobilePlusPresignToken": "mobile_plus",
    "MobilePlusPlateDetail": "mobile_plus",
    "MobilePlusContract": "mobile_plus",
    "PartnerMobilePlusContract": "mobile_plus",
    "MobilePlusTermination": "mobile_plus",
    "MobilePlusOrderAcceptance": "mobile_plus",
    "PartnerMobilePlusOrderAcceptance": "mobile_plus",
    "MobilePlusTripDetail": "mobile_plus",
    "MobilePlusSceneDetail": "mobile_plus",
    "MobilePlusPayer": "mobile_plus",
    "MobilePlusAmount": "mobile_plus",
    "MobilePlusOrder": "mobile_plus",
    "PartnerMobilePlusOrder": "mobile_plus",
    "ParkingEntry": "vehicle",
    "ParkingService": "vehicle",
    "ParkingInfo": "vehicle",
    "ParkingPayer": "vehicle",
    "PartnerParkingPayer": "vehicle",
    "ParkingAmount": "vehicle",
    "ParkingAcceptanceAmount": "vehicle",
    "ParkingPromotion": "vehicle",
    "ParkingOrder": "vehicle",
    "PartnerParkingOrder": "vehicle",
    "ParkingOrderAcceptance": "vehicle",
    "PartnerParkingOrderAcceptance": "vehicle",
    "ParkingReminderInfoInterval": "parking",
    "ParkingReminderInfoSegment": "parking",
    "ParkingReminderInfoPerEntry": "parking",
    "ParkingReminderInfoChargingRule": "parking",
    "ParkingReminderInfoLot": "parking",
    "ParkingReminderReviewField": "parking",
    "ParkingReminderReview": "parking",
    "ParkingReminderApplication": "parking",
    "ParkingReminderCreated": "parking",
    "ParkingReminderDetail": "parking",
    "ParkingReminderPage": "parking",
    "ParkingReminderAccepted": "parking",
    "ParkingReminderEntered": "parking",
    "ParkingReminderLotDetail": "parking",
    "ParkingReminderFee": "parking",
    "PartnerParkingFeeQueryData": "callback",
    "TrafficRefund": "refund",
    "PayScoreRefund": "refund",
    "PartnerPayScoreRefund": "refund",
    "TrafficNoticeAmount": "callback",
    "TrafficNoticeParkingAmount": "callback",
    "TrafficNoticeDevice": "callback",
    "TrafficNoticeMobilePromotion": "callback",
    "TrafficNoticeScoreGoods": "callback",
    "TrafficNoticeScorePromotion": "callback",
    "TrafficNoticeParkingPromotion": "callback",
    "TrafficNoticeScorePayment": "callback",
    "TrafficNoticeScoreDiscount": "callback",
    "TrafficNoticeScoreRisk": "callback",
    "TrafficNoticeScoreRange": "callback",
    "TrafficNoticeScoreLocation": "callback",
    "TrafficNoticeScoreCollectionDetail": "callback",
    "TrafficNoticeScoreCollection": "callback",
    "TrafficNoticeParkingInfo": "callback",
    "TrafficNoticePayer": "callback",
    "TrafficMobileContractNotificationData": "callback",
    "TrafficMobilePaymentNotificationData": "callback",
    "TrafficPayScoreNotificationData": "callback",
    "TrafficParkingEntryNotificationData": "callback",
    "TrafficParkingPaymentNotificationData": "callback",
    "TrafficRefundNotificationData": "callback",
    "PartnerTrafficNoticePayer": "callback",
    "PartnerTrafficMobileContractNotificationData": "callback",
    "PartnerTrafficMobilePaymentNotificationData": "callback",
    "PartnerTrafficPayScoreNotificationData": "callback",
    "PartnerTrafficParkingEntryNotificationData": "callback",
    "PartnerTrafficParkingPaymentNotificationData": "callback",
    "PartnerTrafficRefundNotificationData": "callback",
    "MedicalCashAddInfo": "med_ins",
    "MedicalCashReduceInfo": "med_ins",
    "MedicalOrder": "med_ins",
    "PartnerMedicalOrder": "med_ins",
    "MedicalNoticeCashAdd": "callback",
    "MedicalNoticeCashReduce": "callback",
    "MedicalPaymentNotificationData": "callback",
    "PartnerMedicalPaymentNotificationData": "callback",
    "InvoiceNoticeItem": "callback",
    "InvoiceCardNoticeItem": "callback",
    "InvoiceTitleNotificationData": "callback",
    "InvoiceIssueNotificationData": "callback",
    "InvoiceReverseNotificationData": "callback",
    "InvoiceInsertNotificationData": "callback",
    "InvoiceDiscardNotificationData": "callback",
    "InvoiceInviteUrl": "new_tax_control_fapiao",
    "InvoiceInviteLinks": "new_tax_control_fapiao",
    "InvoiceInvitedMerchant": "new_tax_control_fapiao",
    "InvoiceInvitedPage": "new_tax_control_fapiao",
    "InvoiceThirdMode": "new_tax_control_fapiao",
    "InvoiceBillingPerson": "new_tax_control_fapiao",
    "InvoiceAbility": "new_tax_control_fapiao",
    "InvoiceDigitalTaxMode": "new_tax_control_fapiao",
    "InvoiceMerchantStatus": "new_tax_control_fapiao",
    "InvoiceTemplate": "new_tax_control_fapiao",
    "InvoiceConfiguration": "new_tax_control_fapiao",
    "InvoiceTitleUrl": "new_tax_control_fapiao",
    "InvoiceBuyer": "new_tax_control_fapiao",
    "InvoiceTitle": "new_tax_control_fapiao",
    "InvoiceDocument": "new_tax_control_fapiao",
    "InvoiceCard": "new_tax_control_fapiao",
    "InvoiceSeller": "new_tax_control_fapiao",
    "InvoiceExtra": "new_tax_control_fapiao",
    "InvoiceItem": "new_tax_control_fapiao",
    "InvoiceInformation": "new_tax_control_fapiao",
    "InvoiceApplication": "new_tax_control_fapiao",
    "InvoiceFileInfo": "new_tax_control_fapiao",
    "InvoiceFiles": "new_tax_control_fapiao",
    "InvoiceFileUpload": "new_tax_control_fapiao",
    "PayGiftTimeInfo": "marketing",
    "PayGiftDayTimeInfo": "marketing",
    "PayGiftPeriodsInfo": "marketing",
    "PayGiftBaseInfo": "marketing",
    "PayGiftAwardInfo": "marketing",
    "PayGiftRuleInfo": "marketing",
    "PayGiftAdvancedInfo": "marketing",
    "PayGiftPaymentMode": "marketing",
    "PayGiftPaymentMethod": "marketing",
    "PayGiftAwardInfoSet": "marketing",
    "PayGiftCreated": "marketing",
    "PayGiftActivity": "marketing",
    "PayGiftSummary": "marketing",
    "PayGiftPage": "marketing",
    "PayGiftTerminated": "marketing",
    "PayGiftMerchant": "marketing",
    "PayGiftMerchantPage": "marketing",
    "PayGiftInvalidMerchant": "marketing",
    "PayGiftMerchantsAdded": "marketing",
    "PayGiftMerchantsRemoved": "marketing",
    "PayGiftGoods": "marketing",
    "PayGiftGoodsPage": "marketing",
    "LegacyViolationAddress": "merchant_risk_manage",
    "LegacyCancellationApplication": "ecommerce",
    "LegacyCancellationImage": "ecommerce",
    "LegacyCancellationWithdrawalCreated": "mch_operate",
    "LegacyCancellationWithdrawal": "mch_operate",
    "LegacyCancellationWithdrawalOrder": "mch_operate",
    "LegacyViolationData": "callback",
    "OpeningApplicationCreated": "apply4subject",
    "OpeningApplication": "apply4subject",
    "OpeningConfirmationState": "apply4subject",
}
if not TYPE_CHECKING:
    __all__ = list(_GROUPS)


def __dir__() -> list[str]:
    """List public models without importing any product."""
    return sorted(set(globals()).union(_GROUPS))


if TYPE_CHECKING:
    from ._responses_apply4sub import SubSettlement as SubSettlement
    from ._responses_apply4sub import (
        SubSettlementApplication as SubSettlementApplication,
    )
    from ._responses_apply4sub import (
        SubSettlementModifyResponse as SubSettlementModifyResponse,
    )
    from ._responses_apply4subject import OpeningApplication as OpeningApplication
    from ._responses_apply4subject import (
        OpeningApplicationCreated as OpeningApplicationCreated,
    )
    from ._responses_apply4subject import (
        OpeningConfirmationState as OpeningConfirmationState,
    )
    from ._responses_applyment4sub import SubApplication as SubApplication
    from ._responses_applyment4sub import (
        SubApplicationAuditDetail as SubApplicationAuditDetail,
    )
    from ._responses_applyment4sub import SubApplicationCreated as SubApplicationCreated
    from ._responses_brand import BrandApplication as BrandApplication
    from ._responses_brand import BrandApplicationReceipt as BrandApplicationReceipt
    from ._responses_brand import BrandCardActiveLink as BrandCardActiveLink
    from ._responses_brand import BrandCardCancellation as BrandCardCancellation
    from ._responses_brand import BrandCardConfiguration as BrandCardConfiguration
    from ._responses_brand import BrandCardLink as BrandCardLink
    from ._responses_brand import BrandCardLinkCanceled as BrandCardLinkCanceled
    from ._responses_brand import BrandCardLinkCreated as BrandCardLinkCreated
    from ._responses_brand import BrandCardLinkPage as BrandCardLinkPage
    from ._responses_brand import BrandCardLinkUnbound as BrandCardLinkUnbound
    from ._responses_brand import BrandCardPreview as BrandCardPreview
    from ._responses_brand import BrandCardPublication as BrandCardPublication
    from ._responses_brand import BrandMemberCard as BrandMemberCard
    from ._responses_brand import BrandMemberCardPage as BrandMemberCardPage
    from ._responses_brand import BrandMemberCenterInfo as BrandMemberCenterInfo
    from ._responses_brand import BrandMemberChoiceInfo as BrandMemberChoiceInfo
    from ._responses_brand import (
        BrandMemberCustomFieldInfo as BrandMemberCustomFieldInfo,
    )
    from ._responses_brand import (
        BrandMemberDiscountActivity as BrandMemberDiscountActivity,
    )
    from ._responses_brand import BrandMemberExchange as BrandMemberExchange
    from ._responses_brand import BrandMemberFeed as BrandMemberFeed
    from ._responses_brand import BrandMemberFormInfo as BrandMemberFormInfo
    from ._responses_brand import BrandMemberGiftRuleInfo as BrandMemberGiftRuleInfo
    from ._responses_brand import BrandMemberGiftStockInfo as BrandMemberGiftStockInfo
    from ._responses_brand import BrandMemberJumpInfo as BrandMemberJumpInfo
    from ._responses_brand import (
        BrandMemberMultiCouponRuleInfo as BrandMemberMultiCouponRuleInfo,
    )
    from ._responses_brand import (
        BrandMemberPersonalDetails as BrandMemberPersonalDetails,
    )
    from ._responses_brand import (
        BrandMemberPersonalFieldInfo as BrandMemberPersonalFieldInfo,
    )
    from ._responses_brand import BrandMemberPoints as BrandMemberPoints
    from ._responses_brand import BrandMemberPreAuthToken as BrandMemberPreAuthToken
    from ._responses_brand import BrandMemberPurchaseInfo as BrandMemberPurchaseInfo
    from ._responses_brand import (
        BrandMemberSingleCouponRuleInfo as BrandMemberSingleCouponRuleInfo,
    )
    from ._responses_brand import BrandMemberUserCard as BrandMemberUserCard
    from ._responses_brand import BrandMemberUserCardPage as BrandMemberUserCardPage
    from ._responses_brand import BrandMemberValidityInfo as BrandMemberValidityInfo
    from ._responses_brand import BrandSharingCreated as BrandSharingCreated
    from ._responses_brand import BrandSharingDetail as BrandSharingDetail
    from ._responses_brand import BrandSharingOrder as BrandSharingOrder
    from ._responses_brand import BrandSharingRatio as BrandSharingRatio
    from ._responses_brand import BrandSharingReceiver as BrandSharingReceiver
    from ._responses_brand import BrandSharingRemaining as BrandSharingRemaining
    from ._responses_brand import BrandSharingReturn as BrandSharingReturn
    from ._responses_brand import BrandSharingUnfrozen as BrandSharingUnfrozen
    from ._responses_brand import BrandStore as BrandStore
    from ._responses_brand import BrandStoreAddressInfo as BrandStoreAddressInfo
    from ._responses_brand import BrandStoreBasicsInfo as BrandStoreBasicsInfo
    from ._responses_brand import BrandStoreBusinessInfo as BrandStoreBusinessInfo
    from ._responses_brand import BrandStorePage as BrandStorePage
    from ._responses_brand import BrandStoreRecipient as BrandStoreRecipient
    from ._responses_brand import BrandStoreState as BrandStoreState
    from ._responses_brand_basic import BrandAuthority as BrandAuthority
    from ._responses_business_circle import (
        BusinessCircleAuthorization as BusinessCircleAuthorization,
    )
    from ._responses_business_circle import (
        BusinessCirclePointsStatus as BusinessCirclePointsStatus,
    )
    from ._responses_callback import (
        BrandMemberNoticeCommonField as BrandMemberNoticeCommonField,
    )
    from ._responses_callback import (
        BrandMemberNoticeCustomField as BrandMemberNoticeCustomField,
    )
    from ._responses_callback import (
        BrandMemberNoticeUserInformation as BrandMemberNoticeUserInformation,
    )
    from ._responses_callback import (
        BrandMemberNoticeValidity as BrandMemberNoticeValidity,
    )
    from ._responses_callback import (
        ComplaintNotificationData as ComplaintNotificationData,
    )
    from ._responses_callback import InvoiceCardNoticeItem as InvoiceCardNoticeItem
    from ._responses_callback import (
        InvoiceDiscardNotificationData as InvoiceDiscardNotificationData,
    )
    from ._responses_callback import (
        InvoiceInsertNotificationData as InvoiceInsertNotificationData,
    )
    from ._responses_callback import (
        InvoiceIssueNotificationData as InvoiceIssueNotificationData,
    )
    from ._responses_callback import InvoiceNoticeItem as InvoiceNoticeItem
    from ._responses_callback import (
        InvoiceReverseNotificationData as InvoiceReverseNotificationData,
    )
    from ._responses_callback import (
        InvoiceTitleNotificationData as InvoiceTitleNotificationData,
    )
    from ._responses_callback import LegacyViolationData as LegacyViolationData
    from ._responses_callback import (
        MarketingCircleAuthorizationData as MarketingCircleAuthorizationData,
    )
    from ._responses_callback import (
        MarketingCirclePaymentData as MarketingCirclePaymentData,
    )
    from ._responses_callback import (
        MarketingCircleRefundData as MarketingCircleRefundData,
    )
    from ._responses_callback import MarketingFavorUseData as MarketingFavorUseData
    from ._responses_callback import MarketingUseConsumption as MarketingUseConsumption
    from ._responses_callback import MarketingUseDiscountTo as MarketingUseDiscountTo
    from ._responses_callback import MarketingUseGoods as MarketingUseGoods
    from ._responses_callback import (
        MarketingUseNormalCoupon as MarketingUseNormalCoupon,
    )
    from ._responses_callback import MarketingUseSingleItem as MarketingUseSingleItem
    from ._responses_callback import MedicalNoticeCashAdd as MedicalNoticeCashAdd
    from ._responses_callback import MedicalNoticeCashReduce as MedicalNoticeCashReduce
    from ._responses_callback import (
        MedicalPaymentNotificationData as MedicalPaymentNotificationData,
    )
    from ._responses_callback import (
        MerchantSubscriptionContent as MerchantSubscriptionContent,
    )
    from ._responses_callback import (
        MerchantSubscriptionData as MerchantSubscriptionData,
    )
    from ._responses_callback import (
        MerchantSubscriptionTopic as MerchantSubscriptionTopic,
    )
    from ._responses_callback import PaidAmount as PaidAmount
    from ._responses_callback import PaidCombineOrder as PaidCombineOrder
    from ._responses_callback import PaidCombineTransaction as PaidCombineTransaction
    from ._responses_callback import PaidPayer as PaidPayer
    from ._responses_callback import PaidTransaction as PaidTransaction
    from ._responses_callback import (
        PartnerBrandMemberCardNotificationData as PartnerBrandMemberCardNotificationData,
    )
    from ._responses_callback import (
        PartnerBrandMemberExchangeNotificationData as PartnerBrandMemberExchangeNotificationData,
    )
    from ._responses_callback import (
        PartnerBrandMemberPointsNotificationData as PartnerBrandMemberPointsNotificationData,
    )
    from ._responses_callback import (
        PartnerBrandProfitSharingNotificationData as PartnerBrandProfitSharingNotificationData,
    )
    from ._responses_callback import (
        PartnerComplaintNotificationData as PartnerComplaintNotificationData,
    )
    from ._responses_callback import (
        PartnerDeliveryPlanNotificationData as PartnerDeliveryPlanNotificationData,
    )
    from ._responses_callback import (
        PartnerEcommercePaidCombineOrder as PartnerEcommercePaidCombineOrder,
    )
    from ._responses_callback import (
        PartnerEcommercePaidCombineTransaction as PartnerEcommercePaidCombineTransaction,
    )
    from ._responses_callback import (
        PartnerEcommercePaidTransaction as PartnerEcommercePaidTransaction,
    )
    from ._responses_callback import (
        PartnerEcommerceProfitSharingNotificationData as PartnerEcommerceProfitSharingNotificationData,
    )
    from ._responses_callback import (
        PartnerEcommerceRefundNotificationData as PartnerEcommerceRefundNotificationData,
    )
    from ._responses_callback import (
        PartnerEcommerceWithdrawalNotificationData as PartnerEcommerceWithdrawalNotificationData,
    )
    from ._responses_callback import (
        PartnerMarketingCircleAuthorizationData as PartnerMarketingCircleAuthorizationData,
    )
    from ._responses_callback import (
        PartnerMarketingCirclePaymentData as PartnerMarketingCirclePaymentData,
    )
    from ._responses_callback import (
        PartnerMarketingCircleRefundData as PartnerMarketingCircleRefundData,
    )
    from ._responses_callback import (
        PartnerMarketingFavorUseData as PartnerMarketingFavorUseData,
    )
    from ._responses_callback import (
        PartnerMedicalPaymentNotificationData as PartnerMedicalPaymentNotificationData,
    )
    from ._responses_callback import PartnerPaidCombineOrder as PartnerPaidCombineOrder
    from ._responses_callback import (
        PartnerPaidCombineTransaction as PartnerPaidCombineTransaction,
    )
    from ._responses_callback import PartnerPaidPayer as PartnerPaidPayer
    from ._responses_callback import PartnerPaidTransaction as PartnerPaidTransaction
    from ._responses_callback import (
        PartnerParkingFeeQueryData as PartnerParkingFeeQueryData,
    )
    from ._responses_callback import (
        PartnerProductCouponNotificationData as PartnerProductCouponNotificationData,
    )
    from ._responses_callback import (
        PartnerProductImageNotificationData as PartnerProductImageNotificationData,
    )
    from ._responses_callback import (
        PartnerProfitSharingNotificationData as PartnerProfitSharingNotificationData,
    )
    from ._responses_callback import (
        PartnerRefundNotificationData as PartnerRefundNotificationData,
    )
    from ._responses_callback import (
        PartnerSecurityNotificationData as PartnerSecurityNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficMobileContractNotificationData as PartnerTrafficMobileContractNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficMobilePaymentNotificationData as PartnerTrafficMobilePaymentNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficNoticePayer as PartnerTrafficNoticePayer,
    )
    from ._responses_callback import (
        PartnerTrafficParkingEntryNotificationData as PartnerTrafficParkingEntryNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficParkingPaymentNotificationData as PartnerTrafficParkingPaymentNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficPayScoreNotificationData as PartnerTrafficPayScoreNotificationData,
    )
    from ._responses_callback import (
        PartnerTrafficRefundNotificationData as PartnerTrafficRefundNotificationData,
    )
    from ._responses_callback import (
        ProductImageNoticeResult as ProductImageNoticeResult,
    )
    from ._responses_callback import (
        ProfitSharingNotificationData as ProfitSharingNotificationData,
    )
    from ._responses_callback import (
        ProfitSharingNotificationReceiver as ProfitSharingNotificationReceiver,
    )
    from ._responses_callback import (
        RefundNotificationAmount as RefundNotificationAmount,
    )
    from ._responses_callback import RefundNotificationData as RefundNotificationData
    from ._responses_callback import (
        SecurityNotificationData as SecurityNotificationData,
    )
    from ._responses_callback import (
        TrafficMobileContractNotificationData as TrafficMobileContractNotificationData,
    )
    from ._responses_callback import (
        TrafficMobilePaymentNotificationData as TrafficMobilePaymentNotificationData,
    )
    from ._responses_callback import TrafficNoticeAmount as TrafficNoticeAmount
    from ._responses_callback import TrafficNoticeDevice as TrafficNoticeDevice
    from ._responses_callback import (
        TrafficNoticeMobilePromotion as TrafficNoticeMobilePromotion,
    )
    from ._responses_callback import (
        TrafficNoticeParkingAmount as TrafficNoticeParkingAmount,
    )
    from ._responses_callback import (
        TrafficNoticeParkingInfo as TrafficNoticeParkingInfo,
    )
    from ._responses_callback import (
        TrafficNoticeParkingPromotion as TrafficNoticeParkingPromotion,
    )
    from ._responses_callback import TrafficNoticePayer as TrafficNoticePayer
    from ._responses_callback import (
        TrafficNoticeScoreCollection as TrafficNoticeScoreCollection,
    )
    from ._responses_callback import (
        TrafficNoticeScoreCollectionDetail as TrafficNoticeScoreCollectionDetail,
    )
    from ._responses_callback import (
        TrafficNoticeScoreDiscount as TrafficNoticeScoreDiscount,
    )
    from ._responses_callback import TrafficNoticeScoreGoods as TrafficNoticeScoreGoods
    from ._responses_callback import (
        TrafficNoticeScoreLocation as TrafficNoticeScoreLocation,
    )
    from ._responses_callback import (
        TrafficNoticeScorePayment as TrafficNoticeScorePayment,
    )
    from ._responses_callback import (
        TrafficNoticeScorePromotion as TrafficNoticeScorePromotion,
    )
    from ._responses_callback import TrafficNoticeScoreRange as TrafficNoticeScoreRange
    from ._responses_callback import TrafficNoticeScoreRisk as TrafficNoticeScoreRisk
    from ._responses_callback import (
        TrafficParkingEntryNotificationData as TrafficParkingEntryNotificationData,
    )
    from ._responses_callback import (
        TrafficParkingPaymentNotificationData as TrafficParkingPaymentNotificationData,
    )
    from ._responses_callback import (
        TrafficPayScoreNotificationData as TrafficPayScoreNotificationData,
    )
    from ._responses_callback import (
        TrafficRefundNotificationData as TrafficRefundNotificationData,
    )
    from ._responses_callback import (
        TransferAuthorizationNotificationData as TransferAuthorizationNotificationData,
    )
    from ._responses_callback import (
        TransferBatchNotificationData as TransferBatchNotificationData,
    )
    from ._responses_callback import (
        TransferNotificationData as TransferNotificationData,
    )
    from ._responses_capital import BankBranch as BankBranch
    from ._responses_capital import BankBranchList as BankBranchList
    from ._responses_capital import BankInfo as BankInfo
    from ._responses_capital import BankList as BankList
    from ._responses_capital import BankPageLinks as BankPageLinks
    from ._responses_certificates import (
        EncryptedPlatformCertificate as EncryptedPlatformCertificate,
    )
    from ._responses_certificates import (
        PlatformCertificateEntry as PlatformCertificateEntry,
    )
    from ._responses_certificates import PlatformCertificates as PlatformCertificates
    from ._responses_combine_transactions import (
        CombineTransaction as CombineTransaction,
    )
    from ._responses_combine_transactions import (
        CombineTransactionAmount as CombineTransactionAmount,
    )
    from ._responses_combine_transactions import (
        CombineTransactionOrder as CombineTransactionOrder,
    )
    from ._responses_combine_transactions import (
        PartnerCombineTransaction as PartnerCombineTransaction,
    )
    from ._responses_combine_transactions import (
        PartnerCombineTransactionOrder as PartnerCombineTransactionOrder,
    )
    from ._responses_combine_transactions import (
        PartnerEcommerceCombineTransaction as PartnerEcommerceCombineTransaction,
    )
    from ._responses_combine_transactions import (
        PartnerEcommerceCombineTransactionOrder as PartnerEcommerceCombineTransactionOrder,
    )
    from ._responses_compliance import InactiveVerification as InactiveVerification
    from ._responses_compliance import (
        InactiveVerificationCreated as InactiveVerificationCreated,
    )
    from ._responses_ecommerce import EcommerceApplication as EcommerceApplication
    from ._responses_ecommerce import (
        EcommerceApplicationAudit as EcommerceApplicationAudit,
    )
    from ._responses_ecommerce import (
        EcommerceApplicationCreated as EcommerceApplicationCreated,
    )
    from ._responses_ecommerce import (
        EcommerceApplicationRevoked as EcommerceApplicationRevoked,
    )
    from ._responses_ecommerce import (
        EcommerceApplicationValidation as EcommerceApplicationValidation,
    )
    from ._responses_ecommerce import EcommerceCancellation as EcommerceCancellation
    from ._responses_ecommerce import (
        EcommerceCancellationBalance as EcommerceCancellationBalance,
    )
    from ._responses_ecommerce import (
        EcommerceCancellationBlockReason as EcommerceCancellationBlockReason,
    )
    from ._responses_ecommerce import (
        EcommerceCancellationConfirmation as EcommerceCancellationConfirmation,
    )
    from ._responses_ecommerce import (
        EcommerceCancellationCreated as EcommerceCancellationCreated,
    )
    from ._responses_ecommerce import (
        EcommerceCancellationEligibility as EcommerceCancellationEligibility,
    )
    from ._responses_ecommerce import (
        EcommerceCancellationWithdrawal as EcommerceCancellationWithdrawal,
    )
    from ._responses_ecommerce import EcommerceRefund as EcommerceRefund
    from ._responses_ecommerce import (
        EcommerceRefundAdvanceReturn as EcommerceRefundAdvanceReturn,
    )
    from ._responses_ecommerce import EcommerceRefundAmount as EcommerceRefundAmount
    from ._responses_ecommerce import EcommerceRefundCreated as EcommerceRefundCreated
    from ._responses_ecommerce import (
        EcommerceRefundPromotion as EcommerceRefundPromotion,
    )
    from ._responses_ecommerce import EcommerceRefundSource as EcommerceRefundSource
    from ._responses_ecommerce import EcommerceSharingCreated as EcommerceSharingCreated
    from ._responses_ecommerce import EcommerceSharingDetail as EcommerceSharingDetail
    from ._responses_ecommerce import EcommerceSharingOrder as EcommerceSharingOrder
    from ._responses_ecommerce import (
        EcommerceSharingReceiver as EcommerceSharingReceiver,
    )
    from ._responses_ecommerce import (
        EcommerceSharingRemaining as EcommerceSharingRemaining,
    )
    from ._responses_ecommerce import EcommerceSharingReturn as EcommerceSharingReturn
    from ._responses_ecommerce import (
        EcommerceSharingUnfrozen as EcommerceSharingUnfrozen,
    )
    from ._responses_ecommerce import EcommerceSubjectList as EcommerceSubjectList
    from ._responses_ecommerce import (
        EcommerceSubjectListItem as EcommerceSubjectListItem,
    )
    from ._responses_ecommerce import (
        EcommerceSubMerchantBalance as EcommerceSubMerchantBalance,
    )
    from ._responses_ecommerce import (
        EcommerceSubMerchantDayEndBalance as EcommerceSubMerchantDayEndBalance,
    )
    from ._responses_ecommerce import EcommerceSubsidy as EcommerceSubsidy
    from ._responses_ecommerce import (
        EcommerceSubsidyCanceled as EcommerceSubsidyCanceled,
    )
    from ._responses_ecommerce import EcommerceSubsidyReturn as EcommerceSubsidyReturn
    from ._responses_ecommerce import EcommerceSubsidySource as EcommerceSubsidySource
    from ._responses_ecommerce import (
        EcommerceWithdrawalSubMerchantCreated as EcommerceWithdrawalSubMerchantCreated,
    )
    from ._responses_ecommerce import (
        EcommerceWithdrawalSubMerchantDetail as EcommerceWithdrawalSubMerchantDetail,
    )
    from ._responses_ecommerce import (
        LegacyCancellationApplication as LegacyCancellationApplication,
    )
    from ._responses_ecommerce import LegacyCancellationImage as LegacyCancellationImage
    from ._responses_fund_app import AuthorizedTransfer as AuthorizedTransfer
    from ._responses_fund_app import (
        ClosedTransferAuthorization as ClosedTransferAuthorization,
    )
    from ._responses_fund_app import Transfer as Transfer
    from ._responses_fund_app import TransferAuthorization as TransferAuthorization
    from ._responses_fund_app import (
        TransferAuthorizationCreateResponse as TransferAuthorizationCreateResponse,
    )
    from ._responses_fund_app import TransferCancelResponse as TransferCancelResponse
    from ._responses_fund_app import TransferCreateResponse as TransferCreateResponse
    from ._responses_fund_app import (
        TransferCreateWithAuthorizationResponse as TransferCreateWithAuthorizationResponse,
    )
    from ._responses_fund_app import TransferReceipt as TransferReceipt
    from ._responses_fund_app import (
        TransferReceiptApplication as TransferReceiptApplication,
    )
    from ._responses_funds_to_oversea import (
        EcommerceOverseasOrder as EcommerceOverseasOrder,
    )
    from ._responses_funds_to_oversea import (
        EcommerceOverseasRemaining as EcommerceOverseasRemaining,
    )
    from ._responses_gold_plan import GoldPlanMerchant as GoldPlanMerchant
    from ._responses_marketing import BusiFavorCoupon as BusiFavorCoupon
    from ._responses_marketing import BusiFavorCouponPage as BusiFavorCouponPage
    from ._responses_marketing import (
        BusiFavorInfoAvailability as BusiFavorInfoAvailability,
    )
    from ._responses_marketing import BusiFavorInfoDateRange as BusiFavorInfoDateRange
    from ._responses_marketing import BusiFavorInfoDayRange as BusiFavorInfoDayRange
    from ._responses_marketing import BusiFavorInfoDiscount as BusiFavorInfoDiscount
    from ._responses_marketing import BusiFavorInfoDisplay as BusiFavorInfoDisplay
    from ._responses_marketing import BusiFavorInfoEntrance as BusiFavorInfoEntrance
    from ._responses_marketing import BusiFavorInfoExchange as BusiFavorInfoExchange
    from ._responses_marketing import BusiFavorInfoFinder as BusiFavorInfoFinder
    from ._responses_marketing import BusiFavorInfoFixed as BusiFavorInfoFixed
    from ._responses_marketing import (
        BusiFavorInfoMiniProgram as BusiFavorInfoMiniProgram,
    )
    from ._responses_marketing import BusiFavorInfoUseRule as BusiFavorInfoUseRule
    from ._responses_marketing import BusiFavorInfoWeek as BusiFavorInfoWeek
    from ._responses_marketing import BusiFavorStockCreated as BusiFavorStockCreated
    from ._responses_marketing import DeliveryPlan as DeliveryPlan
    from ._responses_marketing import DeliveryPlanCallback as DeliveryPlanCallback
    from ._responses_marketing import DeliveryPlanPage as DeliveryPlanPage
    from ._responses_marketing import DeliveryPlanResult as DeliveryPlanResult
    from ._responses_marketing import FavorCallback as FavorCallback
    from ._responses_marketing import FavorCallbackUpdated as FavorCallbackUpdated
    from ._responses_marketing import FavorCoupon as FavorCoupon
    from ._responses_marketing import FavorCouponPage as FavorCouponPage
    from ._responses_marketing import FavorCouponSent as FavorCouponSent
    from ._responses_marketing import FavorCutToInfo as FavorCutToInfo
    from ._responses_marketing import FavorDiscountInfo as FavorDiscountInfo
    from ._responses_marketing import FavorFlow as FavorFlow
    from ._responses_marketing import FavorNormalCouponInfo as FavorNormalCouponInfo
    from ._responses_marketing import FavorRegion as FavorRegion
    from ._responses_marketing import FavorStock as FavorStock
    from ._responses_marketing import FavorStockCreated as FavorStockCreated
    from ._responses_marketing import FavorStockItems as FavorStockItems
    from ._responses_marketing import FavorStockMerchants as FavorStockMerchants
    from ._responses_marketing import FavorStockPage as FavorStockPage
    from ._responses_marketing import FavorStockPaused as FavorStockPaused
    from ._responses_marketing import FavorStockRestarted as FavorStockRestarted
    from ._responses_marketing import FavorStockRules as FavorStockRules
    from ._responses_marketing import FavorStockStarted as FavorStockStarted
    from ._responses_marketing import (
        MarketingAuthorizedStock as MarketingAuthorizedStock,
    )
    from ._responses_marketing import MarketingImage as MarketingImage
    from ._responses_marketing import MarketingPartnerInfo as MarketingPartnerInfo
    from ._responses_marketing import MarketingPartnership as MarketingPartnership
    from ._responses_marketing import (
        MarketingPartnershipEntry as MarketingPartnershipEntry,
    )
    from ._responses_marketing import (
        MarketingPartnershipPage as MarketingPartnershipPage,
    )
    from ._responses_marketing import PayGiftActivity as PayGiftActivity
    from ._responses_marketing import PayGiftAdvancedInfo as PayGiftAdvancedInfo
    from ._responses_marketing import PayGiftAwardInfo as PayGiftAwardInfo
    from ._responses_marketing import PayGiftAwardInfoSet as PayGiftAwardInfoSet
    from ._responses_marketing import PayGiftBaseInfo as PayGiftBaseInfo
    from ._responses_marketing import PayGiftCreated as PayGiftCreated
    from ._responses_marketing import PayGiftDayTimeInfo as PayGiftDayTimeInfo
    from ._responses_marketing import PayGiftGoods as PayGiftGoods
    from ._responses_marketing import PayGiftGoodsPage as PayGiftGoodsPage
    from ._responses_marketing import PayGiftInvalidMerchant as PayGiftInvalidMerchant
    from ._responses_marketing import PayGiftMerchant as PayGiftMerchant
    from ._responses_marketing import PayGiftMerchantPage as PayGiftMerchantPage
    from ._responses_marketing import PayGiftMerchantsAdded as PayGiftMerchantsAdded
    from ._responses_marketing import PayGiftMerchantsRemoved as PayGiftMerchantsRemoved
    from ._responses_marketing import PayGiftPage as PayGiftPage
    from ._responses_marketing import PayGiftPaymentMethod as PayGiftPaymentMethod
    from ._responses_marketing import PayGiftPaymentMode as PayGiftPaymentMode
    from ._responses_marketing import PayGiftPeriodsInfo as PayGiftPeriodsInfo
    from ._responses_marketing import PayGiftRuleInfo as PayGiftRuleInfo
    from ._responses_marketing import PayGiftSummary as PayGiftSummary
    from ._responses_marketing import PayGiftTerminated as PayGiftTerminated
    from ._responses_marketing import PayGiftTimeInfo as PayGiftTimeInfo
    from ._responses_marketing import ProductCoupon as ProductCoupon
    from ._responses_marketing import ProductCouponCallback as ProductCouponCallback
    from ._responses_marketing import ProductCouponChoiceInfo as ProductCouponChoiceInfo
    from ._responses_marketing import ProductCouponCreated as ProductCouponCreated
    from ._responses_marketing import (
        ProductCouponDisplayInfo as ProductCouponDisplayInfo,
    )
    from ._responses_marketing import ProductCouponImage as ProductCouponImage
    from ._responses_marketing import (
        ProductCouponImageReceipt as ProductCouponImageReceipt,
    )
    from ._responses_marketing import (
        ProductCouponImageResult as ProductCouponImageResult,
    )
    from ._responses_marketing import ProductCouponImageTask as ProductCouponImageTask
    from ._responses_marketing import (
        ProductCouponPackageInfo as ProductCouponPackageInfo,
    )
    from ._responses_marketing import (
        ProductCouponProgressiveInfo as ProductCouponProgressiveInfo,
    )
    from ._responses_marketing import ProductCouponSingleInfo as ProductCouponSingleInfo
    from ._responses_marketing import ProductStock as ProductStock
    from ._responses_marketing import ProductStockBundle as ProductStockBundle
    from ._responses_marketing import ProductStockBundleInfo as ProductStockBundleInfo
    from ._responses_marketing import ProductStockBundleItem as ProductStockBundleItem
    from ._responses_marketing import ProductStockCodeCount as ProductStockCodeCount
    from ._responses_marketing import ProductStockCodeFailure as ProductStockCodeFailure
    from ._responses_marketing import ProductStockCodeResult as ProductStockCodeResult
    from ._responses_marketing import (
        ProductStockDayPeriodInfo as ProductStockDayPeriodInfo,
    )
    from ._responses_marketing import ProductStockDetail as ProductStockDetail
    from ._responses_marketing import (
        ProductStockDiscountInfo as ProductStockDiscountInfo,
    )
    from ._responses_marketing import ProductStockDisplayInfo as ProductStockDisplayInfo
    from ._responses_marketing import (
        ProductStockExchangeInfo as ProductStockExchangeInfo,
    )
    from ._responses_marketing import (
        ProductStockIntervalInfo as ProductStockIntervalInfo,
    )
    from ._responses_marketing import (
        ProductStockMiniProgramInfo as ProductStockMiniProgramInfo,
    )
    from ._responses_marketing import ProductStockNormalInfo as ProductStockNormalInfo
    from ._responses_marketing import ProductStockNotifyInfo as ProductStockNotifyInfo
    from ._responses_marketing import (
        ProductStockOfficialAccountInfo as ProductStockOfficialAccountInfo,
    )
    from ._responses_marketing import ProductStockPage as ProductStockPage
    from ._responses_marketing import ProductStockPeriodInfo as ProductStockPeriodInfo
    from ._responses_marketing import (
        ProductStockSendRuleInfo as ProductStockSendRuleInfo,
    )
    from ._responses_marketing import ProductStockSent as ProductStockSent
    from ._responses_marketing import (
        ProductStockSingleRuleInfo as ProductStockSingleRuleInfo,
    )
    from ._responses_marketing import (
        ProductStockStoreDisplayInfo as ProductStockStoreDisplayInfo,
    )
    from ._responses_marketing import (
        ProductStockStoreFailure as ProductStockStoreFailure,
    )
    from ._responses_marketing import ProductStockStoreInfo as ProductStockStoreInfo
    from ._responses_marketing import ProductStockStorePage as ProductStockStorePage
    from ._responses_marketing import ProductStockStoreResult as ProductStockStoreResult
    from ._responses_marketing import ProductStockUsageInfo as ProductStockUsageInfo
    from ._responses_marketing import ProductStockWeeklyInfo as ProductStockWeeklyInfo
    from ._responses_marketing import ProductUserBundle as ProductUserBundle
    from ._responses_marketing import ProductUserBundleInfo as ProductUserBundleInfo
    from ._responses_marketing import ProductUserBundleItem as ProductUserBundleItem
    from ._responses_marketing import ProductUserConfirmed as ProductUserConfirmed
    from ._responses_marketing import ProductUserCoupon as ProductUserCoupon
    from ._responses_marketing import ProductUserPage as ProductUserPage
    from ._responses_marketing import ProductUserPaymentInfo as ProductUserPaymentInfo
    from ._responses_marketing import ProductUserPreSendToken as ProductUserPreSendToken
    from ._responses_marketing import ProductUserReturned as ProductUserReturned
    from ._responses_marketing import (
        ProductUserScorePaymentInfo as ProductUserScorePaymentInfo,
    )
    from ._responses_marketing import ProductUserTagInfo as ProductUserTagInfo
    from ._responses_marketing import ProductUserUsage as ProductUserUsage
    from ._responses_mch_alter_apply import (
        EcommerceSubjectChange as EcommerceSubjectChange,
    )
    from ._responses_mch_alter_apply import (
        EcommerceSubjectChangeCreated as EcommerceSubjectChangeCreated,
    )
    from ._responses_mch_alter_apply import (
        EcommerceSubjectChangeRejection as EcommerceSubjectChangeRejection,
    )
    from ._responses_mch_alter_apply import (
        EcommerceSubjectChangeRevoked as EcommerceSubjectChangeRevoked,
    )
    from ._responses_mch_operate import (
        LegacyCancellationWithdrawal as LegacyCancellationWithdrawal,
    )
    from ._responses_mch_operate import (
        LegacyCancellationWithdrawalCreated as LegacyCancellationWithdrawalCreated,
    )
    from ._responses_mch_operate import (
        LegacyCancellationWithdrawalOrder as LegacyCancellationWithdrawalOrder,
    )
    from ._responses_mch_operation_manage import (
        SubMerchantLimitations as SubMerchantLimitations,
    )
    from ._responses_mch_operation_manage import (
        SubMerchantRecoverySpecification as SubMerchantRecoverySpecification,
    )
    from ._responses_med_ins import MedicalCashAddInfo as MedicalCashAddInfo
    from ._responses_med_ins import MedicalCashReduceInfo as MedicalCashReduceInfo
    from ._responses_med_ins import MedicalOrder as MedicalOrder
    from ._responses_med_ins import PartnerMedicalOrder as PartnerMedicalOrder
    from ._responses_merchant import EcommerceBalance as EcommerceBalance
    from ._responses_merchant import (
        EcommerceWithdrawalCreated as EcommerceWithdrawalCreated,
    )
    from ._responses_merchant import (
        EcommerceWithdrawalDetail as EcommerceWithdrawalDetail,
    )
    from ._responses_merchant import PartnerMedia as PartnerMedia
    from ._responses_merchant_risk_manage import (
        LegacyViolationAddress as LegacyViolationAddress,
    )
    from ._responses_merchant_service import Complaint as Complaint
    from ._responses_merchant_service import (
        ComplaintAdditionalInfo as ComplaintAdditionalInfo,
    )
    from ._responses_merchant_service import ComplaintEvidence as ComplaintEvidence
    from ._responses_merchant_service import ComplaintHistory as ComplaintHistory
    from ._responses_merchant_service import (
        ComplaintHistoryAction as ComplaintHistoryAction,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryBlock as ComplaintHistoryBlock,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryButton as ComplaintHistoryButton,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryButtonGroup as ComplaintHistoryButtonGroup,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryClick as ComplaintHistoryClick,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryControl as ComplaintHistoryControl,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryEntry as ComplaintHistoryEntry,
    )
    from ._responses_merchant_service import ComplaintHistoryFAQ as ComplaintHistoryFAQ
    from ._responses_merchant_service import (
        ComplaintHistoryFAQList as ComplaintHistoryFAQList,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryImage as ComplaintHistoryImage,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryInvalidInfo as ComplaintHistoryInvalidInfo,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryMessage as ComplaintHistoryMessage,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryMessageInfo as ComplaintHistoryMessageInfo,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryMiniProgram as ComplaintHistoryMiniProgram,
    )
    from ._responses_merchant_service import (
        ComplaintHistoryText as ComplaintHistoryText,
    )
    from ._responses_merchant_service import (
        ComplaintImageUploaded as ComplaintImageUploaded,
    )
    from ._responses_merchant_service import (
        ComplaintImmediateResponse as ComplaintImmediateResponse,
    )
    from ._responses_merchant_service import ComplaintList as ComplaintList
    from ._responses_merchant_service import (
        ComplaintNotificationAddress as ComplaintNotificationAddress,
    )
    from ._responses_merchant_service import ComplaintOrder as ComplaintOrder
    from ._responses_merchant_service import (
        ComplaintReturnAddress as ComplaintReturnAddress,
    )
    from ._responses_merchant_service import (
        ComplaintServiceOrder as ComplaintServiceOrder,
    )
    from ._responses_merchant_service import ComplaintSharePower as ComplaintSharePower
    from ._responses_merchant_service import ComplaintSummary as ComplaintSummary
    from ._responses_merchant_service import PartnerComplaint as PartnerComplaint
    from ._responses_merchant_service import (
        PartnerComplaintList as PartnerComplaintList,
    )
    from ._responses_merchant_service import (
        PartnerComplaintSummary as PartnerComplaintSummary,
    )
    from ._responses_mobile_plus import MobilePlusAmount as MobilePlusAmount
    from ._responses_mobile_plus import MobilePlusContract as MobilePlusContract
    from ._responses_mobile_plus import MobilePlusOrder as MobilePlusOrder
    from ._responses_mobile_plus import (
        MobilePlusOrderAcceptance as MobilePlusOrderAcceptance,
    )
    from ._responses_mobile_plus import MobilePlusPayer as MobilePlusPayer
    from ._responses_mobile_plus import MobilePlusPlateDetail as MobilePlusPlateDetail
    from ._responses_mobile_plus import MobilePlusPresignToken as MobilePlusPresignToken
    from ._responses_mobile_plus import MobilePlusSceneDetail as MobilePlusSceneDetail
    from ._responses_mobile_plus import MobilePlusTermination as MobilePlusTermination
    from ._responses_mobile_plus import MobilePlusTripDetail as MobilePlusTripDetail
    from ._responses_mobile_plus import (
        PartnerMobilePlusContract as PartnerMobilePlusContract,
    )
    from ._responses_mobile_plus import PartnerMobilePlusOrder as PartnerMobilePlusOrder
    from ._responses_mobile_plus import (
        PartnerMobilePlusOrderAcceptance as PartnerMobilePlusOrderAcceptance,
    )
    from ._responses_new_tax_control_fapiao import InvoiceAbility as InvoiceAbility
    from ._responses_new_tax_control_fapiao import (
        InvoiceApplication as InvoiceApplication,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceBillingPerson as InvoiceBillingPerson,
    )
    from ._responses_new_tax_control_fapiao import InvoiceBuyer as InvoiceBuyer
    from ._responses_new_tax_control_fapiao import InvoiceCard as InvoiceCard
    from ._responses_new_tax_control_fapiao import (
        InvoiceConfiguration as InvoiceConfiguration,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceDigitalTaxMode as InvoiceDigitalTaxMode,
    )
    from ._responses_new_tax_control_fapiao import InvoiceDocument as InvoiceDocument
    from ._responses_new_tax_control_fapiao import InvoiceExtra as InvoiceExtra
    from ._responses_new_tax_control_fapiao import InvoiceFileInfo as InvoiceFileInfo
    from ._responses_new_tax_control_fapiao import InvoiceFiles as InvoiceFiles
    from ._responses_new_tax_control_fapiao import (
        InvoiceFileUpload as InvoiceFileUpload,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceInformation as InvoiceInformation,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceInvitedMerchant as InvoiceInvitedMerchant,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceInvitedPage as InvoiceInvitedPage,
    )
    from ._responses_new_tax_control_fapiao import (
        InvoiceInviteLinks as InvoiceInviteLinks,
    )
    from ._responses_new_tax_control_fapiao import InvoiceInviteUrl as InvoiceInviteUrl
    from ._responses_new_tax_control_fapiao import InvoiceItem as InvoiceItem
    from ._responses_new_tax_control_fapiao import (
        InvoiceMerchantStatus as InvoiceMerchantStatus,
    )
    from ._responses_new_tax_control_fapiao import InvoiceSeller as InvoiceSeller
    from ._responses_new_tax_control_fapiao import InvoiceTemplate as InvoiceTemplate
    from ._responses_new_tax_control_fapiao import InvoiceThirdMode as InvoiceThirdMode
    from ._responses_new_tax_control_fapiao import InvoiceTitle as InvoiceTitle
    from ._responses_new_tax_control_fapiao import InvoiceTitleUrl as InvoiceTitleUrl
    from ._responses_parking import ParkingReminderAccepted as ParkingReminderAccepted
    from ._responses_parking import (
        ParkingReminderApplication as ParkingReminderApplication,
    )
    from ._responses_parking import ParkingReminderCreated as ParkingReminderCreated
    from ._responses_parking import ParkingReminderDetail as ParkingReminderDetail
    from ._responses_parking import ParkingReminderEntered as ParkingReminderEntered
    from ._responses_parking import ParkingReminderFee as ParkingReminderFee
    from ._responses_parking import (
        ParkingReminderInfoChargingRule as ParkingReminderInfoChargingRule,
    )
    from ._responses_parking import (
        ParkingReminderInfoInterval as ParkingReminderInfoInterval,
    )
    from ._responses_parking import ParkingReminderInfoLot as ParkingReminderInfoLot
    from ._responses_parking import (
        ParkingReminderInfoPerEntry as ParkingReminderInfoPerEntry,
    )
    from ._responses_parking import (
        ParkingReminderInfoSegment as ParkingReminderInfoSegment,
    )
    from ._responses_parking import ParkingReminderLotDetail as ParkingReminderLotDetail
    from ._responses_parking import ParkingReminderPage as ParkingReminderPage
    from ._responses_parking import ParkingReminderReview as ParkingReminderReview
    from ._responses_parking import (
        ParkingReminderReviewField as ParkingReminderReviewField,
    )
    from ._responses_pay import PartnerTransaction as PartnerTransaction
    from ._responses_pay import PartnerTransactionById as PartnerTransactionById
    from ._responses_pay import PartnerTransactionPayer as PartnerTransactionPayer
    from ._responses_pay import Transaction as Transaction
    from ._responses_pay import TransactionAmount as TransactionAmount
    from ._responses_pay import TransactionById as TransactionById
    from ._responses_pay_score import (
        PartnerPayScoreOrderCreated as PartnerPayScoreOrderCreated,
    )
    from ._responses_pay_score import (
        PartnerPayScoreOrderDetail as PartnerPayScoreOrderDetail,
    )
    from ._responses_pay_score import PayScoreOrderCanceled as PayScoreOrderCanceled
    from ._responses_pay_score import (
        PayScoreOrderCollectionInfo as PayScoreOrderCollectionInfo,
    )
    from ._responses_pay_score import PayScoreOrderCompleted as PayScoreOrderCompleted
    from ._responses_pay_score import PayScoreOrderCreated as PayScoreOrderCreated
    from ._responses_pay_score import PayScoreOrderDetail as PayScoreOrderDetail
    from ._responses_pay_score import (
        PayScoreOrderDiscountInfo as PayScoreOrderDiscountInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderEndLocationInfo as PayScoreOrderEndLocationInfo,
    )
    from ._responses_pay_score import PayScoreOrderGoodsInfo as PayScoreOrderGoodsInfo
    from ._responses_pay_score import (
        PayScoreOrderLocationInfo as PayScoreOrderLocationInfo,
    )
    from ._responses_pay_score import PayScoreOrderModified as PayScoreOrderModified
    from ._responses_pay_score import (
        PayScoreOrderModifiedPaymentInfo as PayScoreOrderModifiedPaymentInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderPaymentDetailInfo as PayScoreOrderPaymentDetailInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderPaymentInfo as PayScoreOrderPaymentInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderPromotionInfo as PayScoreOrderPromotionInfo,
    )
    from ._responses_pay_score import PayScoreOrderRiskInfo as PayScoreOrderRiskInfo
    from ._responses_pay_score import PayScoreOrderSynced as PayScoreOrderSynced
    from ._responses_pay_score import (
        PayScoreOrderSyncedCollectionInfo as PayScoreOrderSyncedCollectionInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderSyncedDiscountInfo as PayScoreOrderSyncedDiscountInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderSyncedPaymentDetailInfo as PayScoreOrderSyncedPaymentDetailInfo,
    )
    from ._responses_pay_score import (
        PayScoreOrderTimeRangeInfo as PayScoreOrderTimeRangeInfo,
    )
    from ._responses_plat_solution import (
        EcommerceWithdrawalDayEndDetail as EcommerceWithdrawalDayEndDetail,
    )
    from ._responses_profit_sharing import (
        PartnerProfitSharingDetail as PartnerProfitSharingDetail,
    )
    from ._responses_profit_sharing import (
        PartnerProfitSharingOrder as PartnerProfitSharingOrder,
    )
    from ._responses_profit_sharing import (
        PartnerProfitSharingReceiverAddResponse as PartnerProfitSharingReceiverAddResponse,
    )
    from ._responses_profit_sharing import (
        PartnerProfitSharingReceiverDeleteResponse as PartnerProfitSharingReceiverDeleteResponse,
    )
    from ._responses_profit_sharing import (
        PartnerProfitSharingReturn as PartnerProfitSharingReturn,
    )
    from ._responses_profit_sharing import ProfitSharingBill as ProfitSharingBill
    from ._responses_profit_sharing import ProfitSharingDetail as ProfitSharingDetail
    from ._responses_profit_sharing import (
        ProfitSharingMaxRatio as ProfitSharingMaxRatio,
    )
    from ._responses_profit_sharing import ProfitSharingOrder as ProfitSharingOrder
    from ._responses_profit_sharing import (
        ProfitSharingReceiverAddResponse as ProfitSharingReceiverAddResponse,
    )
    from ._responses_profit_sharing import (
        ProfitSharingReceiverDeleteResponse as ProfitSharingReceiverDeleteResponse,
    )
    from ._responses_profit_sharing import (
        ProfitSharingRemaining as ProfitSharingRemaining,
    )
    from ._responses_profit_sharing import ProfitSharingReturn as ProfitSharingReturn
    from ._responses_refund import PartnerPayScoreRefund as PartnerPayScoreRefund
    from ._responses_refund import PayScoreRefund as PayScoreRefund
    from ._responses_refund import Refund as Refund
    from ._responses_refund import RefundAccount as RefundAccount
    from ._responses_refund import RefundAmount as RefundAmount
    from ._responses_refund import RefundPromotion as RefundPromotion
    from ._responses_refund import RefundPromotionGoods as RefundPromotionGoods
    from ._responses_refund import TrafficRefund as TrafficRefund
    from ._responses_security import SecurityEcho as SecurityEcho
    from ._responses_shared import AppPrepayResponse as AppPrepayResponse
    from ._responses_shared import Bill as Bill
    from ._responses_shared import BillPart as BillPart
    from ._responses_shared import DeviceScene as DeviceScene
    from ._responses_shared import DiscountGoods as DiscountGoods
    from ._responses_shared import H5PrepayResponse as H5PrepayResponse
    from ._responses_shared import JsapiPrepayResponse as JsapiPrepayResponse
    from ._responses_shared import NativePrepayResponse as NativePrepayResponse
    from ._responses_shared import PaidCombineAmount as PaidCombineAmount
    from ._responses_shared import PaymentPromotion as PaymentPromotion
    from ._responses_shared import Promotion as Promotion
    from ._responses_shared import SubMerchantBill as SubMerchantBill
    from ._responses_shared import TransactionPayer as TransactionPayer
    from ._responses_shared import TransactionScene as TransactionScene
    from ._responses_shared import (
        TransferAuthorizationCloseInfo as TransferAuthorizationCloseInfo,
    )
    from ._responses_smart_guide import SmartGuideCreated as SmartGuideCreated
    from ._responses_smart_guide import SmartGuideInfo as SmartGuideInfo
    from ._responses_smart_guide import SmartGuidePage as SmartGuidePage
    from ._responses_transfer import LegacyBatchCreated as LegacyBatchCreated
    from ._responses_transfer import LegacyBatchDetail as LegacyBatchDetail
    from ._responses_transfer import LegacyBatchDetailStatus as LegacyBatchDetailStatus
    from ._responses_transfer import LegacyBatchQuery as LegacyBatchQuery
    from ._responses_transfer import LegacyBatchReceipt as LegacyBatchReceipt
    from ._responses_transfer import LegacyBatchSummary as LegacyBatchSummary
    from ._responses_transfer_detail import LegacyDetailReceipt as LegacyDetailReceipt
    from ._responses_vehicle import ParkingAcceptanceAmount as ParkingAcceptanceAmount
    from ._responses_vehicle import ParkingAmount as ParkingAmount
    from ._responses_vehicle import ParkingEntry as ParkingEntry
    from ._responses_vehicle import ParkingInfo as ParkingInfo
    from ._responses_vehicle import ParkingOrder as ParkingOrder
    from ._responses_vehicle import ParkingOrderAcceptance as ParkingOrderAcceptance
    from ._responses_vehicle import ParkingPayer as ParkingPayer
    from ._responses_vehicle import ParkingPromotion as ParkingPromotion
    from ._responses_vehicle import ParkingService as ParkingService
    from ._responses_vehicle import PartnerParkingOrder as PartnerParkingOrder
    from ._responses_vehicle import (
        PartnerParkingOrderAcceptance as PartnerParkingOrderAcceptance,
    )
    from ._responses_vehicle import PartnerParkingPayer as PartnerParkingPayer
else:

    def __getattr__(name: str) -> type:
        """Resolve only declared names and cache the original class."""
        if name not in _GROUPS:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        module = import_module("._responses_" + _GROUPS[name], __package__)
        return globals().setdefault(name, getattr(module, name))
