"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["NotificationAPI", "PartnerNotificationAPI"]


class NotificationAPI(Resource[Client]):
    """普通商户的 merchant.service.notification 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """创建投诉通知回调地址.

        POST /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.complaints.notifications.create", fields
        )

    async def delete(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> None:
        """删除投诉通知回调地址.

        DELETE /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.complaints.notifications.delete", fields
        )

    async def query(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> res.ComplaintNotificationAddress:
        """查询投诉通知回调地址.

        GET /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.complaints.notifications.get", fields)

    async def update(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """更新投诉通知回调地址.

        PUT /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.complaints.notifications.update", fields
        )


class PartnerNotificationAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.service.notification 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """创建投诉通知回调地址.

        POST /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.notifications.create", fields
        )

    async def delete(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> None:
        """删除投诉通知回调地址.

        DELETE /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.notifications.delete", fields
        )

    async def query(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> res.ComplaintNotificationAddress:
        """查询投诉通知回调地址.

        GET /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.notifications.get", fields
        )

    async def update(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """更新投诉通知回调地址.

        PUT /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.notifications.update", fields
        )
