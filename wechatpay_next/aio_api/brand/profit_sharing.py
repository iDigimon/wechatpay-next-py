"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerProfitSharingAPI"]


class PartnerProfitSharingAPI(Resource[PartnerClient]):
    """合作伙伴的 brand.profit_sharing 业务接口."""

    _client_type = PartnerClient

    async def add_receiver(
        self, **fields: Unpack[req.BrandSharingReceiverAddParams]
    ) -> res.BrandSharingReceiver:
        """按品牌添加接收方，名称由 SDK 加密.

        POST /v3/brand/profitsharing/receivers/add

        Args:
            **fields: BrandSharingReceiverAddParams 请求字段。

        Returns:
            res.BrandSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.receivers.add", fields
        )

    async def create(
        self, **fields: Unpack[req.BrandSharingCreateParams]
    ) -> res.BrandSharingCreated:
        """申请品牌连锁分账，接收方姓名由 SDK 加密.

        POST /v3/brand/profitsharing/orders

        Args:
            **fields: BrandSharingCreateParams 请求字段。

        Returns:
            res.BrandSharingCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.create", fields
        )

    @overload
    async def create_return(
        self, **fields: Unpack[req.BrandSharingReturnCreateByOrderIdParams]
    ) -> res.BrandSharingReturn: ...
    @overload
    async def create_return(
        self, **fields: Unpack[req.BrandSharingReturnCreateByOutOrderNoParams]
    ) -> res.BrandSharingReturn: ...
    async def create_return(
        self, **fields: Unpack[req.BrandSharingReturnCreateParams]
    ) -> res.BrandSharingReturn:
        """向商户号接收方申请品牌分账回退.

        POST /v3/brand/profitsharing/returnorders

        Args:
            **fields: BrandSharingReturnCreateParams 请求字段。

        Returns:
            res.BrandSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.returns.create", fields
        )

    async def delete_receiver(
        self, **fields: Unpack[req.BrandSharingReceiverDeleteParams]
    ) -> res.BrandSharingReceiver:
        """从品牌主接收方列表移除接收方.

        POST /v3/brand/profitsharing/receivers/delete

        Args:
            **fields: BrandSharingReceiverDeleteParams 请求字段。

        Returns:
            res.BrandSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.receivers.delete", fields
        )

    async def query(
        self, **fields: Unpack[req.BrandSharingGetParams]
    ) -> res.BrandSharingOrder:
        """按收款商户、微信订单号与商户分账单号查询品牌分账或解冻.

        GET /v3/brand/profitsharing/orders

        Args:
            **fields: BrandSharingGetParams 请求字段。

        Returns:
            res.BrandSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.get", fields
        )

    async def query_config(
        self, **fields: Unpack[req.BrandSharingRatioParams]
    ) -> res.BrandSharingRatio:
        """查询品牌最大分账比例，单位万分之一.

        GET /v3/brand/profitsharing/brand-configs/{brand_mchid}

        Args:
            **fields: BrandSharingRatioParams 请求字段。

        Returns:
            res.BrandSharingRatio，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.maxRatio", fields
        )

    async def query_remaining_amount(
        self, **fields: Unpack[req.BrandSharingRemainingParams]
    ) -> res.BrandSharingRemaining:
        """查询品牌订单剩余可分金额，单位分.

        GET /v3/brand/profitsharing/orders/{transaction_id}/amounts

        Args:
            **fields: BrandSharingRemainingParams 请求字段。

        Returns:
            res.BrandSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.remaining", fields
        )

    @overload
    async def query_return(
        self, **fields: Unpack[req.BrandSharingReturnGetByOrderIdParams]
    ) -> res.BrandSharingReturn: ...
    @overload
    async def query_return(
        self, **fields: Unpack[req.BrandSharingReturnGetByOutOrderNoParams]
    ) -> res.BrandSharingReturn: ...
    async def query_return(
        self, **fields: Unpack[req.BrandSharingReturnGetParams]
    ) -> res.BrandSharingReturn:
        """按原分账单号与商户回退单号查询品牌回退.

        GET /v3/brand/profitsharing/returnorders

        Args:
            **fields: BrandSharingReturnGetParams 请求字段。

        Returns:
            res.BrandSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.returns.get", fields
        )

    async def unfreeze(
        self, **fields: Unpack[req.BrandSharingUnfreezeParams]
    ) -> res.BrandSharingUnfrozen:
        """按新的商户分账单号解冻剩余资金.

        POST /v3/brand/profitsharing/finish-order

        Args:
            **fields: BrandSharingUnfreezeParams 请求字段。

        Returns:
            res.BrandSharingUnfrozen，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.profitSharing.unfreeze", fields
        )
