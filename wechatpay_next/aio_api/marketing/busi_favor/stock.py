"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerStockAPI", "StockAPI"]


class PartnerStockAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.busi_favor.stock 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PartnerBusiFavorStockCreateParams]
    ) -> res.BusiFavorStockCreated:
        """创建商家券批次，保留商户请求单号.

        POST /v3/marketing/busifavor/stocks

        Args:
            **fields: PartnerBusiFavorStockCreateParams 请求字段。

        Returns:
            res.BusiFavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.busiFavor.stocks.create", fields
        )


class StockAPI(Resource[Client]):
    """普通商户的 marketing.busi_favor.stock 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.BusiFavorStockCreateParams]
    ) -> res.BusiFavorStockCreated:
        """创建商家券批次，保留商户请求单号.

        POST /v3/marketing/busifavor/stocks

        Args:
            **fields: BusiFavorStockCreateParams 请求字段。

        Returns:
            res.BusiFavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.busiFavor.stocks.create", fields
        )
