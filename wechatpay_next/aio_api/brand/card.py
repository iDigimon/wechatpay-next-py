"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerCardAPI"]


class PartnerCardAPI(Resource[PartnerClient]):
    """合作伙伴的 brand.card 业务接口."""

    _client_type = PartnerClient

    @overload
    async def cancel(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardCancellation: ...
    @overload
    async def cancel(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardCancellation: ...
    async def cancel(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardCancellation:
        """撤销尚未发布的商家名片配置申请.

        POST /v3/brand/card/card-configs/cancel-applyment

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardCancellation，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.cancel", fields)

    async def cancel_link(
        self, **fields: Unpack[req.BrandCardLinkGetParams]
    ) -> res.BrandCardLinkCanceled:
        """撤销交易连接名片规则申请.

        POST /v3/brand/card/card-links/cancel-applyment

        Args:
            **fields: BrandCardLinkGetParams 请求字段。

        Returns:
            res.BrandCardLinkCanceled，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.cards.links.cancel", fields
        )

    async def create(
        self, **fields: Unpack[req.BrandCardCreateParams]
    ) -> res.BrandCardPreview:
        """提交商家名片全量配置并获取预览链接.

        POST /v3/brand/card/card-configs

        Args:
            **fields: BrandCardCreateParams 请求字段。

        Returns:
            res.BrandCardPreview，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.create", fields)

    async def create_link(
        self, **fields: Unpack[req.BrandCardLinkCreateParams]
    ) -> res.BrandCardLinkCreated:
        """申请按交易场景连接商家名片.

        POST /v3/brand/card/card-links

        Args:
            **fields: BrandCardLinkCreateParams 请求字段。

        Returns:
            res.BrandCardLinkCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.cards.links.create", fields
        )

    async def list_links(
        self, **fields: Unpack[req.BrandCardLinkListParams]
    ) -> res.BrandCardLinkPage:
        """分页查询已生效的交易连接名片规则.

        GET /v3/brand/card/card-links

        Args:
            **fields: BrandCardLinkListParams 请求字段。

        Returns:
            res.BrandCardLinkPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.links.list", fields)

    @overload
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardPreview: ...
    @overload
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardPreview: ...
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardPreview:
        """发布前重新获取商家名片预览二维码链接.

        GET /v3/brand/card/card-configs/preview-url

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardPreview，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.preview", fields)

    @overload
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishByApplymentIdParams]
    ) -> res.BrandCardPublication: ...
    @overload
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishByBusinessCodeParams]
    ) -> res.BrandCardPublication: ...
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishParams]
    ) -> res.BrandCardPublication:
        """申请立即或定时发布商家名片.

        POST /v3/brand/card/card-configs/publish

        Args:
            **fields: BrandCardPublishParams 请求字段。

        Returns:
            res.BrandCardPublication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.publish", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardConfiguration: ...
    @overload
    async def query(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardConfiguration: ...
    async def query(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardConfiguration:
        """查询商家名片配置申请状态.

        GET /v3/brand/card/card-configs

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardConfiguration，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.get", fields)

    async def query_link(
        self, **fields: Unpack[req.BrandCardLinkGetParams]
    ) -> res.BrandCardLink:
        """按业务编号查询交易连接名片规则申请状态.

        GET /v3/brand/card/card-links/business-code/{business_code}

        Args:
            **fields: BrandCardLinkGetParams 请求字段。

        Returns:
            res.BrandCardLink，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.cards.links.get", fields)

    async def unbind_link(
        self, **fields: Unpack[req.BrandCardLinkUnbindParams]
    ) -> res.BrandCardLinkUnbound:
        """解除已生效的交易连接名片规则.

        POST /v3/brand/card/card-links/unbind-card-link

        Args:
            **fields: BrandCardLinkUnbindParams 请求字段。

        Returns:
            res.BrandCardLinkUnbound，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.cards.links.unbind", fields
        )
