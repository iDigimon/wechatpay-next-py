"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI", "PartnerOrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 profit_sharing.order 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.ProfitSharingCreateParams]
    ) -> res.ProfitSharingOrder:
        """按接收方明细请求分账.

        POST /v3/profitsharing/orders

        Args:
            **fields: ProfitSharingCreateParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.create", fields)

    async def query(
        self, **fields: Unpack[req.ProfitSharingGetParams]
    ) -> res.ProfitSharingOrder:
        """查询分账或解冻结果.

        GET /v3/profitsharing/orders/{out_order_no}

        Args:
            **fields: ProfitSharingGetParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.get", fields)

    async def query_remaining_amount(
        self, **fields: Unpack[req.ProfitSharingRemainingParams]
    ) -> res.ProfitSharingRemaining:
        """查询订单剩余待分金额.

        GET /v3/profitsharing/transactions/{transaction_id}/amounts

        Args:
            **fields: ProfitSharingRemainingParams 请求字段。

        Returns:
            res.ProfitSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.remaining", fields)

    async def unfreeze(
        self, **fields: Unpack[req.ProfitSharingUnfreezeParams]
    ) -> res.ProfitSharingOrder:
        """解冻订单剩余待分资金.

        POST /v3/profitsharing/orders/unfreeze

        Args:
            **fields: ProfitSharingUnfreezeParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.unfreeze", fields)


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 profit_sharing.order 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingCreateParams]
    ) -> res.PartnerProfitSharingOrder:
        """按接收方明细请求分账.

        POST /v3/profitsharing/orders

        Args:
            **fields: PartnerProfitSharingCreateParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.profitSharing.create", fields)

    async def query(
        self, **fields: Unpack[req.PartnerProfitSharingGetParams]
    ) -> res.PartnerProfitSharingOrder:
        """查询分账或解冻结果.

        GET /v3/profitsharing/orders/{out_order_no}

        Args:
            **fields: PartnerProfitSharingGetParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.profitSharing.get", fields)

    async def query_merchant_config(
        self, **fields: Unpack[req.ProfitSharingMaxRatioParams]
    ) -> res.ProfitSharingMaxRatio:
        """查询特约商户最大分账比例.

        GET /v3/profitsharing/merchant-configs/{sub_mchid}

        Args:
            **fields: ProfitSharingMaxRatioParams 请求字段。

        Returns:
            res.ProfitSharingMaxRatio，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.profitSharing.maxRatio", fields)

    async def query_remaining_amount(
        self, **fields: Unpack[req.ProfitSharingRemainingParams]
    ) -> res.ProfitSharingRemaining:
        """查询订单剩余待分金额.

        GET /v3/profitsharing/transactions/{transaction_id}/amounts

        Args:
            **fields: ProfitSharingRemainingParams 请求字段。

        Returns:
            res.ProfitSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.profitSharing.remaining", fields
        )

    async def unfreeze(
        self, **fields: Unpack[req.PartnerProfitSharingUnfreezeParams]
    ) -> res.PartnerProfitSharingOrder:
        """解冻订单剩余待分资金.

        POST /v3/profitsharing/orders/unfreeze

        Args:
            **fields: PartnerProfitSharingUnfreezeParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.profitSharing.unfreeze", fields)
