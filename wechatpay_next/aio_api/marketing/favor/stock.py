"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerStockAPI", "StockAPI"]


class PartnerStockAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.favor.stock 业务接口."""

    _client_type = PartnerClient

    async def apply_refund_flow(
        self, **fields: Unpack[req.FavorFlowParams]
    ) -> res.FavorFlow:
        """申请批次退款明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/refund-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.flows.refund", fields
        )

    async def apply_use_flow(
        self, **fields: Unpack[req.FavorFlowParams]
    ) -> res.FavorFlow:
        """申请批次核销明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/use-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.flows.use", fields
        )

    async def create(
        self, **fields: Unpack[req.FavorStockCreateParams]
    ) -> res.FavorStockCreated:
        """创建代金券批次.

        POST /v3/marketing/favor/coupon-stocks

        Args:
            **fields: FavorStockCreateParams 请求字段。

        Returns:
            res.FavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.create", fields
        )

    async def list(
        self, **fields: Unpack[req.FavorStockListParams]
    ) -> res.FavorStockPage:
        """条件查询批次列表.

        GET /v3/marketing/favor/stocks

        Args:
            **fields: FavorStockListParams 请求字段。

        Returns:
            res.FavorStockPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.list", fields
        )

    async def list_items(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockItems:
        """查询代金券可用单品.

        GET /v3/marketing/favor/stocks/{stock_id}/items

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockItems，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.items", fields
        )

    async def list_merchants(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockMerchants:
        """查询代金券可用商户.

        GET /v3/marketing/favor/stocks/{stock_id}/merchants

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockMerchants，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.merchants", fields
        )

    async def pause(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockPaused:
        """暂停代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/pause

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockPaused，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.pause", fields
        )

    async def query(self, **fields: Unpack[req.FavorStockParams]) -> res.FavorStock:
        """查询批次详情.

        GET /v3/marketing/favor/stocks/{stock_id}

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.get", fields
        )

    async def restart(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockRestarted:
        """重启代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/restart

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockRestarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.restart", fields
        )

    async def start(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockStarted:
        """激活代金券批次，预充值批次将锁定营销资金.

        POST /v3/marketing/favor/stocks/{stock_id}/start

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockStarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.stocks.start", fields
        )

    async def download(
        self, result: res.FavorFlow, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.favor_flow(result, **limits)

    async def download_to_file(
        self,
        result: res.FavorFlow,
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file(
            "favor_flow", result, path, **limits
        )


class StockAPI(Resource[Client]):
    """普通商户的 marketing.favor.stock 业务接口."""

    _client_type = Client

    async def apply_refund_flow(
        self, **fields: Unpack[req.FavorFlowParams]
    ) -> res.FavorFlow:
        """申请批次退款明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/refund-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.flows.refund", fields)

    async def apply_use_flow(
        self, **fields: Unpack[req.FavorFlowParams]
    ) -> res.FavorFlow:
        """申请批次核销明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/use-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.flows.use", fields)

    async def create(
        self, **fields: Unpack[req.FavorStockCreateParams]
    ) -> res.FavorStockCreated:
        """创建代金券批次.

        POST /v3/marketing/favor/coupon-stocks

        Args:
            **fields: FavorStockCreateParams 请求字段。

        Returns:
            res.FavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.create", fields)

    async def list(
        self, **fields: Unpack[req.FavorStockListParams]
    ) -> res.FavorStockPage:
        """条件查询批次列表.

        GET /v3/marketing/favor/stocks

        Args:
            **fields: FavorStockListParams 请求字段。

        Returns:
            res.FavorStockPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.list", fields)

    async def list_items(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockItems:
        """查询代金券可用单品.

        GET /v3/marketing/favor/stocks/{stock_id}/items

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockItems，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.items", fields)

    async def list_merchants(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockMerchants:
        """查询代金券可用商户.

        GET /v3/marketing/favor/stocks/{stock_id}/merchants

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockMerchants，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.favor.stocks.merchants", fields
        )

    async def pause(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockPaused:
        """暂停代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/pause

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockPaused，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.pause", fields)

    async def query(self, **fields: Unpack[req.FavorStockParams]) -> res.FavorStock:
        """查询批次详情.

        GET /v3/marketing/favor/stocks/{stock_id}

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.get", fields)

    async def restart(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockRestarted:
        """重启代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/restart

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockRestarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.restart", fields)

    async def start(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockStarted:
        """激活代金券批次，预充值批次将锁定营销资金.

        POST /v3/marketing/favor/stocks/{stock_id}/start

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockStarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.stocks.start", fields)

    async def download(
        self, result: res.FavorFlow, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.favor_flow(result, **limits)

    async def download_to_file(
        self,
        result: res.FavorFlow,
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file(
            "favor_flow", result, path, **limits
        )
