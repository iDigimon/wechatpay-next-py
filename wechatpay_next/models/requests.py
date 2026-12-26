"""Generated public model names. Resolve each product only on first use."""

from importlib import import_module
from typing import TYPE_CHECKING

_GROUPS = {
    "LegacyBatchItem": "transfer",
    "LegacyBatchCreateParams": "transfer",
    "LegacyBatchGetParams": "transfer",
    "LegacyBatchDetailParams": "transfer",
    "LegacyBatchReceiptParams": "transfer",
    "LegacyBatchDetailReceiptParams": "transfer_detail",
    "OrderAmount": "pay",
    "Payer": "shared",
    "Goods": "pay",
    "OrderDetail": "pay",
    "StoreInfo": "pay",
    "SceneInfo": "pay",
    "SettleInfo": "shared",
    "NativePrepayParams": "pay",
    "JsapiPrepayParams": "pay",
    "TransactionGetParams": "pay",
    "TransactionCloseParams": "pay",
    "RefundSource": "shared",
    "RefundRequestAmount": "refund",
    "RefundGoods": "refund",
    "RefundCreateParams": "refund",
    "RefundGetParams": "refund",
    "PartnerNativePrepayParams": "pay",
    "H5Info": "shared",
    "H5SceneInfo": "pay",
    "AppPrepayParams": "pay",
    "H5PrepayParams": "pay",
    "PartnerAppPrepayParams": "pay",
    "PartnerH5PrepayParams": "pay",
    "PartnerPayer": "pay",
    "PartnerJsapiPrepayParams": "pay",
    "PartnerTransactionGetParams": "pay",
    "PartnerTransactionCloseParams": "pay",
    "PartnerRefundCreateParams": "refund",
    "PartnerRefundGetParams": "refund",
    "CombineAmount": "shared",
    "CombineScene": "combine_transactions",
    "CombineH5Scene": "combine_transactions",
    "CombineGoodsOrder": "other",
    "CombineSubOrder": "combine_transactions",
    "PartnerCombineSubOrder": "combine_transactions",
    "PartnerCombinePayer": "combine_transactions",
    "CombineTransactionGetParams": "combine_transactions",
    "CombineCloseOrder": "combine_transactions",
    "PartnerCombineCloseOrder": "combine_transactions",
    "CombineTransactionCloseParams": "combine_transactions",
    "PartnerCombineTransactionCloseParams": "combine_transactions",
    "CombineNativePrepayParams": "combine_transactions",
    "CombineAppPrepayParams": "combine_transactions",
    "CombineH5PrepayParams": "combine_transactions",
    "CombineJsapiPrepayParams": "combine_transactions",
    "PartnerCombineNativePrepayParams": "combine_transactions",
    "PartnerCombineAppPrepayParams": "combine_transactions",
    "PartnerCombineH5PrepayParams": "combine_transactions",
    "PartnerCombineJsapiPrepayParams": "combine_transactions",
    "SecurityEchoParams": "security",
    "CertificateListParams": "certificates",
    "AbnormalRefundParams": "refund",
    "PartnerAbnormalRefundParams": "refund",
    "TradeBillParams": "bill",
    "PartnerTradeBillParams": "bill",
    "FundFlowBillParams": "bill",
    "SubMerchantFundFlowBillParams": "bill",
    "ProfitSharingRemainingParams": "profit_sharing",
    "ProfitSharingMaxRatioParams": "profit_sharing",
    "ProfitSharingGetParams": "profit_sharing",
    "PartnerProfitSharingGetParams": "profit_sharing",
    "ProfitSharingAllocation": "profit_sharing",
    "PartnerProfitSharingAllocation": "profit_sharing",
    "ProfitSharingCreateParams": "profit_sharing",
    "PartnerProfitSharingCreateParams": "profit_sharing",
    "ProfitSharingUnfreezeParams": "profit_sharing",
    "PartnerProfitSharingUnfreezeParams": "profit_sharing",
    "ProfitSharingBillParams": "profit_sharing",
    "PartnerProfitSharingBillParams": "profit_sharing",
    "ProfitSharingReceiverDeleteParams": "profit_sharing",
    "PartnerProfitSharingReceiverDeleteParams": "profit_sharing",
    "ProfitSharingReceiverAddParams": "profit_sharing",
    "PartnerProfitSharingReceiverAddParams": "profit_sharing",
    "ProfitSharingReturnCreateParams": "profit_sharing",
    "PartnerProfitSharingReturnCreateParams": "profit_sharing",
    "ProfitSharingReturnGetParams": "profit_sharing",
    "PartnerProfitSharingReturnGetParams": "profit_sharing",
    "TransferGetParams": "fund_app",
    "TransferSceneReportInfo": "fund_app",
    "TransferReceiveStyle": "fund_app",
    "TransferCreateParams": "fund_app",
    "TransferCancelParams": "fund_app",
    "TransferAuthorizationInfo": "fund_app",
    "TransferCreateWithAuthorizationParams": "fund_app",
    "TransferAuthorizationScene": "fund_app",
    "TransferAuthorizationCreateParams": "fund_app",
    "TransferAuthorizationCloseParams": "fund_app",
    "TransferAuthorizationGetParams": "fund_app",
    "TransferCreateAuthorizedParams": "fund_app",
    "TransferReceiptParams": "fund_app",
    "PartnerMediaUploadParams": "merchant",
    "InactiveVerificationCreateParams": "compliance",
    "InactiveVerificationGetParams": "compliance",
    "BankListParams": "capital",
    "BankBranchListParams": "capital",
    "SubApplicationCreateParams": "applyment4sub",
    "SubApplicationContact": "applyment4sub",
    "SubApplicationSubject": "applyment4sub",
    "SubApplicationBusinessLicense": "applyment4sub",
    "SubApplicationCertificate": "applyment4sub",
    "SubApplicationFinanceInstitution": "applyment4sub",
    "SubApplicationIdentity": "applyment4sub",
    "SubApplicationIdCard": "applyment4sub",
    "SubApplicationIdDocument": "applyment4sub",
    "SubApplicationBeneficialOwner": "applyment4sub",
    "SubApplicationBusiness": "applyment4sub",
    "SubApplicationSales": "applyment4sub",
    "SubApplicationStore": "applyment4sub",
    "SubApplicationMp": "applyment4sub",
    "SubApplicationMiniProgram": "applyment4sub",
    "SubApplicationApp": "applyment4sub",
    "SubApplicationWeb": "applyment4sub",
    "SubApplicationWeWork": "applyment4sub",
    "SubApplicationSettlement": "applyment4sub",
    "SubApplicationBankAccount": "applyment4sub",
    "SubApplicationAddition": "applyment4sub",
    "SubApplicationGetParams": "applyment4sub",
    "SubSettlementModifyParams": "apply4sub",
    "SubSettlementGetParams": "apply4sub",
    "SubSettlementGetApplicationParams": "apply4sub",
    "SubMerchantLimitationsParams": "mch_operation_manage",
    "ComplaintListParams": "merchant_service",
    "ComplaintGetParams": "merchant_service",
    "ComplaintHistoryParams": "merchant_service",
    "ComplaintNotificationAddressParams": "merchant_service",
    "ComplaintNotificationEmptyParams": "merchant_service",
    "ComplaintCompleteParams": "merchant_service",
    "ComplaintMiniProgram": "merchant_service",
    "ComplaintRespondParams": "merchant_service",
    "ComplaintUpdateRefundProgressParams": "merchant_service",
    "ComplaintMessageText": "merchant_service",
    "ComplaintMessageImage": "merchant_service",
    "ComplaintMessageMiniProgram": "merchant_service",
    "ComplaintMessageInfo": "merchant_service",
    "ComplaintMessageAction": "merchant_service",
    "ComplaintMessageInvalidInfo": "merchant_service",
    "ComplaintMessageButton": "merchant_service",
    "ComplaintMessageControl": "merchant_service",
    "ComplaintMessageFaq": "merchant_service",
    "ComplaintMessageFaqList": "merchant_service",
    "ComplaintMessageButtonGroup": "merchant_service",
    "ComplaintMessageBlock": "merchant_service",
    "ComplaintMessage": "merchant_service",
    "ComplaintRespondImmediateParams": "merchant_service",
    "ComplaintImageUploadParams": "merchant_service",
    "ComplaintImageDownloadParams": "merchant_service",
    "PapayDeductDuration": "papay",
    "PapayEstimatedAmount": "papay",
    "PapayNotifyParams": "papay",
    "EcommerceApplicationCreateParams": "ecommerce",
    "EcommerceApplicationLicense": "ecommerce",
    "EcommerceApplicationFinance": "ecommerce",
    "EcommerceApplicationIdCard": "ecommerce",
    "EcommerceApplicationIdDocument": "ecommerce",
    "EcommerceApplicationBeneficialOwner": "ecommerce",
    "EcommerceApplicationAccount": "ecommerce",
    "EcommerceApplicationContact": "ecommerce",
    "EcommerceApplicationSales": "ecommerce",
    "EcommerceApplicationSettlement": "ecommerce",
    "EcommerceApplicationGetParams": "ecommerce",
    "EcommerceApplicationRevokeParams": "ecommerce",
    "EcommerceCancellationValidateParams": "ecommerce",
    "EcommerceCancellationCreateParams": "ecommerce",
    "EcommerceCancellationPayee": "ecommerce",
    "EcommerceCancellationBankAccount": "ecommerce",
    "EcommerceCancellationIdentity": "ecommerce",
    "EcommerceCancellationProof": "ecommerce",
    "EcommerceCancellationGetParams": "ecommerce",
    "EcommerceSubjectListParams": "ecommerce",
    "EcommerceSubjectChangeCreateParams": "mch_alter_apply",
    "EcommerceSubjectChangeLicense": "mch_alter_apply",
    "EcommerceSubjectChangeCertificate": "mch_alter_apply",
    "EcommerceSubjectChangeFinance": "mch_alter_apply",
    "EcommerceSubjectChangeLegalPerson": "mch_alter_apply",
    "EcommerceSubjectChangeOwner": "mch_alter_apply",
    "EcommerceSubjectChangeAddition": "mch_alter_apply",
    "EcommerceSubjectChangeGetParams": "mch_alter_apply",
    "EcommerceSubjectChangeRevokeParams": "mch_alter_apply",
    "EcommerceSettleInfo": "shared",
    "EcommerceCombineSubOrder": "combine_transactions",
    "EcommerceNativePrepayParams": "pay",
    "EcommerceCombineNativePrepayParams": "combine_transactions",
    "EcommerceJsapiPrepayParams": "pay",
    "EcommerceCombineJsapiPrepayParams": "combine_transactions",
    "EcommerceH5PrepayParams": "pay",
    "EcommerceCombineH5PrepayParams": "combine_transactions",
    "EcommerceAppPrepayParams": "pay",
    "EcommerceCombineAppPrepayParams": "combine_transactions",
    "EcommerceSharingGetParams": "ecommerce",
    "EcommerceSharingAllocation": "ecommerce",
    "EcommerceSharingCreateParams": "ecommerce",
    "EcommerceSharingReturnGetParams": "ecommerce",
    "EcommerceSharingReturnCreateParams": "ecommerce",
    "EcommerceSharingUnfreezeParams": "ecommerce",
    "EcommerceSharingRemainingParams": "ecommerce",
    "EcommerceSharingReceiverDeleteParams": "ecommerce",
    "EcommerceSharingReceiverAddParams": "ecommerce",
    "EcommerceSubsidyCancelParams": "ecommerce",
    "EcommerceSubsidyCreateParams": "ecommerce",
    "EcommerceSubsidyReturnParams": "ecommerce",
    "EcommerceRefundRequestAmount": "ecommerce",
    "EcommerceRefundCreateParams": "ecommerce",
    "EcommerceRefundGetParams": "ecommerce",
    "EcommerceRefundAdvanceParams": "ecommerce",
    "EcommerceRefundAbnormalParams": "ecommerce",
    "EcommerceBalanceGetParams": "merchant",
    "EcommerceBalanceDayEndParams": "merchant",
    "EcommerceBalanceSubMerchantGetParams": "ecommerce",
    "EcommerceBalanceSubMerchantDayEndParams": "ecommerce",
    "EcommerceWithdrawalSubMerchantCreateParams": "ecommerce",
    "EcommerceWithdrawalSubMerchantGetParams": "ecommerce",
    "EcommerceWithdrawalCreateParams": "merchant",
    "EcommerceWithdrawalGetParams": "merchant",
    "EcommerceWithdrawalDayEndCreateParams": "plat_solution",
    "EcommerceWithdrawalDayEndGetParams": "plat_solution",
    "EcommerceExceptionBillParams": "merchant",
    "EcommerceFundFlowBillParams": "ecommerce",
    "EcommerceExchangeBillParams": "funds_to_oversea",
    "EcommerceOverseasRemainingParams": "funds_to_oversea",
    "EcommerceOverseasGetParams": "funds_to_oversea",
    "EcommerceOverseasGoods": "funds_to_oversea",
    "EcommerceOverseasSeller": "funds_to_oversea",
    "EcommerceOverseasExpress": "funds_to_oversea",
    "EcommerceOverseasPayee": "funds_to_oversea",
    "EcommerceOverseasPresale": "funds_to_oversea",
    "EcommerceOverseasCreateParams": "funds_to_oversea",
    "FavorStockUseRule": "marketing",
    "FavorPatternInfo": "marketing",
    "FavorFixedNormalCoupon": "marketing",
    "FavorLimitCard": "marketing",
    "FavorCouponUseRule": "marketing",
    "FavorStockCreateParams": "marketing",
    "FavorStockParams": "marketing",
    "FavorStockScopeParams": "marketing",
    "FavorStockListParams": "marketing",
    "FavorCouponListParams": "marketing",
    "FavorCouponSendParams": "marketing",
    "FavorCouponGetParams": "marketing",
    "FavorCallbackGetParams": "marketing",
    "FavorCallbackSetParams": "marketing",
    "BusinessCircleNotifyPointsParams": "business_circle",
    "BusinessCircleGetAuthorizationParams": "business_circle",
    "BusinessCircleGetPointsStatusParams": "business_circle",
    "BusinessCircleSyncParkingParams": "business_circle",
    "SmartGuideListParams": "smart_guide",
    "SmartGuideCreateParams": "smart_guide",
    "SmartGuideUpdateParams": "smart_guide",
    "SmartGuideAssignParams": "smart_guide",
    "PartnerBusinessCircleNotifyPointsParams": "business_circle",
    "PartnerBusinessCircleGetAuthorizationParams": "business_circle",
    "PartnerBusinessCircleGetPointsStatusParams": "business_circle",
    "PartnerBusinessCircleSyncParkingParams": "business_circle",
    "PartnerSmartGuideListParams": "smart_guide",
    "PartnerSmartGuideCreateParams": "smart_guide",
    "PartnerSmartGuideUpdateParams": "smart_guide",
    "PartnerSmartGuideAssignParams": "smart_guide",
    "MarketingImageParams": "marketing",
    "FavorFlowParams": "marketing",
    "MarketingPartner": "marketing",
    "MarketingStockAuthorization": "marketing",
    "MarketingPartnershipBuildParams": "marketing",
    "MarketingPartnershipListParams": "marketing",
    "BusiFavorDayRange": "marketing",
    "BusiFavorWeek": "marketing",
    "BusiFavorDateRange": "marketing",
    "BusiFavorAvailability": "marketing",
    "BusiFavorFixed": "marketing",
    "BusiFavorDiscount": "marketing",
    "BusiFavorExchange": "marketing",
    "BusiFavorUseRule": "marketing",
    "BusiFavorMiniProgram": "marketing",
    "BusiFavorEntrance": "marketing",
    "BusiFavorFinder": "marketing",
    "BusiFavorDisplay": "marketing",
    "BusiFavorSendRule": "marketing",
    "BusiFavorNotifyConfig": "marketing",
    "BusiFavorStockCreateParams": "marketing",
    "PartnerBusiFavorStockCreateParams": "marketing",
    "BusiFavorCouponListParams": "marketing",
    "BusiFavorCouponGetParams": "marketing",
    "BrandApplicationAdmin": "brand",
    "BrandApplicationSubject": "brand",
    "BrandApplicationBasics": "brand",
    "BrandApplicationCertificate": "brand",
    "BrandApplicationTrademark": "brand",
    "BrandApplicationCreateParams": "brand",
    "BrandApplicationGetParams": "brand",
    "BrandApplicationCancelParams": "brand",
    "BrandCardMiniProgram": "brand",
    "BrandCardCustomerService": "brand",
    "BrandCardService": "brand",
    "BrandCardCreateParams": "brand",
    "BrandCardLookupParams": "brand",
    "BrandCardPublishParams": "brand",
    "BrandCardLinkCreateParams": "brand",
    "BrandCardLinkUnbindParams": "brand",
    "BrandCardLinkGetParams": "brand",
    "BrandCardLinkListParams": "brand",
    "BrandStoreBasics": "brand",
    "BrandStoreAddress": "brand",
    "BrandStoreBusiness": "brand",
    "BrandStoreCreateParams": "brand",
    "BrandStoreUpdateParams": "brand",
    "BrandStoreParams": "brand",
    "BrandStoreListParams": "brand",
    "BrandAuthorityParams": "brand_basic",
    "BrandSharingAllocation": "brand",
    "BrandSharingCreateParams": "brand",
    "BrandSharingGetParams": "brand",
    "BrandSharingUnfreezeParams": "brand",
    "BrandSharingRatioParams": "brand",
    "BrandSharingRemainingParams": "brand",
    "BrandSharingReturnCreateParams": "brand",
    "BrandSharingReturnGetParams": "brand",
    "BrandSharingReceiverDeleteParams": "brand",
    "BrandSharingReceiverAddParams": "brand",
    "BrandMemberValidity": "brand",
    "BrandMemberJump": "brand",
    "BrandMemberPurchaseJump": "brand",
    "BrandMemberCustomField": "brand",
    "BrandMemberForm": "brand",
    "BrandMemberCardCreateParams": "brand",
    "BrandMemberCardParams": "brand",
    "BrandMemberCardListParams": "brand",
    "BrandMemberCardUpdateParams": "brand",
    "BrandMemberPersonalField": "brand",
    "BrandMemberChoice": "brand",
    "BrandMemberPersonalInfo": "brand",
    "BrandMemberUserCardParams": "brand",
    "BrandMemberUserCardListParams": "brand",
    "BrandMemberUserCardUpdateParams": "brand",
    "BrandMemberUserCardInvalidateParams": "brand",
    "BrandMemberUserCardImportParams": "brand",
    "BrandMemberUserCardConfirmParams": "brand",
    "BrandMemberPreAuthTokenParams": "brand",
    "BrandMemberFeedCreateParams": "brand",
    "BrandMemberExchangeConfirmParams": "brand",
    "BrandMemberPointsSyncParams": "brand",
    "BrandMemberSingleCouponRule": "brand",
    "BrandMemberMultiCouponRule": "brand",
    "BrandMemberGiftStock": "brand",
    "BrandMemberGiftRule": "brand",
    "BrandMemberDiscountActivityCreateParams": "brand",
    "MemberCardGuide": "marketing",
    "PartnerMemberCardGuide": "marketing",
    "MemberCardRightsParams": "marketing",
    "PartnerMemberCardRightsParams": "marketing",
    "GoldPlanChangeParams": "gold_plan",
    "GoldPlanReceiptParams": "gold_plan",
    "GoldPlanFilterParams": "gold_plan",
    "GoldPlanOpenAdsParams": "gold_plan",
    "GoldPlanCloseAdsParams": "gold_plan",
    "DeliveryPlanCreateParams": "marketing",
    "DeliveryPlanListParams": "marketing",
    "DeliveryPlanChanges": "marketing",
    "DeliveryPlanUpdateParams": "marketing",
    "DeliveryPlanTerminateParams": "marketing",
    "DeliveryPlanCallbackParams": "marketing",
    "ProductCouponUploadParams": "marketing",
    "ProductCouponChoice": "marketing",
    "ProductCouponPackage": "marketing",
    "ProductCouponDisplay": "marketing",
    "ProductCouponSingle": "marketing",
    "ProductCouponProgressive": "marketing",
    "ProductCouponDisplayUpdate": "marketing",
    "ProductCouponCreateParams": "marketing",
    "ProductCouponGetParams": "marketing",
    "ProductCouponUpdateParams": "marketing",
    "ProductCouponDeactivateParams": "marketing",
    "ProductCouponCallbackGetParams": "marketing",
    "ProductCouponCallbackSetParams": "marketing",
    "ProductCouponCutOut": "marketing",
    "ProductCouponCombine": "marketing",
    "ProductCouponImageTaskParams": "marketing",
    "ProductCouponImageCreateParams": "marketing",
    "ProductStockDayPeriod": "marketing",
    "ProductStockWeekly": "marketing",
    "ProductStockInterval": "marketing",
    "ProductStockPeriod": "marketing",
    "ProductStockNormal": "marketing",
    "ProductStockDiscount": "marketing",
    "ProductStockExchange": "marketing",
    "ProductStockSingleRule": "marketing",
    "ProductStockSendRule": "marketing",
    "ProductStockStoreDisplay": "marketing",
    "ProductStockUsage": "marketing",
    "ProductStockMiniProgram": "marketing",
    "ProductStockOfficialAccount": "marketing",
    "ProductStockDisplay": "marketing",
    "ProductStockNotify": "marketing",
    "ProductStockStore": "marketing",
    "ProductStockBundleRule": "marketing",
    "ProductStockConfig": "marketing",
    "ProductStockCreateParams": "marketing",
    "ProductStockUpdateParams": "marketing",
    "ProductStockStoresParams": "marketing",
    "ProductStockBudgetParams": "marketing",
    "ProductStockBundleConfig": "marketing",
    "ProductStockBundleCreateParams": "marketing",
    "ProductStockBundleUpdateParams": "marketing",
    "ProductStockBundleStoresParams": "marketing",
    "ProductStockBundleBudgetParams": "marketing",
    "ProductStockListParams": "marketing",
    "ProductStockGetParams": "marketing",
    "ProductStockDeactivateParams": "marketing",
    "ProductStockStoreListParams": "marketing",
    "ProductStockUploadCodesParams": "marketing",
    "ProductUserTags": "marketing",
    "ProductUserPayment": "marketing",
    "ProductUserScorePayment": "marketing",
    "ProductUserPreSendParams": "marketing",
    "ProductUserSendParams": "marketing",
    "ProductUserGetParams": "marketing",
    "ProductUserConfirmParams": "marketing",
    "ProductUserUseParams": "marketing",
    "ProductUserListParams": "marketing",
    "ProductUserDeactivateParams": "marketing",
    "ProductUserReturnParams": "marketing",
    "ProductUserBundleSendParams": "marketing",
    "ProductUserBundlePreSendParams": "marketing",
    "ProductUserBundleDeactivateParams": "marketing",
    "PayScoreOrderPayment": "pay_score",
    "PayScoreOrderDiscount": "pay_score",
    "PayScoreOrderTimeRange": "pay_score",
    "PayScoreOrderLocation": "pay_score",
    "PayScoreOrderRisk": "pay_score",
    "PayScoreOrderDevice": "pay_score",
    "PayScoreOrderCreateParams": "pay_score",
    "PayScoreOrderGetParams": "pay_score",
    "PayScoreOrderCancelParams": "pay_score",
    "PayScoreOrderFinalDiscount": "pay_score",
    "PayScoreOrderActualTimeRange": "pay_score",
    "PayScoreOrderEndLocation": "pay_score",
    "PayScoreOrderCompleteParams": "pay_score",
    "PayScoreOrderAdjustmentDiscount": "pay_score",
    "PayScoreOrderModifyParams": "pay_score",
    "PayScoreOrderSyncDetail": "pay_score",
    "PayScoreOrderSyncParams": "pay_score",
    "PayScoreOrderPartnerPayment": "pay_score",
    "PayScoreOrderPartnerTimeRange": "pay_score",
    "PartnerPayScoreOrderCreateParams": "pay_score",
    "PartnerPayScoreOrderGetParams": "pay_score",
    "PartnerPayScoreOrderCancelParams": "pay_score",
    "PartnerPayScoreOrderCompleteParams": "pay_score",
    "PartnerPayScoreOrderModifyParams": "pay_score",
    "PartnerPayScoreOrderSyncParams": "pay_score",
    "MobilePlusSignPlate": "mobile_plus",
    "MobilePlusPresignParams": "mobile_plus",
    "PartnerMobilePlusPresignParams": "mobile_plus",
    "MobilePlusContractGetParams": "mobile_plus",
    "MobilePlusContractGetByOutContractNoParams": "mobile_plus",
    "MobilePlusTerminateParams": "mobile_plus",
    "PartnerMobilePlusTerminateParams": "mobile_plus",
    "MobilePlusTrip": "mobile_plus",
    "MobilePlusScene": "mobile_plus",
    "MobilePlusOrderCreateParams": "mobile_plus",
    "PartnerMobilePlusOrderCreateParams": "mobile_plus",
    "MobilePlusOrderGetParams": "mobile_plus",
    "PartnerMobilePlusOrderGetParams": "mobile_plus",
    "ParkingEntryCreateParams": "vehicle",
    "PartnerParkingEntryCreateParams": "vehicle",
    "ParkingServiceFindParams": "vehicle",
    "PartnerParkingServiceFindParams": "vehicle",
    "ParkingOrderGetParams": "vehicle",
    "PartnerParkingOrderGetParams": "vehicle",
    "ParkingChargeAmount": "vehicle",
    "ParkingChargeInfo": "vehicle",
    "ParkingOrderCreateParams": "vehicle",
    "PartnerParkingOrderCreateParams": "vehicle",
    "ParkingReminderInterval": "parking",
    "ParkingReminderSegment": "parking",
    "ParkingReminderPerEntry": "parking",
    "ParkingReminderChargingRule": "parking",
    "ParkingReminderLot": "parking",
    "ParkingReminderFeeItem": "parking",
    "ParkingReminderCreateParams": "parking",
    "ParkingReminderGetParams": "parking",
    "ParkingReminderListParams": "parking",
    "ParkingReminderWithdrawParams": "parking",
    "ParkingReminderEntryParams": "parking",
    "ParkingReminderExitParams": "parking",
    "ParkingReminderPaymentParams": "parking",
    "ParkingReminderExtPaymentParams": "parking",
    "ParkingReminderLotGetParams": "parking",
    "ParkingReminderFeeParams": "parking",
    "PayScoreRefundCreateParams": "refund",
    "PartnerPayScoreRefundRequestAmount": "refund",
    "PartnerPayScoreRefundCreateParams": "refund",
    "PayScoreRefundGoods": "refund",
    "MedicalIdentity": "med_ins",
    "MedicalCashAdd": "med_ins",
    "MedicalCashReduce": "med_ins",
    "MedicalOrderCreateParams": "med_ins",
    "PartnerMedicalOrderCreateParams": "med_ins",
    "MedicalOrderGetParams": "med_ins",
    "PartnerMedicalOrderGetParams": "med_ins",
    "MedicalRefundNotifyParams": "med_ins",
    "PartnerMedicalRefundNotifyParams": "med_ins",
    "InvoiceIssueBuyer": "new_tax_control_fapiao",
    "InvoiceIssueTransaction": "new_tax_control_fapiao",
    "InvoiceIssueRealEstateLeasing": "new_tax_control_fapiao",
    "InvoiceIssueRefinedOil": "new_tax_control_fapiao",
    "InvoiceIssuePassenger": "new_tax_control_fapiao",
    "InvoiceIssueGeneralItem": "new_tax_control_fapiao",
    "InvoiceIssueRealEstateLeasingItem": "new_tax_control_fapiao",
    "InvoiceIssueRefinedOilItem": "new_tax_control_fapiao",
    "InvoiceIssuePassengerTransportItem": "new_tax_control_fapiao",
    "InvoiceIssueGeneralInformation": "new_tax_control_fapiao",
    "InvoiceIssueGeneralParams": "new_tax_control_fapiao",
    "InvoiceIssueRealEstateLeasingInformation": "new_tax_control_fapiao",
    "InvoiceIssueRealEstateLeasingParams": "new_tax_control_fapiao",
    "InvoiceIssueRefinedOilInformation": "new_tax_control_fapiao",
    "InvoiceIssueRefinedOilParams": "new_tax_control_fapiao",
    "InvoiceIssuePassengerTransportInformation": "new_tax_control_fapiao",
    "InvoiceIssuePassengerTransportParams": "new_tax_control_fapiao",
    "InvoiceInviteUrlParams": "new_tax_control_fapiao",
    "InvoiceInvitedListParams": "new_tax_control_fapiao",
    "InvoiceMerchantStatusParams": "new_tax_control_fapiao",
    "InvoiceCustomCell": "new_tax_control_fapiao",
    "InvoiceTemplateInformation": "new_tax_control_fapiao",
    "InvoiceTemplateCreateParams": "new_tax_control_fapiao",
    "InvoiceConfigureParams": "new_tax_control_fapiao",
    "InvoiceTitleUrlParams": "new_tax_control_fapiao",
    "InvoiceTitleGetParams": "new_tax_control_fapiao",
    "InvoiceReverseItem": "new_tax_control_fapiao",
    "InvoiceReverseParams": "new_tax_control_fapiao",
    "InvoiceApplicationGetParams": "new_tax_control_fapiao",
    "InvoiceFilesGetParams": "new_tax_control_fapiao",
    "InvoiceFileUploadParams": "new_tax_control_fapiao",
    "InvoiceInsertSeller": "new_tax_control_fapiao",
    "InvoiceInsertExtra": "new_tax_control_fapiao",
    "InvoiceInsertItem": "new_tax_control_fapiao",
    "InvoiceInsertCard": "new_tax_control_fapiao",
    "InvoiceInsertParams": "new_tax_control_fapiao",
    "PayGiftTime": "marketing",
    "PayGiftDayTime": "marketing",
    "PayGiftPeriods": "marketing",
    "PayGiftBase": "marketing",
    "PayGiftAward": "marketing",
    "PayGiftRule": "marketing",
    "PayGiftAdvanced": "marketing",
    "PayGiftCreateParams": "marketing",
    "PayGiftGetParams": "marketing",
    "PayGiftListParams": "marketing",
    "PayGiftMembersParams": "marketing",
    "PayGiftAddParams": "marketing",
    "PayGiftRemoveParams": "marketing",
    "LegacyViolationCallbackParams": "merchant_risk_manage",
    "LegacyCancellationCreateParams": "ecommerce",
    "LegacyCancellationForm": "ecommerce",
    "LegacyCancellationGetParams": "ecommerce",
    "LegacyCancellationUploadParams": "ecommerce",
    "LegacyCancellationWithdrawalCreateParams": "mch_operate",
    "LegacyCancellationPayee": "mch_operate",
    "LegacyCancellationBank": "mch_operate",
    "LegacyCancellationIdentity": "mch_operate",
    "LegacyCancellationProofs": "mch_operate",
    "LegacyCancellationProof": "mch_operate",
    "LegacyCancellationWithdrawalGetParams": "mch_operate",
    "LegacyCancellationAdditional": "mch_operate",
    "OpeningApplicationCreateParams": "apply4subject",
    "OpeningContact": "apply4subject",
    "OpeningSubject": "apply4subject",
    "OpeningLicence": "apply4subject",
    "OpeningCertificate": "apply4subject",
    "OpeningMicro": "apply4subject",
    "OpeningIndustry": "apply4subject",
    "OpeningFinance": "apply4subject",
    "OpeningIdentification": "apply4subject",
    "OpeningAddition": "apply4subject",
    "OpeningBeneficiary": "apply4subject",
    "OpeningApplicationGetParams": "apply4subject",
    "OpeningApplicationCancelParams": "apply4subject",
    "OpeningConfirmationStateParams": "apply4subject",
    "TransactionGetByOutTradeNoParams": "pay",
    "TransactionGetByTransactionIdParams": "pay",
    "RefundCreateByOutTradeNoParams": "refund",
    "RefundCreateByTransactionIdParams": "refund",
    "PartnerTransactionGetByOutTradeNoParams": "pay",
    "PartnerTransactionGetByTransactionIdParams": "pay",
    "PartnerRefundCreateByOutTradeNoParams": "refund",
    "PartnerRefundCreateByTransactionIdParams": "refund",
    "ProfitSharingReturnCreateByOrderIdParams": "profit_sharing",
    "ProfitSharingReturnCreateByOutOrderNoParams": "profit_sharing",
    "PartnerProfitSharingReturnCreateByOrderIdParams": "profit_sharing",
    "PartnerProfitSharingReturnCreateByOutOrderNoParams": "profit_sharing",
    "TransferGetByOutBillNoParams": "fund_app",
    "TransferGetByTransferBillNoParams": "fund_app",
    "TransferCreateAuthorizedByAuthorizationIdParams": "fund_app",
    "TransferCreateAuthorizedByOutAuthorizationNoParams": "fund_app",
    "TransferReceiptByOutBillNoParams": "fund_app",
    "TransferReceiptByTransferBillNoParams": "fund_app",
    "SubApplicationGetByApplymentIdParams": "applyment4sub",
    "SubApplicationGetByBusinessCodeParams": "applyment4sub",
    "ComplaintUpdateRefundProgressByLaunchRefundDayParams": "merchant_service",
    "ComplaintUpdateRefundProgressByRejectReasonParams": "merchant_service",
    "EcommerceApplicationGetByOutRequestNoParams": "ecommerce",
    "EcommerceApplicationGetByApplymentIdParams": "ecommerce",
    "EcommerceApplicationRevokeByOutRequestNoParams": "ecommerce",
    "EcommerceApplicationRevokeByApplymentIdParams": "ecommerce",
    "EcommerceCancellationGetByOutRequestNoParams": "ecommerce",
    "EcommerceCancellationGetByApplymentIdParams": "ecommerce",
    "EcommerceSubjectChangeGetByMerchantCodeParams": "mch_alter_apply",
    "EcommerceSubjectChangeGetByApplyIdParams": "mch_alter_apply",
    "EcommerceSharingReturnCreateByOrderIdParams": "ecommerce",
    "EcommerceSharingReturnCreateByOutOrderNoParams": "ecommerce",
    "EcommerceSharingReturnGetByOrderIdParams": "ecommerce",
    "EcommerceSharingReturnGetByOutOrderNoParams": "ecommerce",
    "EcommerceRefundCreateByOutTradeNoParams": "ecommerce",
    "EcommerceRefundCreateByTransactionIdParams": "ecommerce",
    "EcommerceRefundGetByRefundIdParams": "ecommerce",
    "EcommerceRefundGetByOutRefundNoParams": "ecommerce",
    "EcommerceWithdrawalSubMerchantGetByOutRequestNoParams": "ecommerce",
    "EcommerceWithdrawalSubMerchantGetByWithdrawIdParams": "ecommerce",
    "EcommerceWithdrawalGetByOutRequestNoParams": "merchant",
    "EcommerceWithdrawalGetByWithdrawIdParams": "merchant",
    "FavorCouponListByAvailableMchidParams": "marketing",
    "FavorCouponListByCreatorMchidParams": "marketing",
    "BrandApplicationGetByBusinessCodeParams": "brand",
    "BrandApplicationGetByApplymentIdParams": "brand",
    "BrandApplicationCancelByApplymentIdParams": "brand",
    "BrandApplicationCancelByBusinessCodeParams": "brand",
    "BrandCardPublishByApplymentIdParams": "brand",
    "BrandCardPublishByBusinessCodeParams": "brand",
    "BrandCardLookupByApplymentIdParams": "brand",
    "BrandCardLookupByBusinessCodeParams": "brand",
    "BrandSharingReturnCreateByOrderIdParams": "brand",
    "BrandSharingReturnCreateByOutOrderNoParams": "brand",
    "BrandSharingReturnGetByOrderIdParams": "brand",
    "BrandSharingReturnGetByOutOrderNoParams": "brand",
    "ProductCouponImageCreateByCombineImageParams": "marketing",
    "ProductCouponImageCreateByCutOutParams": "marketing",
    "ProductUserUseByAssociatedOrderInfoParams": "marketing",
    "ProductUserUseByAssociatedPayScoreOrderInfoParams": "marketing",
    "PayScoreOrderGetByOutOrderNoParams": "pay_score",
    "PayScoreOrderGetByQueryIdParams": "pay_score",
    "PartnerPayScoreOrderGetByOutOrderNoParams": "pay_score",
    "PartnerPayScoreOrderGetByQueryIdParams": "pay_score",
    "PartnerMobilePlusPresignByOpenidParams": "mobile_plus",
    "PartnerMobilePlusPresignBySubOpenidParams": "mobile_plus",
    "MedicalOrderGetByMixTradeNoParams": "med_ins",
    "MedicalOrderGetByOutTradeNoParams": "med_ins",
    "PartnerMedicalOrderCreateByOpenidParams": "med_ins",
    "PartnerMedicalOrderCreateBySubOpenidParams": "med_ins",
    "PartnerMedicalOrderGetByMixTradeNoParams": "med_ins",
    "PartnerMedicalOrderGetByOutTradeNoParams": "med_ins",
    "LegacyCancellationWithdrawalGetByOutRequestNoParams": "mch_operate",
    "LegacyCancellationWithdrawalGetByApplymentIdParams": "mch_operate",
    "LegacyBatchGetByBatchIdParams": "transfer",
    "LegacyBatchGetByOutBatchNoParams": "transfer",
    "LegacyBatchDetailByBatchIdParams": "transfer",
    "LegacyBatchDetailByOutBatchNoParams": "transfer",
}
if not TYPE_CHECKING:
    __all__ = list(_GROUPS)


