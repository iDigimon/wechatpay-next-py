"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantMobilePlusContractAPI(Resource[AsyncExecutor]):
    """merchant.mobile_plus.contract 资源."""

    async def presign(
        self, **fields: Unpack[req.MobilePlusPresignParams]
    ) -> res.MobilePlusPresignToken:
        """申请高速手机+预签约，仅开放小程序签约.

        POST /v3/mobileplus/contract/presign

        Args:
            **fields: MobilePlusPresignParams 请求字段。

        Returns:
            res.MobilePlusPresignToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.contracts.presign", fields)

    async def query_contract_by_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetParams]
    ) -> res.MobilePlusContract:
        """按微信协议号查约，须核对本地签约记录.

        GET /v3/mobileplus/contract/querycontractbycontractno

        Args:
            **fields: MobilePlusContractGetParams 请求字段。

        Returns:
            res.MobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.contracts.get", fields)

    async def query_contract_by_out_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetByOutContractNoParams]
    ) -> res.MobilePlusContract:
        """按方案和商户签约号查约，须传签约用户 OpenID.

        GET /v3/mobileplus/contract/querycontractbyoutcontractno

        Args:
            **fields: MobilePlusContractGetByOutContractNoParams 请求字段。

        Returns:
            res.MobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.mobilePlus.contracts.getByOutContractNo", fields
        )

    async def terminate_contract(
        self, **fields: Unpack[req.MobilePlusTerminateParams]
    ) -> res.MobilePlusTermination:
        """发起高速手机+解约，解约中须查证，禁止循环重试.

        POST /v3/mobileplus/contract/terminatecontract

        Args:
            **fields: MobilePlusTerminateParams 请求字段。

        Returns:
            res.MobilePlusTermination，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.contracts.terminate", fields)


class MerchantMobilePlusOrdersAPI(Resource[AsyncExecutor]):
    """merchant.mobile_plus.orders 资源."""

    async def create(
        self, **fields: Unpack[req.MobilePlusOrderCreateParams]
    ) -> res.MobilePlusOrderAcceptance:
        """提交高速手机+异步代扣，受理后用原单号查证.

        POST /v3/mobileplus/orders

        Args:
            **fields: MobilePlusOrderCreateParams 请求字段。

        Returns:
            res.MobilePlusOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.orders.create", fields)

    async def get(
        self, **fields: Unpack[req.MobilePlusOrderGetParams]
    ) -> res.MobilePlusOrder:
        """按商户订单号查询高速手机+代扣结果.

        GET /v3/mobileplus/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: MobilePlusOrderGetParams 请求字段。

        Returns:
            res.MobilePlusOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.orders.get", fields)


class MerchantMobilePlusAPI(Resource[AsyncExecutor]):
    """merchant.mobile_plus 资源."""

    @cached_property
    def contract(self) -> MerchantMobilePlusContractAPI:
        """访问 contract 资源."""
        return self.__dict__.setdefault(
            "contract", MerchantMobilePlusContractAPI(self._client)
        )

    @cached_property
    def orders(self) -> MerchantMobilePlusOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", MerchantMobilePlusOrdersAPI(self._client)
        )
