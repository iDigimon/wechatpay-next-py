"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMerchantMediaAPI(Resource[AsyncExecutor]):
    """partner.merchant.media 资源."""

    async def upload(
        self, **fields: Unpack[req.PartnerMediaUploadParams]
    ) -> res.PartnerMedia:
        """上传图片或 PDF.

        POST /v3/merchant/media/upload

        Args:
            **fields: PartnerMediaUploadParams 请求字段。

        Returns:
            res.PartnerMedia，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.media.upload", fields)

    async def video_upload(
        self, **fields: Unpack[req.PartnerMediaUploadParams]
    ) -> res.PartnerMedia:
        """上传视频.

        POST /v3/merchant/media/video_upload

        Args:
            **fields: PartnerMediaUploadParams 请求字段。

        Returns:
            res.PartnerMedia，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.media.uploadVideo", fields)


class PartnerMerchantFundBalanceAPI(Resource[AsyncExecutor]):
    """partner.merchant.fund.balance 资源."""

    async def get(
        self, **fields: Unpack[req.EcommerceBalanceGetParams]
    ) -> res.EcommerceBalance:
        """查询平台账户实时余额.

        GET /v3/merchant/fund/balance/{account_type}

        Args:
            **fields: EcommerceBalanceGetParams 请求字段。

        Returns:
            res.EcommerceBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.ecommerce.balances.get", fields)


class PartnerMerchantFundWithdrawAPI(Resource[AsyncExecutor]):
    """partner.merchant.fund.withdraw 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceWithdrawalGetByOutRequestNoParams]
    ) -> res.EcommerceWithdrawalDetail: ...
    @overload
    async def get(
        self, **fields: Unpack[req.EcommerceWithdrawalGetByWithdrawIdParams]
    ) -> res.EcommerceWithdrawalDetail: ...
    async def get(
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
            return await self._client._execute(
                "v3.partner.ecommerce.withdrawals.getByOutRequestNo", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.getByWithdrawId", fields
        )

    async def bill_type(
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
        return await self._client._execute(
            "v3.partner.ecommerce.bills.withdrawalExceptions", fields
        )


class PartnerMerchantFundAPI(Resource[AsyncExecutor]):
    """partner.merchant.fund 资源."""

    @cached_property
    def balance(self) -> PartnerMerchantFundBalanceAPI:
        """访问 balance 资源."""
        return self.__dict__.setdefault(
            "balance", PartnerMerchantFundBalanceAPI(self._client)
        )

    async def day_end_balance(
        self, **fields: Unpack[req.EcommerceBalanceDayEndParams]
    ) -> res.EcommerceBalance:
        """查询平台账户日终余额.

        GET /v3/merchant/fund/dayendbalance/{account_type}

        Args:
            **fields: EcommerceBalanceDayEndParams 请求字段。

        Returns:
            res.EcommerceBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.balances.dayEnd", fields
        )

    @cached_property
    def withdraw(self) -> PartnerMerchantFundWithdrawAPI:
        """访问 withdraw 资源."""
        return self.__dict__.setdefault(
            "withdraw", PartnerMerchantFundWithdrawAPI(self._client)
        )


class PartnerMerchantAPI(Resource[AsyncExecutor]):
    """partner.merchant 资源."""

    @cached_property
    def media(self) -> PartnerMerchantMediaAPI:
        """访问 media 资源."""
        return self.__dict__.setdefault("media", PartnerMerchantMediaAPI(self._client))

    @cached_property
    def fund(self) -> PartnerMerchantFundAPI:
        """访问 fund 资源."""
        return self.__dict__.setdefault("fund", PartnerMerchantFundAPI(self._client))
