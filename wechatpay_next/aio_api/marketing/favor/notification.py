"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["NotificationAPI", "PartnerNotificationAPI"]


class NotificationAPI(Resource[Client]):
    """普通商户的 marketing.favor.notification 业务接口."""

    _client_type = Client

    async def query(
        self, **fields: Unpack[req.FavorCallbackGetParams]
    ) -> res.FavorCallback:
        """查询代金券消息通知地址.

        GET /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackGetParams 请求字段。

        Returns:
            res.FavorCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.callbacks.get", fields)

    async def set(
        self, **fields: Unpack[req.FavorCallbackSetParams]
    ) -> res.FavorCallbackUpdated:
        """设置代金券核销通知地址和回传 OpenID 的应用.

        POST /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackSetParams 请求字段。

        Returns:
            res.FavorCallbackUpdated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.callbacks.set", fields)


class PartnerNotificationAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.favor.notification 业务接口."""

    _client_type = PartnerClient

    async def query(
        self, **fields: Unpack[req.FavorCallbackGetParams]
    ) -> res.FavorCallback:
        """查询代金券消息通知地址.

        GET /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackGetParams 请求字段。

        Returns:
            res.FavorCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.callbacks.get", fields
        )

    async def set(
        self, **fields: Unpack[req.FavorCallbackSetParams]
    ) -> res.FavorCallbackUpdated:
        """设置代金券核销通知地址和回传 OpenID 的应用.

        POST /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackSetParams 请求字段。

        Returns:
            res.FavorCallbackUpdated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.callbacks.set", fields
        )