def __dir__() -> list[str]:
    """List public models without importing any product."""
    return sorted(set(globals()).union(_GROUPS))


if TYPE_CHECKING:
    from ._requests_apply4sub import (
        SubSettlementGetApplicationParams as SubSettlementGetApplicationParams,
    )
    from ._requests_apply4sub import SubSettlementGetParams as SubSettlementGetParams
    from ._requests_apply4sub import (
        SubSettlementModifyParams as SubSettlementModifyParams,
    )
    from ._requests_apply4subject import OpeningAddition as OpeningAddition
    from ._requests_apply4subject import (
        OpeningApplicationCancelParams as OpeningApplicationCancelParams,
    )
    from ._requests_apply4subject import (
        OpeningApplicationCreateParams as OpeningApplicationCreateParams,
    )
    from ._requests_apply4subject import (
        OpeningApplicationGetParams as OpeningApplicationGetParams,
    )
    from ._requests_apply4subject import OpeningBeneficiary as OpeningBeneficiary
    from ._requests_apply4subject import OpeningCertificate as OpeningCertificate
    from ._requests_apply4subject import (
        OpeningConfirmationStateParams as OpeningConfirmationStateParams,
    )
    from ._requests_apply4subject import OpeningContact as OpeningContact
    from ._requests_apply4subject import OpeningFinance as OpeningFinance
    from ._requests_apply4subject import OpeningIdentification as OpeningIdentification
    from ._requests_apply4subject import OpeningIndustry as OpeningIndustry
    from ._requests_apply4subject import OpeningLicence as OpeningLicence
    from ._requests_apply4subject import OpeningMicro as OpeningMicro
    from ._requests_apply4subject import OpeningSubject as OpeningSubject
    from ._requests_applyment4sub import (
        SubApplicationAddition as SubApplicationAddition,
    )
    from ._requests_applyment4sub import SubApplicationApp as SubApplicationApp
    from ._requests_applyment4sub import (
        SubApplicationBankAccount as SubApplicationBankAccount,
    )
    from ._requests_applyment4sub import (
        SubApplicationBeneficialOwner as SubApplicationBeneficialOwner,
    )
    from ._requests_applyment4sub import (
        SubApplicationBusiness as SubApplicationBusiness,
    )
    from ._requests_applyment4sub import (
        SubApplicationBusinessLicense as SubApplicationBusinessLicense,
    )
    from ._requests_applyment4sub import (
        SubApplicationCertificate as SubApplicationCertificate,
    )
    from ._requests_applyment4sub import SubApplicationContact as SubApplicationContact
    from ._requests_applyment4sub import (
        SubApplicationCreateParams as SubApplicationCreateParams,
    )
    from ._requests_applyment4sub import (
        SubApplicationFinanceInstitution as SubApplicationFinanceInstitution,
    )
    from ._requests_applyment4sub import (
        SubApplicationGetByApplymentIdParams as SubApplicationGetByApplymentIdParams,
    )
    from ._requests_applyment4sub import (
        SubApplicationGetByBusinessCodeParams as SubApplicationGetByBusinessCodeParams,
    )
    from ._requests_applyment4sub import (
        SubApplicationGetParams as SubApplicationGetParams,
    )
    from ._requests_applyment4sub import SubApplicationIdCard as SubApplicationIdCard
    from ._requests_applyment4sub import (
        SubApplicationIdDocument as SubApplicationIdDocument,
    )
    from ._requests_applyment4sub import (
        SubApplicationIdentity as SubApplicationIdentity,
    )
    from ._requests_applyment4sub import (
        SubApplicationMiniProgram as SubApplicationMiniProgram,
    )
    from ._requests_applyment4sub import SubApplicationMp as SubApplicationMp
    from ._requests_applyment4sub import SubApplicationSales as SubApplicationSales
    from ._requests_applyment4sub import (
        SubApplicationSettlement as SubApplicationSettlement,
    )
    from ._requests_applyment4sub import SubApplicationStore as SubApplicationStore
    from ._requests_applyment4sub import SubApplicationSubject as SubApplicationSubject
    from ._requests_applyment4sub import SubApplicationWeb as SubApplicationWeb
    from ._requests_applyment4sub import SubApplicationWeWork as SubApplicationWeWork
    from ._requests_bill import FundFlowBillParams as FundFlowBillParams
    from ._requests_bill import PartnerTradeBillParams as PartnerTradeBillParams
    from ._requests_bill import (
        SubMerchantFundFlowBillParams as SubMerchantFundFlowBillParams,
    )
    from ._requests_bill import TradeBillParams as TradeBillParams
    from ._requests_brand import BrandApplicationAdmin as BrandApplicationAdmin
    from ._requests_brand import BrandApplicationBasics as BrandApplicationBasics
    from ._requests_brand import (
        BrandApplicationCancelByApplymentIdParams as BrandApplicationCancelByApplymentIdParams,
    )
    from ._requests_brand import (
        BrandApplicationCancelByBusinessCodeParams as BrandApplicationCancelByBusinessCodeParams,
    )
    from ._requests_brand import (
        BrandApplicationCancelParams as BrandApplicationCancelParams,
    )
    from ._requests_brand import (
        BrandApplicationCertificate as BrandApplicationCertificate,
    )
    from ._requests_brand import (
        BrandApplicationCreateParams as BrandApplicationCreateParams,
    )
    from ._requests_brand import (
        BrandApplicationGetByApplymentIdParams as BrandApplicationGetByApplymentIdParams,
    )
    from ._requests_brand import (
        BrandApplicationGetByBusinessCodeParams as BrandApplicationGetByBusinessCodeParams,
    )
    from ._requests_brand import BrandApplicationGetParams as BrandApplicationGetParams
    from ._requests_brand import BrandApplicationSubject as BrandApplicationSubject
    from ._requests_brand import BrandApplicationTrademark as BrandApplicationTrademark
    from ._requests_brand import BrandCardCreateParams as BrandCardCreateParams
    from ._requests_brand import BrandCardCustomerService as BrandCardCustomerService
    from ._requests_brand import BrandCardLinkCreateParams as BrandCardLinkCreateParams
    from ._requests_brand import BrandCardLinkGetParams as BrandCardLinkGetParams
    from ._requests_brand import BrandCardLinkListParams as BrandCardLinkListParams
    from ._requests_brand import BrandCardLinkUnbindParams as BrandCardLinkUnbindParams
    from ._requests_brand import (
        BrandCardLookupByApplymentIdParams as BrandCardLookupByApplymentIdParams,
    )
    from ._requests_brand import (
        BrandCardLookupByBusinessCodeParams as BrandCardLookupByBusinessCodeParams,
    )
    from ._requests_brand import BrandCardLookupParams as BrandCardLookupParams
    from ._requests_brand import BrandCardMiniProgram as BrandCardMiniProgram
    from ._requests_brand import (
        BrandCardPublishByApplymentIdParams as BrandCardPublishByApplymentIdParams,
    )
    from ._requests_brand import (
        BrandCardPublishByBusinessCodeParams as BrandCardPublishByBusinessCodeParams,
    )
    from ._requests_brand import BrandCardPublishParams as BrandCardPublishParams
    from ._requests_brand import BrandCardService as BrandCardService
    from ._requests_brand import (
        BrandMemberCardCreateParams as BrandMemberCardCreateParams,
    )
    from ._requests_brand import BrandMemberCardListParams as BrandMemberCardListParams
    from ._requests_brand import BrandMemberCardParams as BrandMemberCardParams
    from ._requests_brand import (
        BrandMemberCardUpdateParams as BrandMemberCardUpdateParams,
    )
    from ._requests_brand import BrandMemberChoice as BrandMemberChoice
    from ._requests_brand import BrandMemberCustomField as BrandMemberCustomField
    from ._requests_brand import (
        BrandMemberDiscountActivityCreateParams as BrandMemberDiscountActivityCreateParams,
    )
    from ._requests_brand import (
        BrandMemberExchangeConfirmParams as BrandMemberExchangeConfirmParams,
    )
    from ._requests_brand import (
        BrandMemberFeedCreateParams as BrandMemberFeedCreateParams,
    )
    from ._requests_brand import BrandMemberForm as BrandMemberForm
    from ._requests_brand import BrandMemberGiftRule as BrandMemberGiftRule
    from ._requests_brand import BrandMemberGiftStock as BrandMemberGiftStock
    from ._requests_brand import BrandMemberJump as BrandMemberJump
    from ._requests_brand import (
        BrandMemberMultiCouponRule as BrandMemberMultiCouponRule,
    )
    from ._requests_brand import BrandMemberPersonalField as BrandMemberPersonalField
    from ._requests_brand import BrandMemberPersonalInfo as BrandMemberPersonalInfo
    from ._requests_brand import (
        BrandMemberPointsSyncParams as BrandMemberPointsSyncParams,
    )
    from ._requests_brand import (
        BrandMemberPreAuthTokenParams as BrandMemberPreAuthTokenParams,
    )
    from ._requests_brand import BrandMemberPurchaseJump as BrandMemberPurchaseJump
    from ._requests_brand import (
        BrandMemberSingleCouponRule as BrandMemberSingleCouponRule,
    )
    from ._requests_brand import (
        BrandMemberUserCardConfirmParams as BrandMemberUserCardConfirmParams,
    )
    from ._requests_brand import (
        BrandMemberUserCardImportParams as BrandMemberUserCardImportParams,
    )
    from ._requests_brand import (
        BrandMemberUserCardInvalidateParams as BrandMemberUserCardInvalidateParams,
    )
    from ._requests_brand import (
        BrandMemberUserCardListParams as BrandMemberUserCardListParams,
    )
    from ._requests_brand import BrandMemberUserCardParams as BrandMemberUserCardParams
    from ._requests_brand import (
        BrandMemberUserCardUpdateParams as BrandMemberUserCardUpdateParams,
    )
    from ._requests_brand import BrandMemberValidity as BrandMemberValidity
    from ._requests_brand import BrandSharingAllocation as BrandSharingAllocation
    from ._requests_brand import BrandSharingCreateParams as BrandSharingCreateParams
    from ._requests_brand import BrandSharingGetParams as BrandSharingGetParams
    from ._requests_brand import BrandSharingRatioParams as BrandSharingRatioParams
    from ._requests_brand import (
        BrandSharingReceiverAddParams as BrandSharingReceiverAddParams,
    )
    from ._requests_brand import (
        BrandSharingReceiverDeleteParams as BrandSharingReceiverDeleteParams,
    )
    from ._requests_brand import (
        BrandSharingRemainingParams as BrandSharingRemainingParams,
    )
    from ._requests_brand import (
        BrandSharingReturnCreateByOrderIdParams as BrandSharingReturnCreateByOrderIdParams,
    )
    from ._requests_brand import (
        BrandSharingReturnCreateByOutOrderNoParams as BrandSharingReturnCreateByOutOrderNoParams,
    )
    from ._requests_brand import (
        BrandSharingReturnCreateParams as BrandSharingReturnCreateParams,
    )
    from ._requests_brand import (
        BrandSharingReturnGetByOrderIdParams as BrandSharingReturnGetByOrderIdParams,
    )
    from ._requests_brand import (
        BrandSharingReturnGetByOutOrderNoParams as BrandSharingReturnGetByOutOrderNoParams,
    )
    from ._requests_brand import (
        BrandSharingReturnGetParams as BrandSharingReturnGetParams,
    )
    from ._requests_brand import (
        BrandSharingUnfreezeParams as BrandSharingUnfreezeParams,
    )
    from ._requests_brand import BrandStoreAddress as BrandStoreAddress
    from ._requests_brand import BrandStoreBasics as BrandStoreBasics
    from ._requests_brand import BrandStoreBusiness as BrandStoreBusiness
    from ._requests_brand import BrandStoreCreateParams as BrandStoreCreateParams
    from ._requests_brand import BrandStoreListParams as BrandStoreListParams
    from ._requests_brand import BrandStoreParams as BrandStoreParams
    from ._requests_brand import BrandStoreUpdateParams as BrandStoreUpdateParams
    from ._requests_brand_basic import BrandAuthorityParams as BrandAuthorityParams
    from ._requests_business_circle import (
        BusinessCircleGetAuthorizationParams as BusinessCircleGetAuthorizationParams,
    )
    from ._requests_business_circle import (
        BusinessCircleGetPointsStatusParams as BusinessCircleGetPointsStatusParams,
    )
    from ._requests_business_circle import (
        BusinessCircleNotifyPointsParams as BusinessCircleNotifyPointsParams,
    )
    from ._requests_business_circle import (
        BusinessCircleSyncParkingParams as BusinessCircleSyncParkingParams,
    )
    from ._requests_business_circle import (
        PartnerBusinessCircleGetAuthorizationParams as PartnerBusinessCircleGetAuthorizationParams,
    )
    from ._requests_business_circle import (
        PartnerBusinessCircleGetPointsStatusParams as PartnerBusinessCircleGetPointsStatusParams,
    )
    from ._requests_business_circle import (
        PartnerBusinessCircleNotifyPointsParams as PartnerBusinessCircleNotifyPointsParams,
    )
    from ._requests_business_circle import (
        PartnerBusinessCircleSyncParkingParams as PartnerBusinessCircleSyncParkingParams,
    )
    from ._requests_capital import BankBranchListParams as BankBranchListParams
    from ._requests_capital import BankListParams as BankListParams
    from ._requests_certificates import CertificateListParams as CertificateListParams
    from ._requests_combine_transactions import (
        CombineAppPrepayParams as CombineAppPrepayParams,
    )
    from ._requests_combine_transactions import CombineCloseOrder as CombineCloseOrder
    from ._requests_combine_transactions import (
        CombineH5PrepayParams as CombineH5PrepayParams,
    )
    from ._requests_combine_transactions import CombineH5Scene as CombineH5Scene
    from ._requests_combine_transactions import (
        CombineJsapiPrepayParams as CombineJsapiPrepayParams,
    )
    from ._requests_combine_transactions import (
        CombineNativePrepayParams as CombineNativePrepayParams,
    )
    from ._requests_combine_transactions import CombineScene as CombineScene
    from ._requests_combine_transactions import CombineSubOrder as CombineSubOrder
    from ._requests_combine_transactions import (
        CombineTransactionCloseParams as CombineTransactionCloseParams,
    )
    from ._requests_combine_transactions import (
        CombineTransactionGetParams as CombineTransactionGetParams,
    )
    from ._requests_combine_transactions import (
        EcommerceCombineAppPrepayParams as EcommerceCombineAppPrepayParams,
    )
    from ._requests_combine_transactions import (
        EcommerceCombineH5PrepayParams as EcommerceCombineH5PrepayParams,
    )
    from ._requests_combine_transactions import (
        EcommerceCombineJsapiPrepayParams as EcommerceCombineJsapiPrepayParams,
    )
    from ._requests_combine_transactions import (
        EcommerceCombineNativePrepayParams as EcommerceCombineNativePrepayParams,
    )
    from ._requests_combine_transactions import (
        EcommerceCombineSubOrder as EcommerceCombineSubOrder,
    )
    from ._requests_combine_transactions import (
        PartnerCombineAppPrepayParams as PartnerCombineAppPrepayParams,
    )
    from ._requests_combine_transactions import (
        PartnerCombineCloseOrder as PartnerCombineCloseOrder,
    )
    from ._requests_combine_transactions import (
        PartnerCombineH5PrepayParams as PartnerCombineH5PrepayParams,
    )
    from ._requests_combine_transactions import (
        PartnerCombineJsapiPrepayParams as PartnerCombineJsapiPrepayParams,
    )
    from ._requests_combine_transactions import (
        PartnerCombineNativePrepayParams as PartnerCombineNativePrepayParams,
    )
    from ._requests_combine_transactions import (
        PartnerCombinePayer as PartnerCombinePayer,
    )
    from ._requests_combine_transactions import (
        PartnerCombineSubOrder as PartnerCombineSubOrder,
    )
    from ._requests_combine_transactions import (
        PartnerCombineTransactionCloseParams as PartnerCombineTransactionCloseParams,
    )
    from ._requests_compliance import (
        InactiveVerificationCreateParams as InactiveVerificationCreateParams,
    )
    from ._requests_compliance import (
        InactiveVerificationGetParams as InactiveVerificationGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationAccount as EcommerceApplicationAccount,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationBeneficialOwner as EcommerceApplicationBeneficialOwner,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationContact as EcommerceApplicationContact,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationCreateParams as EcommerceApplicationCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationFinance as EcommerceApplicationFinance,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationGetByApplymentIdParams as EcommerceApplicationGetByApplymentIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationGetByOutRequestNoParams as EcommerceApplicationGetByOutRequestNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationGetParams as EcommerceApplicationGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationIdCard as EcommerceApplicationIdCard,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationIdDocument as EcommerceApplicationIdDocument,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationLicense as EcommerceApplicationLicense,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationRevokeByApplymentIdParams as EcommerceApplicationRevokeByApplymentIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationRevokeByOutRequestNoParams as EcommerceApplicationRevokeByOutRequestNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationRevokeParams as EcommerceApplicationRevokeParams,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationSales as EcommerceApplicationSales,
    )
    from ._requests_ecommerce import (
        EcommerceApplicationSettlement as EcommerceApplicationSettlement,
    )
    from ._requests_ecommerce import (
        EcommerceBalanceSubMerchantDayEndParams as EcommerceBalanceSubMerchantDayEndParams,
    )
    from ._requests_ecommerce import (
        EcommerceBalanceSubMerchantGetParams as EcommerceBalanceSubMerchantGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationBankAccount as EcommerceCancellationBankAccount,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationCreateParams as EcommerceCancellationCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationGetByApplymentIdParams as EcommerceCancellationGetByApplymentIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationGetByOutRequestNoParams as EcommerceCancellationGetByOutRequestNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationGetParams as EcommerceCancellationGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationIdentity as EcommerceCancellationIdentity,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationPayee as EcommerceCancellationPayee,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationProof as EcommerceCancellationProof,
    )
    from ._requests_ecommerce import (
        EcommerceCancellationValidateParams as EcommerceCancellationValidateParams,
    )
    from ._requests_ecommerce import (
        EcommerceFundFlowBillParams as EcommerceFundFlowBillParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundAbnormalParams as EcommerceRefundAbnormalParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundAdvanceParams as EcommerceRefundAdvanceParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundCreateByOutTradeNoParams as EcommerceRefundCreateByOutTradeNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundCreateByTransactionIdParams as EcommerceRefundCreateByTransactionIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundCreateParams as EcommerceRefundCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundGetByOutRefundNoParams as EcommerceRefundGetByOutRefundNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundGetByRefundIdParams as EcommerceRefundGetByRefundIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundGetParams as EcommerceRefundGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceRefundRequestAmount as EcommerceRefundRequestAmount,
    )
    from ._requests_ecommerce import (
        EcommerceSharingAllocation as EcommerceSharingAllocation,
    )
    from ._requests_ecommerce import (
        EcommerceSharingCreateParams as EcommerceSharingCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingGetParams as EcommerceSharingGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReceiverAddParams as EcommerceSharingReceiverAddParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReceiverDeleteParams as EcommerceSharingReceiverDeleteParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingRemainingParams as EcommerceSharingRemainingParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnCreateByOrderIdParams as EcommerceSharingReturnCreateByOrderIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnCreateByOutOrderNoParams as EcommerceSharingReturnCreateByOutOrderNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnCreateParams as EcommerceSharingReturnCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnGetByOrderIdParams as EcommerceSharingReturnGetByOrderIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnGetByOutOrderNoParams as EcommerceSharingReturnGetByOutOrderNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingReturnGetParams as EcommerceSharingReturnGetParams,
    )
    from ._requests_ecommerce import (
        EcommerceSharingUnfreezeParams as EcommerceSharingUnfreezeParams,
    )
    from ._requests_ecommerce import (
        EcommerceSubjectListParams as EcommerceSubjectListParams,
    )
    from ._requests_ecommerce import (
        EcommerceSubsidyCancelParams as EcommerceSubsidyCancelParams,
    )
    from ._requests_ecommerce import (
        EcommerceSubsidyCreateParams as EcommerceSubsidyCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceSubsidyReturnParams as EcommerceSubsidyReturnParams,
    )
    from ._requests_ecommerce import (
        EcommerceWithdrawalSubMerchantCreateParams as EcommerceWithdrawalSubMerchantCreateParams,
    )
    from ._requests_ecommerce import (
        EcommerceWithdrawalSubMerchantGetByOutRequestNoParams as EcommerceWithdrawalSubMerchantGetByOutRequestNoParams,
    )
    from ._requests_ecommerce import (
        EcommerceWithdrawalSubMerchantGetByWithdrawIdParams as EcommerceWithdrawalSubMerchantGetByWithdrawIdParams,
    )
    from ._requests_ecommerce import (
        EcommerceWithdrawalSubMerchantGetParams as EcommerceWithdrawalSubMerchantGetParams,
    )
    from ._requests_ecommerce import (
        LegacyCancellationCreateParams as LegacyCancellationCreateParams,
    )
    from ._requests_ecommerce import LegacyCancellationForm as LegacyCancellationForm
    from ._requests_ecommerce import (
        LegacyCancellationGetParams as LegacyCancellationGetParams,
    )
    from ._requests_ecommerce import (
        LegacyCancellationUploadParams as LegacyCancellationUploadParams,
    )
    from ._requests_fund_app import (
        TransferAuthorizationCloseParams as TransferAuthorizationCloseParams,
    )
    from ._requests_fund_app import (
        TransferAuthorizationCreateParams as TransferAuthorizationCreateParams,
    )
    from ._requests_fund_app import (
        TransferAuthorizationGetParams as TransferAuthorizationGetParams,
    )
    from ._requests_fund_app import (
        TransferAuthorizationInfo as TransferAuthorizationInfo,
    )
    from ._requests_fund_app import (
        TransferAuthorizationScene as TransferAuthorizationScene,
    )
    from ._requests_fund_app import TransferCancelParams as TransferCancelParams
    from ._requests_fund_app import (
        TransferCreateAuthorizedByAuthorizationIdParams as TransferCreateAuthorizedByAuthorizationIdParams,
    )
    from ._requests_fund_app import (
        TransferCreateAuthorizedByOutAuthorizationNoParams as TransferCreateAuthorizedByOutAuthorizationNoParams,
    )
    from ._requests_fund_app import (
        TransferCreateAuthorizedParams as TransferCreateAuthorizedParams,
    )
    from ._requests_fund_app import TransferCreateParams as TransferCreateParams
    from ._requests_fund_app import (
        TransferCreateWithAuthorizationParams as TransferCreateWithAuthorizationParams,
    )
    from ._requests_fund_app import (
        TransferGetByOutBillNoParams as TransferGetByOutBillNoParams,
    )
    from ._requests_fund_app import (
        TransferGetByTransferBillNoParams as TransferGetByTransferBillNoParams,
    )
    from ._requests_fund_app import TransferGetParams as TransferGetParams
    from ._requests_fund_app import (
        TransferReceiptByOutBillNoParams as TransferReceiptByOutBillNoParams,
    )
    from ._requests_fund_app import (
        TransferReceiptByTransferBillNoParams as TransferReceiptByTransferBillNoParams,
    )
    from ._requests_fund_app import TransferReceiptParams as TransferReceiptParams
    from ._requests_fund_app import TransferReceiveStyle as TransferReceiveStyle
    from ._requests_fund_app import TransferSceneReportInfo as TransferSceneReportInfo
    from ._requests_funds_to_oversea import (
        EcommerceExchangeBillParams as EcommerceExchangeBillParams,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasCreateParams as EcommerceOverseasCreateParams,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasExpress as EcommerceOverseasExpress,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasGetParams as EcommerceOverseasGetParams,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasGoods as EcommerceOverseasGoods,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasPayee as EcommerceOverseasPayee,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasPresale as EcommerceOverseasPresale,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasRemainingParams as EcommerceOverseasRemainingParams,
    )
    from ._requests_funds_to_oversea import (
        EcommerceOverseasSeller as EcommerceOverseasSeller,
    )
    from ._requests_gold_plan import GoldPlanChangeParams as GoldPlanChangeParams
    from ._requests_gold_plan import GoldPlanCloseAdsParams as GoldPlanCloseAdsParams
    from ._requests_gold_plan import GoldPlanFilterParams as GoldPlanFilterParams
    from ._requests_gold_plan import GoldPlanOpenAdsParams as GoldPlanOpenAdsParams
    from ._requests_gold_plan import GoldPlanReceiptParams as GoldPlanReceiptParams
    from ._requests_marketing import BusiFavorAvailability as BusiFavorAvailability
    from ._requests_marketing import (
        BusiFavorCouponGetParams as BusiFavorCouponGetParams,
    )
    from ._requests_marketing import (
        BusiFavorCouponListParams as BusiFavorCouponListParams,
    )
    from ._requests_marketing import BusiFavorDateRange as BusiFavorDateRange
    from ._requests_marketing import BusiFavorDayRange as BusiFavorDayRange
    from ._requests_marketing import BusiFavorDiscount as BusiFavorDiscount
    from ._requests_marketing import BusiFavorDisplay as BusiFavorDisplay
    from ._requests_marketing import BusiFavorEntrance as BusiFavorEntrance
    from ._requests_marketing import BusiFavorExchange as BusiFavorExchange
    from ._requests_marketing import BusiFavorFinder as BusiFavorFinder
    from ._requests_marketing import BusiFavorFixed as BusiFavorFixed
    from ._requests_marketing import BusiFavorMiniProgram as BusiFavorMiniProgram
    from ._requests_marketing import BusiFavorNotifyConfig as BusiFavorNotifyConfig
    from ._requests_marketing import BusiFavorSendRule as BusiFavorSendRule
    from ._requests_marketing import (
        BusiFavorStockCreateParams as BusiFavorStockCreateParams,
    )
    from ._requests_marketing import BusiFavorUseRule as BusiFavorUseRule
    from ._requests_marketing import BusiFavorWeek as BusiFavorWeek
    from ._requests_marketing import (
        DeliveryPlanCallbackParams as DeliveryPlanCallbackParams,
    )
    from ._requests_marketing import DeliveryPlanChanges as DeliveryPlanChanges
    from ._requests_marketing import (
        DeliveryPlanCreateParams as DeliveryPlanCreateParams,
    )
    from ._requests_marketing import DeliveryPlanListParams as DeliveryPlanListParams
    from ._requests_marketing import (
        DeliveryPlanTerminateParams as DeliveryPlanTerminateParams,
    )
    from ._requests_marketing import (
        DeliveryPlanUpdateParams as DeliveryPlanUpdateParams,
    )
    from ._requests_marketing import FavorCallbackGetParams as FavorCallbackGetParams
    from ._requests_marketing import FavorCallbackSetParams as FavorCallbackSetParams
    from ._requests_marketing import FavorCouponGetParams as FavorCouponGetParams
    from ._requests_marketing import (
        FavorCouponListByAvailableMchidParams as FavorCouponListByAvailableMchidParams,
    )
    from ._requests_marketing import (
        FavorCouponListByCreatorMchidParams as FavorCouponListByCreatorMchidParams,
    )
    from ._requests_marketing import FavorCouponListParams as FavorCouponListParams
    from ._requests_marketing import FavorCouponSendParams as FavorCouponSendParams
    from ._requests_marketing import FavorCouponUseRule as FavorCouponUseRule
    from ._requests_marketing import FavorFixedNormalCoupon as FavorFixedNormalCoupon
    from ._requests_marketing import FavorFlowParams as FavorFlowParams
    from ._requests_marketing import FavorLimitCard as FavorLimitCard
    from ._requests_marketing import FavorPatternInfo as FavorPatternInfo
    from ._requests_marketing import FavorStockCreateParams as FavorStockCreateParams
    from ._requests_marketing import FavorStockListParams as FavorStockListParams
    from ._requests_marketing import FavorStockParams as FavorStockParams
    from ._requests_marketing import FavorStockScopeParams as FavorStockScopeParams
    from ._requests_marketing import FavorStockUseRule as FavorStockUseRule
    from ._requests_marketing import MarketingImageParams as MarketingImageParams
    from ._requests_marketing import MarketingPartner as MarketingPartner
    from ._requests_marketing import (
        MarketingPartnershipBuildParams as MarketingPartnershipBuildParams,
    )
    from ._requests_marketing import (
        MarketingPartnershipListParams as MarketingPartnershipListParams,
    )
    from ._requests_marketing import (
        MarketingStockAuthorization as MarketingStockAuthorization,
    )
    from ._requests_marketing import MemberCardGuide as MemberCardGuide
    from ._requests_marketing import MemberCardRightsParams as MemberCardRightsParams
    from ._requests_marketing import (
        PartnerBusiFavorStockCreateParams as PartnerBusiFavorStockCreateParams,
    )
    from ._requests_marketing import PartnerMemberCardGuide as PartnerMemberCardGuide
    from ._requests_marketing import (
        PartnerMemberCardRightsParams as PartnerMemberCardRightsParams,
    )
    from ._requests_marketing import PayGiftAddParams as PayGiftAddParams
    from ._requests_marketing import PayGiftAdvanced as PayGiftAdvanced
    from ._requests_marketing import PayGiftAward as PayGiftAward
    from ._requests_marketing import PayGiftBase as PayGiftBase
    from ._requests_marketing import PayGiftCreateParams as PayGiftCreateParams
    from ._requests_marketing import PayGiftDayTime as PayGiftDayTime
    from ._requests_marketing import PayGiftGetParams as PayGiftGetParams
    from ._requests_marketing import PayGiftListParams as PayGiftListParams
    from ._requests_marketing import PayGiftMembersParams as PayGiftMembersParams
    from ._requests_marketing import PayGiftPeriods as PayGiftPeriods
    from ._requests_marketing import PayGiftRemoveParams as PayGiftRemoveParams
    from ._requests_marketing import PayGiftRule as PayGiftRule
    from ._requests_marketing import PayGiftTime as PayGiftTime
    from ._requests_marketing import (
        ProductCouponCallbackGetParams as ProductCouponCallbackGetParams,
    )
    from ._requests_marketing import (
        ProductCouponCallbackSetParams as ProductCouponCallbackSetParams,
    )
    from ._requests_marketing import ProductCouponChoice as ProductCouponChoice
    from ._requests_marketing import ProductCouponCombine as ProductCouponCombine
    from ._requests_marketing import (
        ProductCouponCreateParams as ProductCouponCreateParams,
    )
    from ._requests_marketing import ProductCouponCutOut as ProductCouponCutOut
    from ._requests_marketing import (
        ProductCouponDeactivateParams as ProductCouponDeactivateParams,
    )
    from ._requests_marketing import ProductCouponDisplay as ProductCouponDisplay
    from ._requests_marketing import (
        ProductCouponDisplayUpdate as ProductCouponDisplayUpdate,
    )
    from ._requests_marketing import ProductCouponGetParams as ProductCouponGetParams
    from ._requests_marketing import (
        ProductCouponImageCreateByCombineImageParams as ProductCouponImageCreateByCombineImageParams,
    )
    from ._requests_marketing import (
        ProductCouponImageCreateByCutOutParams as ProductCouponImageCreateByCutOutParams,
    )
    from ._requests_marketing import (
        ProductCouponImageCreateParams as ProductCouponImageCreateParams,
    )
    from ._requests_marketing import (
        ProductCouponImageTaskParams as ProductCouponImageTaskParams,
    )
    from ._requests_marketing import ProductCouponPackage as ProductCouponPackage
    from ._requests_marketing import (
        ProductCouponProgressive as ProductCouponProgressive,
    )
    from ._requests_marketing import ProductCouponSingle as ProductCouponSingle
    from ._requests_marketing import (
        ProductCouponUpdateParams as ProductCouponUpdateParams,
    )
    from ._requests_marketing import (
        ProductCouponUploadParams as ProductCouponUploadParams,
    )
    from ._requests_marketing import (
        ProductStockBudgetParams as ProductStockBudgetParams,
    )
    from ._requests_marketing import (
        ProductStockBundleBudgetParams as ProductStockBundleBudgetParams,
    )
    from ._requests_marketing import (
        ProductStockBundleConfig as ProductStockBundleConfig,
    )
    from ._requests_marketing import (
        ProductStockBundleCreateParams as ProductStockBundleCreateParams,
    )
    from ._requests_marketing import ProductStockBundleRule as ProductStockBundleRule
    from ._requests_marketing import (
        ProductStockBundleStoresParams as ProductStockBundleStoresParams,
    )
    from ._requests_marketing import (
        ProductStockBundleUpdateParams as ProductStockBundleUpdateParams,
    )
    from ._requests_marketing import ProductStockConfig as ProductStockConfig
    from ._requests_marketing import (
        ProductStockCreateParams as ProductStockCreateParams,
    )
    from ._requests_marketing import ProductStockDayPeriod as ProductStockDayPeriod
    from ._requests_marketing import (
        ProductStockDeactivateParams as ProductStockDeactivateParams,
    )
    from ._requests_marketing import ProductStockDiscount as ProductStockDiscount
    from ._requests_marketing import ProductStockDisplay as ProductStockDisplay
    from ._requests_marketing import ProductStockExchange as ProductStockExchange
    from ._requests_marketing import ProductStockGetParams as ProductStockGetParams
    from ._requests_marketing import ProductStockInterval as ProductStockInterval
    from ._requests_marketing import ProductStockListParams as ProductStockListParams
    from ._requests_marketing import ProductStockMiniProgram as ProductStockMiniProgram
    from ._requests_marketing import ProductStockNormal as ProductStockNormal
    from ._requests_marketing import ProductStockNotify as ProductStockNotify
    from ._requests_marketing import (
        ProductStockOfficialAccount as ProductStockOfficialAccount,
    )
    from ._requests_marketing import ProductStockPeriod as ProductStockPeriod
    from ._requests_marketing import ProductStockSendRule as ProductStockSendRule
    from ._requests_marketing import ProductStockSingleRule as ProductStockSingleRule
    from ._requests_marketing import ProductStockStore as ProductStockStore
    from ._requests_marketing import (
        ProductStockStoreDisplay as ProductStockStoreDisplay,
    )
    from ._requests_marketing import (
        ProductStockStoreListParams as ProductStockStoreListParams,
    )
    from ._requests_marketing import (
        ProductStockStoresParams as ProductStockStoresParams,
    )
    from ._requests_marketing import (
        ProductStockUpdateParams as ProductStockUpdateParams,
    )
    from ._requests_marketing import (
        ProductStockUploadCodesParams as ProductStockUploadCodesParams,
    )
    from ._requests_marketing import ProductStockUsage as ProductStockUsage
    from ._requests_marketing import ProductStockWeekly as ProductStockWeekly
    from ._requests_marketing import (
        ProductUserBundleDeactivateParams as ProductUserBundleDeactivateParams,
    )
    from ._requests_marketing import (
        ProductUserBundlePreSendParams as ProductUserBundlePreSendParams,
    )
    from ._requests_marketing import (
        ProductUserBundleSendParams as ProductUserBundleSendParams,
    )
    from ._requests_marketing import (
        ProductUserConfirmParams as ProductUserConfirmParams,
    )
    from ._requests_marketing import (
        ProductUserDeactivateParams as ProductUserDeactivateParams,
    )
    from ._requests_marketing import ProductUserGetParams as ProductUserGetParams
    from ._requests_marketing import ProductUserListParams as ProductUserListParams
    from ._requests_marketing import ProductUserPayment as ProductUserPayment
    from ._requests_marketing import (
        ProductUserPreSendParams as ProductUserPreSendParams,
    )
    from ._requests_marketing import ProductUserReturnParams as ProductUserReturnParams
    from ._requests_marketing import ProductUserScorePayment as ProductUserScorePayment
    from ._requests_marketing import ProductUserSendParams as ProductUserSendParams
    from ._requests_marketing import ProductUserTags as ProductUserTags
    from ._requests_marketing import (
        ProductUserUseByAssociatedOrderInfoParams as ProductUserUseByAssociatedOrderInfoParams,
    )
    from ._requests_marketing import (
        ProductUserUseByAssociatedPayScoreOrderInfoParams as ProductUserUseByAssociatedPayScoreOrderInfoParams,
    )
    from ._requests_marketing import ProductUserUseParams as ProductUserUseParams
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeAddition as EcommerceSubjectChangeAddition,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeCertificate as EcommerceSubjectChangeCertificate,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeCreateParams as EcommerceSubjectChangeCreateParams,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeFinance as EcommerceSubjectChangeFinance,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeGetByApplyIdParams as EcommerceSubjectChangeGetByApplyIdParams,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeGetByMerchantCodeParams as EcommerceSubjectChangeGetByMerchantCodeParams,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeGetParams as EcommerceSubjectChangeGetParams,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeLegalPerson as EcommerceSubjectChangeLegalPerson,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeLicense as EcommerceSubjectChangeLicense,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeOwner as EcommerceSubjectChangeOwner,
    )
    from ._requests_mch_alter_apply import (
        EcommerceSubjectChangeRevokeParams as EcommerceSubjectChangeRevokeParams,
    )
    from ._requests_mch_operate import (
        LegacyCancellationAdditional as LegacyCancellationAdditional,
    )
    from ._requests_mch_operate import LegacyCancellationBank as LegacyCancellationBank
    from ._requests_mch_operate import (
        LegacyCancellationIdentity as LegacyCancellationIdentity,
    )
    from ._requests_mch_operate import (
        LegacyCancellationPayee as LegacyCancellationPayee,
    )
    from ._requests_mch_operate import (
        LegacyCancellationProof as LegacyCancellationProof,
    )
    from ._requests_mch_operate import (
        LegacyCancellationProofs as LegacyCancellationProofs,
    )
    from ._requests_mch_operate import (
        LegacyCancellationWithdrawalCreateParams as LegacyCancellationWithdrawalCreateParams,
    )
    from ._requests_mch_operate import (
        LegacyCancellationWithdrawalGetByApplymentIdParams as LegacyCancellationWithdrawalGetByApplymentIdParams,
    )
    from ._requests_mch_operate import (
        LegacyCancellationWithdrawalGetByOutRequestNoParams as LegacyCancellationWithdrawalGetByOutRequestNoParams,
    )
    from ._requests_mch_operate import (
        LegacyCancellationWithdrawalGetParams as LegacyCancellationWithdrawalGetParams,
    )
    from ._requests_mch_operation_manage import (
        SubMerchantLimitationsParams as SubMerchantLimitationsParams,
    )
    from ._requests_med_ins import MedicalCashAdd as MedicalCashAdd
    from ._requests_med_ins import MedicalCashReduce as MedicalCashReduce
    from ._requests_med_ins import MedicalIdentity as MedicalIdentity
    from ._requests_med_ins import MedicalOrderCreateParams as MedicalOrderCreateParams
    from ._requests_med_ins import (
        MedicalOrderGetByMixTradeNoParams as MedicalOrderGetByMixTradeNoParams,
    )
    from ._requests_med_ins import (
        MedicalOrderGetByOutTradeNoParams as MedicalOrderGetByOutTradeNoParams,
    )
    from ._requests_med_ins import MedicalOrderGetParams as MedicalOrderGetParams
    from ._requests_med_ins import (
        MedicalRefundNotifyParams as MedicalRefundNotifyParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderCreateByOpenidParams as PartnerMedicalOrderCreateByOpenidParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderCreateBySubOpenidParams as PartnerMedicalOrderCreateBySubOpenidParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderCreateParams as PartnerMedicalOrderCreateParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderGetByMixTradeNoParams as PartnerMedicalOrderGetByMixTradeNoParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderGetByOutTradeNoParams as PartnerMedicalOrderGetByOutTradeNoParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalOrderGetParams as PartnerMedicalOrderGetParams,
    )
    from ._requests_med_ins import (
        PartnerMedicalRefundNotifyParams as PartnerMedicalRefundNotifyParams,
    )
    from ._requests_merchant import (
        EcommerceBalanceDayEndParams as EcommerceBalanceDayEndParams,
    )
    from ._requests_merchant import (
        EcommerceBalanceGetParams as EcommerceBalanceGetParams,
    )
    from ._requests_merchant import (
        EcommerceExceptionBillParams as EcommerceExceptionBillParams,
    )
    from ._requests_merchant import (
        EcommerceWithdrawalCreateParams as EcommerceWithdrawalCreateParams,
    )
    from ._requests_merchant import (
        EcommerceWithdrawalGetByOutRequestNoParams as EcommerceWithdrawalGetByOutRequestNoParams,
    )
    from ._requests_merchant import (
        EcommerceWithdrawalGetByWithdrawIdParams as EcommerceWithdrawalGetByWithdrawIdParams,
    )
    from ._requests_merchant import (
        EcommerceWithdrawalGetParams as EcommerceWithdrawalGetParams,
    )
    from ._requests_merchant import PartnerMediaUploadParams as PartnerMediaUploadParams
    from ._requests_merchant_risk_manage import (
        LegacyViolationCallbackParams as LegacyViolationCallbackParams,
    )
    from ._requests_merchant_service import (
        ComplaintCompleteParams as ComplaintCompleteParams,
    )
    from ._requests_merchant_service import ComplaintGetParams as ComplaintGetParams
    from ._requests_merchant_service import (
        ComplaintHistoryParams as ComplaintHistoryParams,
    )
    from ._requests_merchant_service import (
        ComplaintImageDownloadParams as ComplaintImageDownloadParams,
    )
    from ._requests_merchant_service import (
        ComplaintImageUploadParams as ComplaintImageUploadParams,
    )
    from ._requests_merchant_service import ComplaintListParams as ComplaintListParams
    from ._requests_merchant_service import ComplaintMessage as ComplaintMessage
    from ._requests_merchant_service import (
        ComplaintMessageAction as ComplaintMessageAction,
    )
    from ._requests_merchant_service import (
        ComplaintMessageBlock as ComplaintMessageBlock,
    )
    from ._requests_merchant_service import (
        ComplaintMessageButton as ComplaintMessageButton,
    )
    from ._requests_merchant_service import (
        ComplaintMessageButtonGroup as ComplaintMessageButtonGroup,
    )
    from ._requests_merchant_service import (
        ComplaintMessageControl as ComplaintMessageControl,
    )
    from ._requests_merchant_service import ComplaintMessageFaq as ComplaintMessageFaq
    from ._requests_merchant_service import (
        ComplaintMessageFaqList as ComplaintMessageFaqList,
    )
    from ._requests_merchant_service import (
        ComplaintMessageImage as ComplaintMessageImage,
    )
    from ._requests_merchant_service import ComplaintMessageInfo as ComplaintMessageInfo
    from ._requests_merchant_service import (
        ComplaintMessageInvalidInfo as ComplaintMessageInvalidInfo,
    )
    from ._requests_merchant_service import (
        ComplaintMessageMiniProgram as ComplaintMessageMiniProgram,
    )
    from ._requests_merchant_service import ComplaintMessageText as ComplaintMessageText
    from ._requests_merchant_service import ComplaintMiniProgram as ComplaintMiniProgram
    from ._requests_merchant_service import (
        ComplaintNotificationAddressParams as ComplaintNotificationAddressParams,
    )
    from ._requests_merchant_service import (
        ComplaintNotificationEmptyParams as ComplaintNotificationEmptyParams,
    )
    from ._requests_merchant_service import (
        ComplaintRespondImmediateParams as ComplaintRespondImmediateParams,
    )
    from ._requests_merchant_service import (
        ComplaintRespondParams as ComplaintRespondParams,
    )
    from ._requests_merchant_service import (
        ComplaintUpdateRefundProgressByLaunchRefundDayParams as ComplaintUpdateRefundProgressByLaunchRefundDayParams,
    )
    from ._requests_merchant_service import (
        ComplaintUpdateRefundProgressByRejectReasonParams as ComplaintUpdateRefundProgressByRejectReasonParams,
    )
    from ._requests_merchant_service import (
        ComplaintUpdateRefundProgressParams as ComplaintUpdateRefundProgressParams,
    )
    from ._requests_mobile_plus import (
        MobilePlusContractGetByOutContractNoParams as MobilePlusContractGetByOutContractNoParams,
    )
    from ._requests_mobile_plus import (
        MobilePlusContractGetParams as MobilePlusContractGetParams,
    )
    from ._requests_mobile_plus import (
        MobilePlusOrderCreateParams as MobilePlusOrderCreateParams,
    )
    from ._requests_mobile_plus import (
        MobilePlusOrderGetParams as MobilePlusOrderGetParams,
    )
    from ._requests_mobile_plus import (
        MobilePlusPresignParams as MobilePlusPresignParams,
    )
    from ._requests_mobile_plus import MobilePlusScene as MobilePlusScene
    from ._requests_mobile_plus import MobilePlusSignPlate as MobilePlusSignPlate
    from ._requests_mobile_plus import (
        MobilePlusTerminateParams as MobilePlusTerminateParams,
    )
    from ._requests_mobile_plus import MobilePlusTrip as MobilePlusTrip
    from ._requests_mobile_plus import (
        PartnerMobilePlusOrderCreateParams as PartnerMobilePlusOrderCreateParams,
    )
    from ._requests_mobile_plus import (
        PartnerMobilePlusOrderGetParams as PartnerMobilePlusOrderGetParams,
    )
    from ._requests_mobile_plus import (
        PartnerMobilePlusPresignByOpenidParams as PartnerMobilePlusPresignByOpenidParams,
    )
    from ._requests_mobile_plus import (
        PartnerMobilePlusPresignBySubOpenidParams as PartnerMobilePlusPresignBySubOpenidParams,
    )
    from ._requests_mobile_plus import (
        PartnerMobilePlusPresignParams as PartnerMobilePlusPresignParams,
    )
    from ._requests_mobile_plus import (
        PartnerMobilePlusTerminateParams as PartnerMobilePlusTerminateParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceApplicationGetParams as InvoiceApplicationGetParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceConfigureParams as InvoiceConfigureParams,
    )
    from ._requests_new_tax_control_fapiao import InvoiceCustomCell as InvoiceCustomCell
    from ._requests_new_tax_control_fapiao import (
        InvoiceFilesGetParams as InvoiceFilesGetParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceFileUploadParams as InvoiceFileUploadParams,
    )
    from ._requests_new_tax_control_fapiao import InvoiceInsertCard as InvoiceInsertCard
    from ._requests_new_tax_control_fapiao import (
        InvoiceInsertExtra as InvoiceInsertExtra,
    )
    from ._requests_new_tax_control_fapiao import InvoiceInsertItem as InvoiceInsertItem
    from ._requests_new_tax_control_fapiao import (
        InvoiceInsertParams as InvoiceInsertParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceInsertSeller as InvoiceInsertSeller,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceInvitedListParams as InvoiceInvitedListParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceInviteUrlParams as InvoiceInviteUrlParams,
    )
    from ._requests_new_tax_control_fapiao import InvoiceIssueBuyer as InvoiceIssueBuyer
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueGeneralInformation as InvoiceIssueGeneralInformation,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueGeneralItem as InvoiceIssueGeneralItem,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueGeneralParams as InvoiceIssueGeneralParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssuePassenger as InvoiceIssuePassenger,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssuePassengerTransportInformation as InvoiceIssuePassengerTransportInformation,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssuePassengerTransportItem as InvoiceIssuePassengerTransportItem,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssuePassengerTransportParams as InvoiceIssuePassengerTransportParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRealEstateLeasing as InvoiceIssueRealEstateLeasing,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRealEstateLeasingInformation as InvoiceIssueRealEstateLeasingInformation,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRealEstateLeasingItem as InvoiceIssueRealEstateLeasingItem,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRealEstateLeasingParams as InvoiceIssueRealEstateLeasingParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRefinedOil as InvoiceIssueRefinedOil,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRefinedOilInformation as InvoiceIssueRefinedOilInformation,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRefinedOilItem as InvoiceIssueRefinedOilItem,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueRefinedOilParams as InvoiceIssueRefinedOilParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceIssueTransaction as InvoiceIssueTransaction,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceMerchantStatusParams as InvoiceMerchantStatusParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceReverseItem as InvoiceReverseItem,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceReverseParams as InvoiceReverseParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceTemplateCreateParams as InvoiceTemplateCreateParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceTemplateInformation as InvoiceTemplateInformation,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceTitleGetParams as InvoiceTitleGetParams,
    )
    from ._requests_new_tax_control_fapiao import (
        InvoiceTitleUrlParams as InvoiceTitleUrlParams,
    )
    from ._requests_other import CombineGoodsOrder as CombineGoodsOrder
    from ._requests_papay import PapayDeductDuration as PapayDeductDuration
    from ._requests_papay import PapayEstimatedAmount as PapayEstimatedAmount
    from ._requests_papay import PapayNotifyParams as PapayNotifyParams
    from ._requests_parking import (
        ParkingReminderChargingRule as ParkingReminderChargingRule,
    )
    from ._requests_parking import (
        ParkingReminderCreateParams as ParkingReminderCreateParams,
    )
    from ._requests_parking import (
        ParkingReminderEntryParams as ParkingReminderEntryParams,
    )
    from ._requests_parking import (
        ParkingReminderExitParams as ParkingReminderExitParams,
    )
    from ._requests_parking import (
        ParkingReminderExtPaymentParams as ParkingReminderExtPaymentParams,
    )
    from ._requests_parking import ParkingReminderFeeItem as ParkingReminderFeeItem
    from ._requests_parking import ParkingReminderFeeParams as ParkingReminderFeeParams
    from ._requests_parking import ParkingReminderGetParams as ParkingReminderGetParams
    from ._requests_parking import ParkingReminderInterval as ParkingReminderInterval
    from ._requests_parking import (
        ParkingReminderListParams as ParkingReminderListParams,
    )
    from ._requests_parking import ParkingReminderLot as ParkingReminderLot
    from ._requests_parking import (
        ParkingReminderLotGetParams as ParkingReminderLotGetParams,
    )
    from ._requests_parking import (
        ParkingReminderPaymentParams as ParkingReminderPaymentParams,
    )
    from ._requests_parking import ParkingReminderPerEntry as ParkingReminderPerEntry
    from ._requests_parking import ParkingReminderSegment as ParkingReminderSegment
    from ._requests_parking import (
        ParkingReminderWithdrawParams as ParkingReminderWithdrawParams,
    )
    from ._requests_pay import AppPrepayParams as AppPrepayParams
    from ._requests_pay import EcommerceAppPrepayParams as EcommerceAppPrepayParams
    from ._requests_pay import EcommerceH5PrepayParams as EcommerceH5PrepayParams
    from ._requests_pay import EcommerceJsapiPrepayParams as EcommerceJsapiPrepayParams
    from ._requests_pay import (
        EcommerceNativePrepayParams as EcommerceNativePrepayParams,
    )
    from ._requests_pay import Goods as Goods
    from ._requests_pay import H5PrepayParams as H5PrepayParams
    from ._requests_pay import H5SceneInfo as H5SceneInfo
    from ._requests_pay import JsapiPrepayParams as JsapiPrepayParams
    from ._requests_pay import NativePrepayParams as NativePrepayParams
    from ._requests_pay import OrderAmount as OrderAmount
    from ._requests_pay import OrderDetail as OrderDetail
    from ._requests_pay import PartnerAppPrepayParams as PartnerAppPrepayParams
    from ._requests_pay import PartnerH5PrepayParams as PartnerH5PrepayParams
    from ._requests_pay import PartnerJsapiPrepayParams as PartnerJsapiPrepayParams
    from ._requests_pay import PartnerNativePrepayParams as PartnerNativePrepayParams
    from ._requests_pay import PartnerPayer as PartnerPayer
    from ._requests_pay import (
        PartnerTransactionCloseParams as PartnerTransactionCloseParams,
    )
    from ._requests_pay import (
        PartnerTransactionGetByOutTradeNoParams as PartnerTransactionGetByOutTradeNoParams,
    )
    from ._requests_pay import (
        PartnerTransactionGetByTransactionIdParams as PartnerTransactionGetByTransactionIdParams,
    )
    from ._requests_pay import (
        PartnerTransactionGetParams as PartnerTransactionGetParams,
    )
    from ._requests_pay import SceneInfo as SceneInfo
    from ._requests_pay import StoreInfo as StoreInfo
    from ._requests_pay import TransactionCloseParams as TransactionCloseParams
    from ._requests_pay import (
        TransactionGetByOutTradeNoParams as TransactionGetByOutTradeNoParams,
    )
    from ._requests_pay import (
        TransactionGetByTransactionIdParams as TransactionGetByTransactionIdParams,
    )
    from ._requests_pay import TransactionGetParams as TransactionGetParams
    from ._requests_pay_score import (
        PartnerPayScoreOrderCancelParams as PartnerPayScoreOrderCancelParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderCompleteParams as PartnerPayScoreOrderCompleteParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderCreateParams as PartnerPayScoreOrderCreateParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderGetByOutOrderNoParams as PartnerPayScoreOrderGetByOutOrderNoParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderGetByQueryIdParams as PartnerPayScoreOrderGetByQueryIdParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderGetParams as PartnerPayScoreOrderGetParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderModifyParams as PartnerPayScoreOrderModifyParams,
    )
    from ._requests_pay_score import (
        PartnerPayScoreOrderSyncParams as PartnerPayScoreOrderSyncParams,
    )
    from ._requests_pay_score import (
        PayScoreOrderActualTimeRange as PayScoreOrderActualTimeRange,
    )
    from ._requests_pay_score import (
        PayScoreOrderAdjustmentDiscount as PayScoreOrderAdjustmentDiscount,
    )
    from ._requests_pay_score import (
        PayScoreOrderCancelParams as PayScoreOrderCancelParams,
    )
    from ._requests_pay_score import (
        PayScoreOrderCompleteParams as PayScoreOrderCompleteParams,
    )
    from ._requests_pay_score import (
        PayScoreOrderCreateParams as PayScoreOrderCreateParams,
    )
    from ._requests_pay_score import PayScoreOrderDevice as PayScoreOrderDevice
    from ._requests_pay_score import PayScoreOrderDiscount as PayScoreOrderDiscount
    from ._requests_pay_score import (
        PayScoreOrderEndLocation as PayScoreOrderEndLocation,
    )
    from ._requests_pay_score import (
        PayScoreOrderFinalDiscount as PayScoreOrderFinalDiscount,
    )
    from ._requests_pay_score import (
        PayScoreOrderGetByOutOrderNoParams as PayScoreOrderGetByOutOrderNoParams,
    )
    from ._requests_pay_score import (
        PayScoreOrderGetByQueryIdParams as PayScoreOrderGetByQueryIdParams,
    )
    from ._requests_pay_score import PayScoreOrderGetParams as PayScoreOrderGetParams
    from ._requests_pay_score import PayScoreOrderLocation as PayScoreOrderLocation
    from ._requests_pay_score import (
        PayScoreOrderModifyParams as PayScoreOrderModifyParams,
    )
    from ._requests_pay_score import (
        PayScoreOrderPartnerPayment as PayScoreOrderPartnerPayment,
    )
    from ._requests_pay_score import (
        PayScoreOrderPartnerTimeRange as PayScoreOrderPartnerTimeRange,
    )
    from ._requests_pay_score import PayScoreOrderPayment as PayScoreOrderPayment
    from ._requests_pay_score import PayScoreOrderRisk as PayScoreOrderRisk
    from ._requests_pay_score import PayScoreOrderSyncDetail as PayScoreOrderSyncDetail
    from ._requests_pay_score import PayScoreOrderSyncParams as PayScoreOrderSyncParams
    from ._requests_pay_score import PayScoreOrderTimeRange as PayScoreOrderTimeRange
    from ._requests_plat_solution import (
        EcommerceWithdrawalDayEndCreateParams as EcommerceWithdrawalDayEndCreateParams,
    )
    from ._requests_plat_solution import (
        EcommerceWithdrawalDayEndGetParams as EcommerceWithdrawalDayEndGetParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingAllocation as PartnerProfitSharingAllocation,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingBillParams as PartnerProfitSharingBillParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingCreateParams as PartnerProfitSharingCreateParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingGetParams as PartnerProfitSharingGetParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReceiverAddParams as PartnerProfitSharingReceiverAddParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReceiverDeleteParams as PartnerProfitSharingReceiverDeleteParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReturnCreateByOrderIdParams as PartnerProfitSharingReturnCreateByOrderIdParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReturnCreateByOutOrderNoParams as PartnerProfitSharingReturnCreateByOutOrderNoParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReturnCreateParams as PartnerProfitSharingReturnCreateParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingReturnGetParams as PartnerProfitSharingReturnGetParams,
    )
    from ._requests_profit_sharing import (
        PartnerProfitSharingUnfreezeParams as PartnerProfitSharingUnfreezeParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingAllocation as ProfitSharingAllocation,
    )
    from ._requests_profit_sharing import (
        ProfitSharingBillParams as ProfitSharingBillParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingCreateParams as ProfitSharingCreateParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingGetParams as ProfitSharingGetParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingMaxRatioParams as ProfitSharingMaxRatioParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReceiverAddParams as ProfitSharingReceiverAddParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReceiverDeleteParams as ProfitSharingReceiverDeleteParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingRemainingParams as ProfitSharingRemainingParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReturnCreateByOrderIdParams as ProfitSharingReturnCreateByOrderIdParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReturnCreateByOutOrderNoParams as ProfitSharingReturnCreateByOutOrderNoParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReturnCreateParams as ProfitSharingReturnCreateParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingReturnGetParams as ProfitSharingReturnGetParams,
    )
    from ._requests_profit_sharing import (
        ProfitSharingUnfreezeParams as ProfitSharingUnfreezeParams,
    )
    from ._requests_refund import AbnormalRefundParams as AbnormalRefundParams
    from ._requests_refund import (
        PartnerAbnormalRefundParams as PartnerAbnormalRefundParams,
    )
    from ._requests_refund import (
        PartnerPayScoreRefundCreateParams as PartnerPayScoreRefundCreateParams,
    )
    from ._requests_refund import (
        PartnerPayScoreRefundRequestAmount as PartnerPayScoreRefundRequestAmount,
    )
    from ._requests_refund import (
        PartnerRefundCreateByOutTradeNoParams as PartnerRefundCreateByOutTradeNoParams,
    )
    from ._requests_refund import (
        PartnerRefundCreateByTransactionIdParams as PartnerRefundCreateByTransactionIdParams,
    )
    from ._requests_refund import PartnerRefundCreateParams as PartnerRefundCreateParams
    from ._requests_refund import PartnerRefundGetParams as PartnerRefundGetParams
    from ._requests_refund import (
        PayScoreRefundCreateParams as PayScoreRefundCreateParams,
    )
    from ._requests_refund import PayScoreRefundGoods as PayScoreRefundGoods
    from ._requests_refund import (
        RefundCreateByOutTradeNoParams as RefundCreateByOutTradeNoParams,
    )
    from ._requests_refund import (
        RefundCreateByTransactionIdParams as RefundCreateByTransactionIdParams,
    )
    from ._requests_refund import RefundCreateParams as RefundCreateParams
    from ._requests_refund import RefundGetParams as RefundGetParams
    from ._requests_refund import RefundGoods as RefundGoods
    from ._requests_refund import RefundRequestAmount as RefundRequestAmount
    from ._requests_security import SecurityEchoParams as SecurityEchoParams
    from ._requests_shared import CombineAmount as CombineAmount
    from ._requests_shared import EcommerceSettleInfo as EcommerceSettleInfo
    from ._requests_shared import H5Info as H5Info
    from ._requests_shared import Payer as Payer
    from ._requests_shared import RefundSource as RefundSource
    from ._requests_shared import SettleInfo as SettleInfo
    from ._requests_smart_guide import (
        PartnerSmartGuideAssignParams as PartnerSmartGuideAssignParams,
    )
    from ._requests_smart_guide import (
        PartnerSmartGuideCreateParams as PartnerSmartGuideCreateParams,
    )
    from ._requests_smart_guide import (
        PartnerSmartGuideListParams as PartnerSmartGuideListParams,
    )
    from ._requests_smart_guide import (
        PartnerSmartGuideUpdateParams as PartnerSmartGuideUpdateParams,
    )
    from ._requests_smart_guide import SmartGuideAssignParams as SmartGuideAssignParams
    from ._requests_smart_guide import SmartGuideCreateParams as SmartGuideCreateParams
    from ._requests_smart_guide import SmartGuideListParams as SmartGuideListParams
    from ._requests_smart_guide import SmartGuideUpdateParams as SmartGuideUpdateParams
    from ._requests_transfer import LegacyBatchCreateParams as LegacyBatchCreateParams
    from ._requests_transfer import (
        LegacyBatchDetailByBatchIdParams as LegacyBatchDetailByBatchIdParams,
    )
    from ._requests_transfer import (
        LegacyBatchDetailByOutBatchNoParams as LegacyBatchDetailByOutBatchNoParams,
    )
    from ._requests_transfer import LegacyBatchDetailParams as LegacyBatchDetailParams
    from ._requests_transfer import (
        LegacyBatchGetByBatchIdParams as LegacyBatchGetByBatchIdParams,
    )
    from ._requests_transfer import (
        LegacyBatchGetByOutBatchNoParams as LegacyBatchGetByOutBatchNoParams,
    )
    from ._requests_transfer import LegacyBatchGetParams as LegacyBatchGetParams
    from ._requests_transfer import LegacyBatchItem as LegacyBatchItem
    from ._requests_transfer import LegacyBatchReceiptParams as LegacyBatchReceiptParams
    from ._requests_transfer_detail import (
        LegacyBatchDetailReceiptParams as LegacyBatchDetailReceiptParams,
    )
    from ._requests_vehicle import ParkingChargeAmount as ParkingChargeAmount
    from ._requests_vehicle import ParkingChargeInfo as ParkingChargeInfo
    from ._requests_vehicle import ParkingEntryCreateParams as ParkingEntryCreateParams
    from ._requests_vehicle import ParkingOrderCreateParams as ParkingOrderCreateParams
    from ._requests_vehicle import ParkingOrderGetParams as ParkingOrderGetParams
    from ._requests_vehicle import ParkingServiceFindParams as ParkingServiceFindParams
    from ._requests_vehicle import (
        PartnerParkingEntryCreateParams as PartnerParkingEntryCreateParams,
    )
    from ._requests_vehicle import (
        PartnerParkingOrderCreateParams as PartnerParkingOrderCreateParams,
    )
    from ._requests_vehicle import (
        PartnerParkingOrderGetParams as PartnerParkingOrderGetParams,
    )
    from ._requests_vehicle import (
        PartnerParkingServiceFindParams as PartnerParkingServiceFindParams,
    )
else:

    def __getattr__(name: str) -> type:
        """Resolve only declared names and cache the original class."""
        if name not in _GROUPS:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        module = import_module("._requests_" + _GROUPS[name], __package__)
        return globals().setdefault(name, getattr(module, name))
