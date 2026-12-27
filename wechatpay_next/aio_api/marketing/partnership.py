"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerPartnershipAPI", "PartnershipAPI"]


class PartnerPartnershipAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.partnership 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.MarketingPartnershipBuildParams]
    ) -> res.MarketingPartnership:
        """建立营销合作关系，使用唯一的 Idempotency-Key.

        POST /v3/marketing/partnerships/build

        Args:
            **fields: MarketingPartnershipBuildParams 请求字段。

        Returns:
            res.MarketingPartnership，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.partnerships.build", fields
        )

    async def list(
        self, **fields: Unpack[req.MarketingPartnershipListParams]
    ) -> res.MarketingPartnershipPage:
        """按批次及合作方查询营销合作关系.

        GET /v3/marketing/partnerships

        Args:
            **fields: MarketingPartnershipListParams 请求字段。

        Returns:
            res.MarketingPartnershipPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.partnerships.list", fields
        )


class PartnershipAPI(Resource[Client]):
    """普通商户的 marketing.partnership 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.MarketingPartnershipBuildParams]
    ) -> res.MarketingPartnership:
        """建立营销合作关系，使用唯一的 Idempotency-Key.

        POST /v3/marketing/partnerships/build

        Args:
            **fields: MarketingPartnershipBuildParams 请求字段。

        Returns:
            res.MarketingPartnership，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.partnerships.build", fields)

    async def list(
        self, **fields: Unpack[req.MarketingPartnershipListParams]
    ) -> res.MarketingPartnershipPage:
        """按批次及合作方查询营销合作关系.

        GET /v3/marketing/partnerships

        Args:
            **fields: MarketingPartnershipListParams 请求字段。

        Returns:
            res.MarketingPartnershipPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.partnerships.list", fields)
