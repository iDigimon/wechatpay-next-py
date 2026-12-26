"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from ..core.resource import AsyncExecutor

if TYPE_CHECKING:
    from .merchant_pay import MerchantPayAPI
if TYPE_CHECKING:
    from .merchant_refund import MerchantRefundAPI
if TYPE_CHECKING:
    from .merchant_combine_transactions import MerchantCombineTransactionsAPI
if TYPE_CHECKING:
    from .merchant_bill import MerchantBillAPI
if TYPE_CHECKING:
    from .merchant_security import MerchantSecurityAPI
if TYPE_CHECKING:
    from .merchant_certificates import MerchantCertificatesAPI
if TYPE_CHECKING:
    from .merchant_profit_sharing import MerchantProfitSharingAPI
if TYPE_CHECKING:
    from .merchant_fund_app import MerchantFundAppAPI
if TYPE_CHECKING:
    from .merchant_merchant_service import MerchantMerchantServiceAPI
if TYPE_CHECKING:
    from .merchant_papay import MerchantPapayAPI
if TYPE_CHECKING:
    from .merchant_marketing import MerchantMarketingAPI
if TYPE_CHECKING:
    from .merchant_business_circle import MerchantBusinessCircleAPI
if TYPE_CHECKING:
    from .merchant_smart_guide import MerchantSmartGuideAPI
if TYPE_CHECKING:
    from .merchant_pay_score import MerchantPayScoreAPI
if TYPE_CHECKING:
    from .merchant_mobile_plus import MerchantMobilePlusAPI
if TYPE_CHECKING:
    from .merchant_vehicle import MerchantVehicleAPI
if TYPE_CHECKING:
    from .merchant_med_ins import MerchantMedInsAPI
if TYPE_CHECKING:
    from .merchant_transfer import MerchantTransferAPI
if TYPE_CHECKING:
    from .merchant_transfer_detail import MerchantTransferDetailAPI


