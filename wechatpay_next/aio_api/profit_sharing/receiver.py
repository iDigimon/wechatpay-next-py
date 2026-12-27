"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerReceiverAPI", "ReceiverAPI"]


class PartnerReceiverAPI(Resource[PartnerClient]):
    """合作伙伴的 profit_sharing.receiver 业务接口."""

    _client_type = PartnerClient

    async def add(
        self, **fields: Unpack[req.PartnerProfitSharingReceiverAddParams]
    ) -> res.PartnerProfitSharingReceiverAddResponse:
        """为特约商户添加分账接收方.

        POST /v3/profitsharing/receivers/add

        Args:
            **fields: PartnerProfitSharingReceiverAddParams 请求字段。

        Returns:
            res.PartnerProfitSharingReceiverAddResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.profitSharing.receivers.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.PartnerProfitSharingReceiverDeleteParams]
    ) -> res.PartnerProfitSharingReceiverDeleteResponse:
        """为特约商户删除分账接收方.

        POST /v3/profitsharing/receivers/delete

        Args:
            **fields: PartnerProfitSharingReceiverDeleteParams 请求字段。

        Returns:
            res.PartnerProfitSharingReceiverDeleteResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.profitSharing.receivers.delete", fields
        )


class ReceiverAPI(Resource[Client]):
    """普通商户的 profit_sharing.receiver 业务接口."""

    _client_type = Client

    async def add(
        self, **fields: Unpack[req.ProfitSharingReceiverAddParams]
    ) -> res.ProfitSharingReceiverAddResponse:
        """添加分账接收方.

        POST /v3/profitsharing/receivers/add

        Args:
            **fields: ProfitSharingReceiverAddParams 请求字段。

        Returns:
            res.ProfitSharingReceiverAddResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.receivers.add", fields)

    async def delete(
        self, **fields: Unpack[req.ProfitSharingReceiverDeleteParams]
    ) -> res.ProfitSharingReceiverDeleteResponse:
        """删除分账接收方.

        POST /v3/profitsharing/receivers/delete

        Args:
            **fields: ProfitSharingReceiverDeleteParams 请求字段。

        Returns:
            res.ProfitSharingReceiverDeleteResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.receivers.delete", fields)
