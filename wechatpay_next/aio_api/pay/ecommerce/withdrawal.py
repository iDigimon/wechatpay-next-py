"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerWithdrawalAPI"]


class PartnerWithdrawalAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.withdrawal 业务接口."""

    _client_type = PartnerClient

    async def apply_exception_file(
        self, **fields: Unpack[req.EcommerceExceptionBillParams]
    ) -> res.Bill:
        """申请平台与二级商户提现异常文件.

        GET /v3/merchant/fund/withdraw/bill-type/{bill_type}

        Args:
            **fields: EcommerceExceptionBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.bills.withdrawalExceptions", fields
        )

    async def create_day_end(
        self, **fields: Unpack[req.EcommerceWithdrawalDayEndCreateParams]
    ) -> res.EcommerceWithdrawalDayEndDetail:
        """发起二级商户按日终余额预约提现并保留原单参数.

        POST /v3/platsolution/ecommerce/withdraw/day-end-balance-withdraw

        Args:
            **fields: EcommerceWithdrawalDayEndCreateParams 请求字段。

        Returns:
            res.EcommerceWithdrawalDayEndDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.dayEnd.create", fields
        )

    async def create_platform(
        self, **fields: Unpack[req.EcommerceWithdrawalCreateParams]
    ) -> res.EcommerceWithdrawalCreated:
        """发起平台预约提现并保留原单参数.

        POST /v3/merchant/fund/withdraw

        Args:
            **fields: EcommerceWithdrawalCreateParams 请求字段。

        Returns:
            res.EcommerceWithdrawalCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.create", fields
        )

    async def create_sub_merchant(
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.subMerchants.create", fields
        )

    async def query_day_end(
        self, **fields: Unpack[req.EcommerceWithdrawalDayEndGetParams]
    ) -> res.EcommerceWithdrawalDayEndDetail:
        """按商户单号查询二级商户按日终余额预约提现状态.

        GET /v3/platsolution/ecommerce/withdraw/day-end-balance-withdraw/out-request-no/{out_request_no}

        Args:
            **fields: EcommerceWithdrawalDayEndGetParams 请求字段。

        Returns:
            res.EcommerceWithdrawalDayEndDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.dayEnd.get", fields
        )

    @overload
    async def query_platform(
        self, **fields: Unpack[req.EcommerceWithdrawalGetByOutRequestNoParams]
    ) -> res.EcommerceWithdrawalDetail: ...
    @overload
    async def query_platform(
        self, **fields: Unpack[req.EcommerceWithdrawalGetByWithdrawIdParams]
    ) -> res.EcommerceWithdrawalDetail: ...
    async def query_platform(
        self, **fields: Unpack[req.EcommerceWithdrawalGetParams]
    ) -> res.EcommerceWithdrawalDetail:
        """按商户单号查询平台预约提现状态或按微信支付单号查询平台预约提现状态.

        GET /v3/merchant/fund/withdraw/out-request-no/{out_request_no}
        GET /v3/merchant/fund/withdraw/withdraw-id/{withdraw_id}

        Args:
            **fields: EcommerceWithdrawalGetParams 请求字段。

        Returns:
            res.EcommerceWithdrawalDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.withdrawals.getByOutRequestNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.getByWithdrawId", fields
        )

    @overload
    async def query_sub_merchant(
        self,
        **fields: Unpack[req.EcommerceWithdrawalSubMerchantGetByOutRequestNoParams],
    ) -> res.EcommerceWithdrawalSubMerchantDetail: ...
    @overload
    async def query_sub_merchant(
        self, **fields: Unpack[req.EcommerceWithdrawalSubMerchantGetByWithdrawIdParams]
    ) -> res.EcommerceWithdrawalSubMerchantDetail: ...
    async def query_sub_merchant(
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
            return await self._client._aexecute(
                "v3.partner.ecommerce.withdrawals.subMerchants.getByOutRequestNo",
                fields,
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.withdrawals.subMerchants.getByWithdrawId", fields
        )