class MerchantResources(AsyncExecutor):
    """merchant 业务目录."""

    @cached_property
    def pay(self) -> MerchantPayAPI:
        """访问 pay 资源."""
        from .merchant_pay import MerchantPayAPI

        return self.__dict__.setdefault("pay", MerchantPayAPI(self))

    @cached_property
    def refund(self) -> MerchantRefundAPI:
        """访问 refund 资源."""
        from .merchant_refund import MerchantRefundAPI

        return self.__dict__.setdefault("refund", MerchantRefundAPI(self))

    @cached_property
    def combine_transactions(self) -> MerchantCombineTransactionsAPI:
        """访问 combine_transactions 资源."""
        from .merchant_combine_transactions import MerchantCombineTransactionsAPI

        return self.__dict__.setdefault(
            "combine_transactions", MerchantCombineTransactionsAPI(self)
        )

    @cached_property
    def bill(self) -> MerchantBillAPI:
        """访问 bill 资源."""
        from .merchant_bill import MerchantBillAPI

        return self.__dict__.setdefault("bill", MerchantBillAPI(self))

    @cached_property
    def security(self) -> MerchantSecurityAPI:
        """访问 security 资源."""
        from .merchant_security import MerchantSecurityAPI

        return self.__dict__.setdefault("security", MerchantSecurityAPI(self))

    @cached_property
    def certificates(self) -> MerchantCertificatesAPI:
        """访问 certificates 资源."""
        from .merchant_certificates import MerchantCertificatesAPI

        return self.__dict__.setdefault("certificates", MerchantCertificatesAPI(self))

    @cached_property
    def profit_sharing(self) -> MerchantProfitSharingAPI:
        """访问 profit_sharing 资源."""
        from .merchant_profit_sharing import MerchantProfitSharingAPI

        return self.__dict__.setdefault(
            "profit_sharing", MerchantProfitSharingAPI(self)
        )

    @cached_property
    def fund_app(self) -> MerchantFundAppAPI:
        """访问 fund_app 资源."""
        from .merchant_fund_app import MerchantFundAppAPI

        return self.__dict__.setdefault("fund_app", MerchantFundAppAPI(self))

    @cached_property
    def merchant_service(self) -> MerchantMerchantServiceAPI:
        """访问 merchant_service 资源."""
        from .merchant_merchant_service import MerchantMerchantServiceAPI

        return self.__dict__.setdefault(
            "merchant_service", MerchantMerchantServiceAPI(self)
        )

    @cached_property
    def papay(self) -> MerchantPapayAPI:
        """访问 papay 资源."""
        from .merchant_papay import MerchantPapayAPI

        return self.__dict__.setdefault("papay", MerchantPapayAPI(self))

    @cached_property
    def marketing(self) -> MerchantMarketingAPI:
        """访问 marketing 资源."""
        from .merchant_marketing import MerchantMarketingAPI

        return self.__dict__.setdefault("marketing", MerchantMarketingAPI(self))

    @cached_property
    def business_circle(self) -> MerchantBusinessCircleAPI:
        """访问 business_circle 资源."""
        from .merchant_business_circle import MerchantBusinessCircleAPI

        return self.__dict__.setdefault(
            "business_circle", MerchantBusinessCircleAPI(self)
        )

    @cached_property
    def smart_guide(self) -> MerchantSmartGuideAPI:
        """访问 smart_guide 资源."""
        from .merchant_smart_guide import MerchantSmartGuideAPI

        return self.__dict__.setdefault("smart_guide", MerchantSmartGuideAPI(self))

    @cached_property
    def pay_score(self) -> MerchantPayScoreAPI:
        """访问 pay_score 资源."""
        from .merchant_pay_score import MerchantPayScoreAPI

        return self.__dict__.setdefault("pay_score", MerchantPayScoreAPI(self))

    @cached_property
    def mobile_plus(self) -> MerchantMobilePlusAPI:
        """访问 mobile_plus 资源."""
        from .merchant_mobile_plus import MerchantMobilePlusAPI

        return self.__dict__.setdefault("mobile_plus", MerchantMobilePlusAPI(self))

    @cached_property
    def vehicle(self) -> MerchantVehicleAPI:
        """访问 vehicle 资源."""
        from .merchant_vehicle import MerchantVehicleAPI

        return self.__dict__.setdefault("vehicle", MerchantVehicleAPI(self))

    @cached_property
    def med_ins(self) -> MerchantMedInsAPI:
        """访问 med_ins 资源."""
        from .merchant_med_ins import MerchantMedInsAPI

        return self.__dict__.setdefault("med_ins", MerchantMedInsAPI(self))

    @cached_property
    def transfer(self) -> MerchantTransferAPI:
        """访问 transfer 资源."""
        from .merchant_transfer import MerchantTransferAPI

        return self.__dict__.setdefault("transfer", MerchantTransferAPI(self))

    @cached_property
    def transfer_detail(self) -> MerchantTransferDetailAPI:
        """访问 transfer_detail 资源."""
        from .merchant_transfer_detail import MerchantTransferDetailAPI

        return self.__dict__.setdefault(
            "transfer_detail", MerchantTransferDetailAPI(self)
        )


if TYPE_CHECKING:
    from .partner_pay import PartnerPayAPI
if TYPE_CHECKING:
    from .partner_refund import PartnerRefundAPI
if TYPE_CHECKING:
    from .partner_combine_transactions import PartnerCombineTransactionsAPI
if TYPE_CHECKING:
    from .partner_bill import PartnerBillAPI
if TYPE_CHECKING:
    from .partner_security import PartnerSecurityAPI
if TYPE_CHECKING:
    from .partner_certificates import PartnerCertificatesAPI
if TYPE_CHECKING:
    from .partner_profit_sharing import PartnerProfitSharingAPI
if TYPE_CHECKING:
    from .partner_merchant import PartnerMerchantAPI
