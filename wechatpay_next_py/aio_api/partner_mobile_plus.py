"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMobilePlusContractAPI(Resource[AsyncExecutor]):
    """partner.mobile_plus.contract 资源."""

    @overload
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignByOpenidParams]
    ) -> res.MobilePlusPresignToken: ...
    @overload
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignBySubOpenidParams]
    ) -> res.MobilePlusPresignToken: ...
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignParams]
    ) -> res.MobilePlusPresignToken:
        """申请高速手机+预签约，仅开放小程序签约.

        POST /v3/mobileplus/contract/presign

        Args:
            **fields: PartnerMobilePlusPresignParams 请求字段。

        Returns:
            res.MobilePlusPresignToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.contracts.presign", fields
        )

    async def query_contract_by_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetParams]
    ) -> res.PartnerMobilePlusContract:
        """按微信协议号查约，须核对本地签约记录.

        GET /v3/mobileplus/contract/querycontractbycontractno

        Args:
            **fields: MobilePlusContractGetParams 请求字段。

        Returns:
            res.PartnerMobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.contracts.get", fields
        )

    async def query_contract_by_out_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetByOutContractNoParams]
    ) -> res.PartnerMobilePlusContract:
        """按方案和商户签约号查约，须传签约用户 OpenID.

        GET /v3/mobileplus/contract/querycontractbyoutcontractno

        Args:
            **fields: MobilePlusContractGetByOutContractNoParams 请求字段。

        Returns:
            res.PartnerMobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.contracts.getByOutContractNo", fields
        )

    async def terminate_contract(
        self, **fields: Unpack[req.PartnerMobilePlusTerminateParams]
    ) -> res.MobilePlusTermination:
        """发起高速手机+解约，解约中须查证，禁止循环重试.

        POST /v3/mobileplus/contract/terminatecontract

        Args:
            **fields: PartnerMobilePlusTerminateParams 请求字段。

        Returns:
            res.MobilePlusTermination，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.contracts.terminate", fields
        )


class PartnerMobilePlusOrdersAPI(Resource[AsyncExecutor]):
    """partner.mobile_plus.orders 资源."""

    async def create(
        self, **fields: Unpack[req.PartnerMobilePlusOrderCreateParams]
    ) -> res.PartnerMobilePlusOrderAcceptance:
        """提交高速手机+异步代扣，受理后用原单号查证.

        POST /v3/mobileplus/orders

        Args:
            **fields: PartnerMobilePlusOrderCreateParams 请求字段。

        Returns:
            res.PartnerMobilePlusOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.orders.create", fields
        )

    async def get(
        self, **fields: Unpack[req.PartnerMobilePlusOrderGetParams]
    ) -> res.PartnerMobilePlusOrder:
        """按商户订单号查询高速手机+代扣结果.

        GET /v3/mobileplus/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: PartnerMobilePlusOrderGetParams 请求字段。

        Returns:
            res.PartnerMobilePlusOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.mobilePlus.orders.get", fields)


class PartnerMobilePlusAPI(Resource[AsyncExecutor]):
    """partner.mobile_plus 资源."""

    @cached_property
    def contract(self) -> PartnerMobilePlusContractAPI:
        """访问 contract 资源."""
        return self.__dict__.setdefault(
            "contract", PartnerMobilePlusContractAPI(self._client)
        )

    @cached_property
    def orders(self) -> PartnerMobilePlusOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", PartnerMobilePlusOrdersAPI(self._client)
        )
