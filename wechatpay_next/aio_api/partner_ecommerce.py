"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from os import PathLike
from typing import Union, overload

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerEcommerceApplymentsAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.applyments 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceApplicationCreateParams]
    ) -> res.EcommerceApplicationCreated:
        """提交平台二级商户进件申请.

        POST /v3/ecommerce/applyments/

        Args:
            **fields: EcommerceApplicationCreateParams 请求字段。

        Returns:
            res.EcommerceApplicationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.applications.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceApplicationGetByOutRequestNoParams]
    ) -> res.EcommerceApplication: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceApplicationGetByApplymentIdParams]
    ) -> res.EcommerceApplication: ...
    async def get(
        self, **fields: Unpack[req.EcommerceApplicationGetParams]
    ) -> res.EcommerceApplication:
        """按业务申请编号查询二级商户申请状态或按微信支付申请单号查询二级商户申请状态.

        GET /v3/ecommerce/applyments/out-request-no/{out_request_no}
        GET /v3/ecommerce/applyments/{applyment_id}

        Args:
            **fields: EcommerceApplicationGetParams 请求字段。

        Returns:
            res.EcommerceApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.applications.getByOutRequestNo", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.applications.getByApplymentId", fields
        )

    @overload
    async def revoke(
        self, **fields: Unpack[req.EcommerceApplicationRevokeByOutRequestNoParams]
    ) -> res.EcommerceApplicationRevoked: ...
    @overload
    async def revoke(
        self, **fields: Unpack[req.EcommerceApplicationRevokeByApplymentIdParams]
    ) -> res.EcommerceApplicationRevoked: ...
    async def revoke(
        self, **fields: Unpack[req.EcommerceApplicationRevokeParams]
    ) -> res.EcommerceApplicationRevoked:
        """按业务申请编号撤销二级商户进件申请或按微信支付申请单号撤销二级商户进件申请.

        POST /v3/ecommerce/applyments/out-request-no/{out_request_no}/revoke
        POST /v3/ecommerce/applyments/{applyment_id}/revoke

        Args:
            **fields: EcommerceApplicationRevokeParams 请求字段。

        Returns:
            res.EcommerceApplicationRevoked，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.applications.revokeByOutRequestNo", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.applications.revokeByApplymentId", fields
        )


class PartnerEcommerceAccountApplyCancelWithdrawAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.account.apply_cancel_withdraw 资源."""

    async def validate_cancel(
        self, **fields: Unpack[req.EcommerceCancellationValidateParams]
    ) -> res.EcommerceCancellationEligibility:
        """校验二级商户注销资格并查询实时余额.

        GET /v3/ecommerce/account/apply-cancel-withdraw/validate-cancel/{sub_mchid}

        Args:
            **fields: EcommerceCancellationValidateParams 请求字段。

        Returns:
            res.EcommerceCancellationEligibility，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.cancellations.validate", fields
        )

    async def create(
        self, **fields: Unpack[req.EcommerceCancellationCreateParams]
    ) -> res.EcommerceCancellationCreated:
        """提交二级商户注销或注销提现申请.

        POST /v3/ecommerce/account/apply-cancel-withdraw

        Args:
            **fields: EcommerceCancellationCreateParams 请求字段。

        Returns:
            res.EcommerceCancellationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.cancellations.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceCancellationGetByOutRequestNoParams]
    ) -> res.EcommerceCancellation: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceCancellationGetByApplymentIdParams]
    ) -> res.EcommerceCancellation: ...
    async def get(
        self, **fields: Unpack[req.EcommerceCancellationGetParams]
    ) -> res.EcommerceCancellation:
        """按商户申请单号查询注销提现状态或按微信支付申请单号查询注销提现状态.

        GET /v3/ecommerce/account/apply-cancel-withdraw/out-request-no/{out_request_no}
        GET /v3/ecommerce/account/apply-cancel-withdraw/applyment-id/{applyment_id}

        Args:
            **fields: EcommerceCancellationGetParams 请求字段。

        Returns:
            res.EcommerceCancellation，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.cancellations.getByOutRequestNo", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.cancellations.getByApplymentId", fields
        )


class PartnerEcommerceAccountCancelApplicationsAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.account.cancel_applications 资源."""

    async def create(
        self, **fields: Unpack[req.LegacyCancellationCreateParams]
    ) -> res.LegacyCancellationApplication:
        """旧流程提交二级商户注销申请，新增接入优先使用一体化注销提现.

        POST /v3/ecommerce/account/cancel-applications

        Args:
            **fields: LegacyCancellationCreateParams 请求字段。

        Returns:
            res.LegacyCancellationApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.legacyCancellations.create", fields
        )

    async def get(
        self, **fields: Unpack[req.LegacyCancellationGetParams]
    ) -> res.LegacyCancellationApplication:
        """按原商户注销申请单号查旧流程进度，仅普通服务商.

        GET /v3/ecommerce/account/cancel-applications/out-apply-no/{out_apply_no}

        Args:
            **fields: LegacyCancellationGetParams 请求字段。

        Returns:
            res.LegacyCancellationApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.legacyCancellations.get", fields
        )

    async def media(
        self, **fields: Unpack[req.LegacyCancellationUploadParams]
    ) -> res.LegacyCancellationImage:
        """上传旧版注销申请书图片，签名仅覆盖 file_name 和 file_digest.

        POST /v3/ecommerce/account/cancel-applications/media

        Args:
            **fields: LegacyCancellationUploadParams 请求字段。

        Returns:
            res.LegacyCancellationImage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.legacyCancellations.upload", fields
        )


class PartnerEcommerceAccountAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.account 资源."""

    @cached_property
    def apply_cancel_withdraw(self) -> PartnerEcommerceAccountApplyCancelWithdrawAPI:
        """访问 apply_cancel_withdraw 资源."""
        return self.__dict__.setdefault(
            "apply_cancel_withdraw",
            PartnerEcommerceAccountApplyCancelWithdrawAPI(self._client),
        )

    @cached_property
    def cancel_applications(self) -> PartnerEcommerceAccountCancelApplicationsAPI:
        """访问 cancel_applications 资源."""
        return self.__dict__.setdefault(
            "cancel_applications",
            PartnerEcommerceAccountCancelApplicationsAPI(self._client),
        )


class PartnerEcommerceProfitSharingOrdersAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.profit_sharing.orders 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceSharingCreateParams]
    ) -> res.EcommerceSharingCreated:
        """按平台二级商户和接收方明细请求电商分账.

        POST /v3/ecommerce/profitsharing/orders

        Args:
            **fields: EcommerceSharingCreateParams 请求字段。

        Returns:
            res.EcommerceSharingCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.create", fields
        )

    async def get(
        self, **fields: Unpack[req.EcommerceSharingGetParams]
    ) -> res.EcommerceSharingOrder:
        """查询电商分账或解冻结果，逐笔核对接收方.

        GET /v3/ecommerce/profitsharing/orders

        Args:
            **fields: EcommerceSharingGetParams 请求字段。

        Returns:
            res.EcommerceSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.get", fields
        )

    async def amounts(
        self, **fields: Unpack[req.EcommerceSharingRemainingParams]
    ) -> res.EcommerceSharingRemaining:
        """查询电商订单剩余待分金额.

        GET /v3/ecommerce/profitsharing/orders/{transaction_id}/amounts

        Args:
            **fields: EcommerceSharingRemainingParams 请求字段。

        Returns:
            res.EcommerceSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.remaining", fields
        )


class PartnerEcommerceProfitSharingReturnOrdersAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.profit_sharing.return_orders 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateByOrderIdParams]
    ) -> res.EcommerceSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateByOutOrderNoParams]
    ) -> res.EcommerceSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateParams]
    ) -> res.EcommerceSharingReturn:
        """对已完成且商户接收成功的明细发起电商分账回退.

        POST /v3/ecommerce/profitsharing/returnorders

        Args:
            **fields: EcommerceSharingReturnCreateParams 请求字段。

        Returns:
            res.EcommerceSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.returns.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceSharingReturnGetByOrderIdParams]
    ) -> res.EcommerceSharingReturn: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceSharingReturnGetByOutOrderNoParams]
    ) -> res.EcommerceSharingReturn: ...
    async def get(
        self, **fields: Unpack[req.EcommerceSharingReturnGetParams]
    ) -> res.EcommerceSharingReturn:
        """按原分账单与商户回退单号查询电商分账回退.

        GET /v3/ecommerce/profitsharing/returnorders

        Args:
            **fields: EcommerceSharingReturnGetParams 请求字段。

        Returns:
            res.EcommerceSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.returns.get", fields
        )


class PartnerEcommerceProfitSharingReceiversAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.profit_sharing.receivers 资源."""

    async def add(
        self, **fields: Unpack[req.EcommerceSharingReceiverAddParams]
    ) -> res.EcommerceSharingReceiver:
        """为整个平台添加电商分账接收方.

        POST /v3/ecommerce/profitsharing/receivers/add

        Args:
            **fields: EcommerceSharingReceiverAddParams 请求字段。

        Returns:
            res.EcommerceSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.receivers.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.EcommerceSharingReceiverDeleteParams]
    ) -> res.EcommerceSharingReceiver:
        """从平台共享列表删除电商分账接收方.

        POST /v3/ecommerce/profitsharing/receivers/delete

        Args:
            **fields: EcommerceSharingReceiverDeleteParams 请求字段。

        Returns:
            res.EcommerceSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.receivers.delete", fields
        )


class PartnerEcommerceProfitSharingAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.profit_sharing 资源."""

    @cached_property
    def orders(self) -> PartnerEcommerceProfitSharingOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", PartnerEcommerceProfitSharingOrdersAPI(self._client)
        )

    @cached_property
    def return_orders(self) -> PartnerEcommerceProfitSharingReturnOrdersAPI:
        """访问 return_orders 资源."""
        return self.__dict__.setdefault(
            "return_orders", PartnerEcommerceProfitSharingReturnOrdersAPI(self._client)
        )

    async def finish_order(
        self, **fields: Unpack[req.EcommerceSharingUnfreezeParams]
    ) -> res.EcommerceSharingUnfrozen:
        """以新的分账单号解冻二级商户剩余待分资金.

        POST /v3/ecommerce/profitsharing/finish-order

        Args:
            **fields: EcommerceSharingUnfreezeParams 请求字段。

        Returns:
            res.EcommerceSharingUnfrozen，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.profitSharing.unfreeze", fields
        )

    @cached_property
    def receivers(self) -> PartnerEcommerceProfitSharingReceiversAPI:
        """访问 receivers 资源."""
        return self.__dict__.setdefault(
            "receivers", PartnerEcommerceProfitSharingReceiversAPI(self._client)
        )


class PartnerEcommerceSubsidiesAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.subsidies 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceSubsidyCreateParams]
    ) -> res.EcommerceSubsidy:
        """在支付结算后、分账前请求补差.

        POST /v3/ecommerce/subsidies/create

        Args:
            **fields: EcommerceSubsidyCreateParams 请求字段。

        Returns:
            res.EcommerceSubsidy，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.subsidies.create", fields
        )

    async def return_(
        self, **fields: Unpack[req.EcommerceSubsidyReturnParams]
    ) -> res.EcommerceSubsidyReturn:
        """按原补差单请求补差回退.

        POST /v3/ecommerce/subsidies/return

        Args:
            **fields: EcommerceSubsidyReturnParams 请求字段。

        Returns:
            res.EcommerceSubsidyReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.subsidies.return", fields
        )

    async def cancel(
        self, **fields: Unpack[req.EcommerceSubsidyCancelParams]
    ) -> res.EcommerceSubsidyCanceled:
        """订单发生退款且不再需要补差时取消补差.

        POST /v3/ecommerce/subsidies/cancel

        Args:
            **fields: EcommerceSubsidyCancelParams 请求字段。

        Returns:
            res.EcommerceSubsidyCanceled，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.subsidies.cancel", fields
        )


class PartnerEcommerceRefundsReturnAdvanceAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.refunds.return_advance 资源."""

    async def get(
        self, **fields: Unpack[req.EcommerceRefundAdvanceParams]
    ) -> res.EcommerceRefundAdvanceReturn:
        """查询原垫付退款的回补结果.

        GET /v3/ecommerce/refunds/{refund_id}/return-advance

        Args:
            **fields: EcommerceRefundAdvanceParams 请求字段。

        Returns:
            res.EcommerceRefundAdvanceReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.refunds.getReturnAdvance", fields
        )

    async def create(
        self, **fields: Unpack[req.EcommerceRefundAdvanceParams]
    ) -> res.EcommerceRefundAdvanceReturn:
        """从二级商户回补已垫付的退款至平台账户.

        POST /v3/ecommerce/refunds/{refund_id}/return-advance

        Args:
            **fields: EcommerceRefundAdvanceParams 请求字段。

        Returns:
            res.EcommerceRefundAdvanceReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.refunds.returnAdvance", fields
        )


class PartnerEcommerceRefundsAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.refunds 资源."""

    @overload
    async def apply(
        self, **fields: Unpack[req.EcommerceRefundCreateByOutTradeNoParams]
    ) -> res.EcommerceRefundCreated: ...
    @overload
    async def apply(
        self, **fields: Unpack[req.EcommerceRefundCreateByTransactionIdParams]
    ) -> res.EcommerceRefundCreated: ...
    async def apply(
        self, **fields: Unpack[req.EcommerceRefundCreateParams]
    ) -> res.EcommerceRefundCreated:
        """申请电商退款，实际出资方和最终状态需查单确认.

        POST /v3/ecommerce/refunds/apply

        Args:
            **fields: EcommerceRefundCreateParams 请求字段。

        Returns:
            res.EcommerceRefundCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.refunds.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceRefundGetByRefundIdParams]
    ) -> res.EcommerceRefund: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceRefundGetByOutRefundNoParams]
    ) -> res.EcommerceRefund: ...
    async def get(
        self, **fields: Unpack[req.EcommerceRefundGetParams]
    ) -> res.EcommerceRefund:
        """按微信支付退款单号查询电商退款或按商户退款单号查询电商退款.

        GET /v3/ecommerce/refunds/id/{refund_id}
        GET /v3/ecommerce/refunds/out-refund-no/{out_refund_no}

        Args:
            **fields: EcommerceRefundGetParams 请求字段。

        Returns:
            res.EcommerceRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "refund_id" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.refunds.getByRefundId", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.refunds.getByOutRefundNo", fields
        )

    @cached_property
    def return_advance(self) -> PartnerEcommerceRefundsReturnAdvanceAPI:
        """访问 return_advance 资源."""
        return self.__dict__.setdefault(
            "return_advance", PartnerEcommerceRefundsReturnAdvanceAPI(self._client)
        )

    async def apply_abnormal_refund(
        self, **fields: Unpack[req.EcommerceRefundAbnormalParams]
    ) -> res.EcommerceRefund:
        """对已确认异常的电商退款申请退至用户或商户银行卡.

        POST /v3/ecommerce/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: EcommerceRefundAbnormalParams 请求字段。

        Returns:
            res.EcommerceRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.refunds.applyAbnormal", fields
        )


class PartnerEcommerceFundBalanceAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.fund.balance 资源."""

    async def get(
        self, **fields: Unpack[req.EcommerceBalanceSubMerchantGetParams]
    ) -> res.EcommerceSubMerchantBalance:
        """查询二级商户账户实时余额.

        GET /v3/ecommerce/fund/balance/{sub_mchid}

        Args:
            **fields: EcommerceBalanceSubMerchantGetParams 请求字段。

        Returns:
            res.EcommerceSubMerchantBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.balances.subMerchants.get", fields
        )


class PartnerEcommerceFundWithdrawAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.fund.withdraw 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceWithdrawalSubMerchantCreateParams]
    ) -> res.EcommerceWithdrawalSubMerchantCreated:
        """发起二级商户预约提现并保留原单参数.

        POST /v3/ecommerce/fund/withdraw

        Args:
            **fields: EcommerceWithdrawalSubMerchantCreateParams 请求字段。

        Returns:
            res.EcommerceWithdrawalSubMerchantCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.subMerchants.create", fields
        )

    @overload
    async def get(
        self,
        **fields: Unpack[req.EcommerceWithdrawalSubMerchantGetByOutRequestNoParams],
    ) -> res.EcommerceWithdrawalSubMerchantDetail: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceWithdrawalSubMerchantGetByWithdrawIdParams]
    ) -> res.EcommerceWithdrawalSubMerchantDetail: ...
    async def get(
        self, **fields: Unpack[req.EcommerceWithdrawalSubMerchantGetParams]
    ) -> res.EcommerceWithdrawalSubMerchantDetail:
        """按商户单号查询二级商户预约提现状态或按微信支付单号查询二级商户预约提现状态.

        GET /v3/ecommerce/fund/withdraw/out-request-no/{out_request_no}
        GET /v3/ecommerce/fund/withdraw/{withdraw_id}

        Args:
            **fields: EcommerceWithdrawalSubMerchantGetParams 请求字段。

        Returns:
            res.EcommerceWithdrawalSubMerchantDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.withdrawals.subMerchants.getByOutRequestNo",
                fields,
            )
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.subMerchants.getByWithdrawId", fields
        )


class PartnerEcommerceFundAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.fund 资源."""

    @cached_property
    def balance(self) -> PartnerEcommerceFundBalanceAPI:
        """访问 balance 资源."""
        return self.__dict__.setdefault(
            "balance", PartnerEcommerceFundBalanceAPI(self._client)
        )

    async def end_day_balance(
        self, **fields: Unpack[req.EcommerceBalanceSubMerchantDayEndParams]
    ) -> res.EcommerceSubMerchantDayEndBalance:
        """查询二级商户账户日终余额.

        GET /v3/ecommerce/fund/enddaybalance/{sub_mchid}

        Args:
            **fields: EcommerceBalanceSubMerchantDayEndParams 请求字段。

        Returns:
            res.EcommerceSubMerchantDayEndBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.balances.subMerchants.dayEnd", fields
        )

    @cached_property
    def withdraw(self) -> PartnerEcommerceFundWithdrawAPI:
        """访问 withdraw 资源."""
        return self.__dict__.setdefault(
            "withdraw", PartnerEcommerceFundWithdrawAPI(self._client)
        )


class PartnerEcommerceBillAPI(Resource[AsyncExecutor]):
    """partner.ecommerce.bill 资源."""

    async def fund_flow_bill(
        self, **fields: Unpack[req.EcommerceFundFlowBillParams]
    ) -> res.SubMerchantBill:
        """申请全部二级商户加密资金账单.

        GET /v3/ecommerce/bill/fundflowbill

        Args:
            **fields: EcommerceFundFlowBillParams 请求字段。

        Returns:
            res.SubMerchantBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.bills.subMerchantFundFlow", fields
        )

    async def download(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.ecommerce_bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file(
            "ecommerce_bill", result, path, **limits
        )


class PartnerEcommerceAPI(Resource[AsyncExecutor]):
    """partner.ecommerce 资源."""

    @cached_property
    def applyments(self) -> PartnerEcommerceApplymentsAPI:
        """访问 applyments 资源."""
        return self.__dict__.setdefault(
            "applyments", PartnerEcommerceApplymentsAPI(self._client)
        )

    @cached_property
    def account(self) -> PartnerEcommerceAccountAPI:
        """访问 account 资源."""
        return self.__dict__.setdefault(
            "account", PartnerEcommerceAccountAPI(self._client)
        )

    async def subject_sub_merchants(
        self, **fields: Unpack[req.EcommerceSubjectListParams]
    ) -> res.EcommerceSubjectList:
        """按主体类型和证件号码分页查询子商户列表.

        GET /v3/ecommerce/subject-sub-merchants

        Args:
            **fields: EcommerceSubjectListParams 请求字段。

        Returns:
            res.EcommerceSubjectList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.subjects.listSubMerchants", fields
        )

    @cached_property
    def profit_sharing(self) -> PartnerEcommerceProfitSharingAPI:
        """访问 profit_sharing 资源."""
        return self.__dict__.setdefault(
            "profit_sharing", PartnerEcommerceProfitSharingAPI(self._client)
        )

    @cached_property
    def subsidies(self) -> PartnerEcommerceSubsidiesAPI:
        """访问 subsidies 资源."""
        return self.__dict__.setdefault(
            "subsidies", PartnerEcommerceSubsidiesAPI(self._client)
        )

    @cached_property
    def refunds(self) -> PartnerEcommerceRefundsAPI:
        """访问 refunds 资源."""
        return self.__dict__.setdefault(
            "refunds", PartnerEcommerceRefundsAPI(self._client)
        )

    @cached_property
    def fund(self) -> PartnerEcommerceFundAPI:
        """访问 fund 资源."""
        return self.__dict__.setdefault("fund", PartnerEcommerceFundAPI(self._client))

    @cached_property
    def bill(self) -> PartnerEcommerceBillAPI:
        """访问 bill 资源."""
        return self.__dict__.setdefault("bill", PartnerEcommerceBillAPI(self._client))