if TYPE_CHECKING:
    from .partner_compliance import PartnerComplianceAPI
if TYPE_CHECKING:
    from .partner_capital import PartnerCapitalAPI
if TYPE_CHECKING:
    from .partner_applyment4sub import PartnerApplyment4SubAPI
if TYPE_CHECKING:
    from .partner_apply4sub import PartnerApply4SubAPI
if TYPE_CHECKING:
    from .partner_mch_operation_manage import PartnerMchOperationManageAPI
if TYPE_CHECKING:
    from .partner_merchant_service import PartnerMerchantServiceAPI
if TYPE_CHECKING:
    from .partner_ecommerce import PartnerEcommerceAPI
if TYPE_CHECKING:
    from .partner_mch_alter_apply import PartnerMchAlterApplyAPI
if TYPE_CHECKING:
    from .partner_plat_solution import PartnerPlatSolutionAPI
if TYPE_CHECKING:
    from .partner_funds_to_oversea import PartnerFundsToOverseaAPI
if TYPE_CHECKING:
    from .partner_marketing import PartnerMarketingAPI
if TYPE_CHECKING:
    from .partner_business_circle import PartnerBusinessCircleAPI
if TYPE_CHECKING:
    from .partner_smart_guide import PartnerSmartGuideAPI
if TYPE_CHECKING:
    from .partner_brand import PartnerBrandAPI
if TYPE_CHECKING:
    from .partner_brand_basic import PartnerBrandBasicAPI
if TYPE_CHECKING:
    from .partner_gold_plan import PartnerGoldPlanAPI
if TYPE_CHECKING:
    from .partner_pay_score import PartnerPayScoreAPI
if TYPE_CHECKING:
    from .partner_mobile_plus import PartnerMobilePlusAPI
if TYPE_CHECKING:
    from .partner_vehicle import PartnerVehicleAPI
if TYPE_CHECKING:
    from .partner_parking import PartnerParkingAPI
if TYPE_CHECKING:
    from .partner_med_ins import PartnerMedInsAPI
if TYPE_CHECKING:
    from .partner_new_tax_control_fapiao import PartnerNewTaxControlFapiaoAPI
if TYPE_CHECKING:
    from .partner_merchant_risk_manage import PartnerMerchantRiskManageAPI
if TYPE_CHECKING:
    from .partner_mch_operate import PartnerMchOperateAPI
if TYPE_CHECKING:
    from .partner_apply4subject import PartnerApply4SubjectAPI


class PartnerResources(AsyncExecutor):
    """partner 业务目录."""

    @cached_property
    def pay(self) -> PartnerPayAPI:
        """访问 pay 资源."""
        from .partner_pay import PartnerPayAPI

        return self.__dict__.setdefault("pay", PartnerPayAPI(self))

    @cached_property
    def refund(self) -> PartnerRefundAPI:
        """访问 refund 资源."""
        from .partner_refund import PartnerRefundAPI

        return self.__dict__.setdefault("refund", PartnerRefundAPI(self))

    @cached_property
    def combine_transactions(self) -> PartnerCombineTransactionsAPI:
        """访问 combine_transactions 资源."""
        from .partner_combine_transactions import PartnerCombineTransactionsAPI

        return self.__dict__.setdefault(
            "combine_transactions", PartnerCombineTransactionsAPI(self)
        )

    @cached_property
    def bill(self) -> PartnerBillAPI:
        """访问 bill 资源."""
        from .partner_bill import PartnerBillAPI

        return self.__dict__.setdefault("bill", PartnerBillAPI(self))

    @cached_property
    def security(self) -> PartnerSecurityAPI:
        """访问 security 资源."""
        from .partner_security import PartnerSecurityAPI

        return self.__dict__.setdefault("security", PartnerSecurityAPI(self))

    @cached_property
    def certificates(self) -> PartnerCertificatesAPI:
        """访问 certificates 资源."""
        from .partner_certificates import PartnerCertificatesAPI

        return self.__dict__.setdefault("certificates", PartnerCertificatesAPI(self))

    @cached_property
    def profit_sharing(self) -> PartnerProfitSharingAPI:
        """访问 profit_sharing 资源."""
        from .partner_profit_sharing import PartnerProfitSharingAPI

        return self.__dict__.setdefault("profit_sharing", PartnerProfitSharingAPI(self))

    @cached_property
    def merchant(self) -> PartnerMerchantAPI:
        """访问 merchant 资源."""
        from .partner_merchant import PartnerMerchantAPI

        return self.__dict__.setdefault("merchant", PartnerMerchantAPI(self))

    @cached_property
    def compliance(self) -> PartnerComplianceAPI:
        """访问 compliance 资源."""
        from .partner_compliance import PartnerComplianceAPI

        return self.__dict__.setdefault("compliance", PartnerComplianceAPI(self))

    @cached_property
    def capital(self) -> PartnerCapitalAPI:
        """访问 capital 资源."""
        from .partner_capital import PartnerCapitalAPI

        return self.__dict__.setdefault("capital", PartnerCapitalAPI(self))

    @cached_property
    def applyment4sub(self) -> PartnerApplyment4SubAPI:
        """访问 applyment4sub 资源."""
        from .partner_applyment4sub import PartnerApplyment4SubAPI

        return self.__dict__.setdefault("applyment4sub", PartnerApplyment4SubAPI(self))

    @cached_property
    def apply4sub(self) -> PartnerApply4SubAPI:
        """访问 apply4sub 资源."""
        from .partner_apply4sub import PartnerApply4SubAPI

        return self.__dict__.setdefault("apply4sub", PartnerApply4SubAPI(self))

    @cached_property
    def mch_operation_manage(self) -> PartnerMchOperationManageAPI:
        """访问 mch_operation_manage 资源."""
        from .partner_mch_operation_manage import PartnerMchOperationManageAPI

        return self.__dict__.setdefault(
            "mch_operation_manage", PartnerMchOperationManageAPI(self)
        )

    @cached_property
    def merchant_service(self) -> PartnerMerchantServiceAPI:
        """访问 merchant_service 资源."""
        from .partner_merchant_service import PartnerMerchantServiceAPI

        return self.__dict__.setdefault(
            "merchant_service", PartnerMerchantServiceAPI(self)
        )

    @cached_property
    def ecommerce(self) -> PartnerEcommerceAPI:
        """访问 ecommerce 资源."""
        from .partner_ecommerce import PartnerEcommerceAPI

        return self.__dict__.setdefault("ecommerce", PartnerEcommerceAPI(self))

    @cached_property
    def mch_alter_apply(self) -> PartnerMchAlterApplyAPI:
        """访问 mch_alter_apply 资源."""
        from .partner_mch_alter_apply import PartnerMchAlterApplyAPI

        return self.__dict__.setdefault(
            "mch_alter_apply", PartnerMchAlterApplyAPI(self)
        )

    @cached_property
    def plat_solution(self) -> PartnerPlatSolutionAPI:
        """访问 plat_solution 资源."""
        from .partner_plat_solution import PartnerPlatSolutionAPI

        return self.__dict__.setdefault("plat_solution", PartnerPlatSolutionAPI(self))

    @cached_property
    def funds_to_oversea(self) -> PartnerFundsToOverseaAPI:
        """访问 funds_to_oversea 资源."""
        from .partner_funds_to_oversea import PartnerFundsToOverseaAPI

        return self.__dict__.setdefault(
            "funds_to_oversea", PartnerFundsToOverseaAPI(self)
        )

    @cached_property
    def marketing(self) -> PartnerMarketingAPI:
        """访问 marketing 资源."""
        from .partner_marketing import PartnerMarketingAPI

        return self.__dict__.setdefault("marketing", PartnerMarketingAPI(self))

    @cached_property
    def business_circle(self) -> PartnerBusinessCircleAPI:
        """访问 business_circle 资源."""
        from .partner_business_circle import PartnerBusinessCircleAPI

        return self.__dict__.setdefault(
            "business_circle", PartnerBusinessCircleAPI(self)
        )

    @cached_property
    def smart_guide(self) -> PartnerSmartGuideAPI:
        """访问 smart_guide 资源."""
        from .partner_smart_guide import PartnerSmartGuideAPI

        return self.__dict__.setdefault("smart_guide", PartnerSmartGuideAPI(self))

    @cached_property
    def brand(self) -> PartnerBrandAPI:
        """访问 brand 资源."""
        from .partner_brand import PartnerBrandAPI

        return self.__dict__.setdefault("brand", PartnerBrandAPI(self))

    @cached_property
    def brand_basic(self) -> PartnerBrandBasicAPI:
        """访问 brand_basic 资源."""
        from .partner_brand_basic import PartnerBrandBasicAPI

        return self.__dict__.setdefault("brand_basic", PartnerBrandBasicAPI(self))

    @cached_property
    def gold_plan(self) -> PartnerGoldPlanAPI:
        """访问 gold_plan 资源."""
        from .partner_gold_plan import PartnerGoldPlanAPI

        return self.__dict__.setdefault("gold_plan", PartnerGoldPlanAPI(self))

    @cached_property
    def pay_score(self) -> PartnerPayScoreAPI:
        """访问 pay_score 资源."""
        from .partner_pay_score import PartnerPayScoreAPI

        return self.__dict__.setdefault("pay_score", PartnerPayScoreAPI(self))

    @cached_property
    def mobile_plus(self) -> PartnerMobilePlusAPI:
        """访问 mobile_plus 资源."""
        from .partner_mobile_plus import PartnerMobilePlusAPI

        return self.__dict__.setdefault("mobile_plus", PartnerMobilePlusAPI(self))

    @cached_property
    def vehicle(self) -> PartnerVehicleAPI:
        """访问 vehicle 资源."""
        from .partner_vehicle import PartnerVehicleAPI

        return self.__dict__.setdefault("vehicle", PartnerVehicleAPI(self))

    @cached_property
    def parking(self) -> PartnerParkingAPI:
        """访问 parking 资源."""
        from .partner_parking import PartnerParkingAPI

        return self.__dict__.setdefault("parking", PartnerParkingAPI(self))

    @cached_property
    def med_ins(self) -> PartnerMedInsAPI:
        """访问 med_ins 资源."""
        from .partner_med_ins import PartnerMedInsAPI

        return self.__dict__.setdefault("med_ins", PartnerMedInsAPI(self))

    @cached_property
    def new_tax_control_fapiao(self) -> PartnerNewTaxControlFapiaoAPI:
        """访问 new_tax_control_fapiao 资源."""
        from .partner_new_tax_control_fapiao import PartnerNewTaxControlFapiaoAPI

        return self.__dict__.setdefault(
            "new_tax_control_fapiao", PartnerNewTaxControlFapiaoAPI(self)
        )

    @cached_property
    def merchant_risk_manage(self) -> PartnerMerchantRiskManageAPI:
        """访问 merchant_risk_manage 资源."""
        from .partner_merchant_risk_manage import PartnerMerchantRiskManageAPI

        return self.__dict__.setdefault(
            "merchant_risk_manage", PartnerMerchantRiskManageAPI(self)
        )

    @cached_property
    def mch_operate(self) -> PartnerMchOperateAPI:
        """访问 mch_operate 资源."""
        from .partner_mch_operate import PartnerMchOperateAPI

        return self.__dict__.setdefault("mch_operate", PartnerMchOperateAPI(self))

    @cached_property
    def apply4subject(self) -> PartnerApply4SubjectAPI:
        """访问 apply4subject 资源."""
        from .partner_apply4subject import PartnerApply4SubjectAPI

        return self.__dict__.setdefault("apply4subject", PartnerApply4SubjectAPI(self))
