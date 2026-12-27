"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerNotificationAPI"]


class PartnerNotificationAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.notification 业务接口."""

    _client_type = PartnerClient

    async def query(
        self, **fields: Unpack[req.ProductCouponCallbackGetParams]
    ) -> res.ProductCouponCallback:
        """查询服务商级商品券事件通知地址.

        GET /v3/marketing/partner/product-coupon/notify-configs

        Args:
            **fields: ProductCouponCallbackGetParams 请求字段。

        Returns:
            res.ProductCouponCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.callbacks.get", fields
        )

    async def set(
        self, **fields: Unpack[req.ProductCouponCallbackSetParams]
    ) -> res.ProductCouponCallback:
        """设置服务商级领券与图片生成通知地址.

        POST /v3/marketing/partner/product-coupon/notify-configs

        Args:
            **fields: ProductCouponCallbackSetParams 请求字段。

        Returns:
            res.ProductCouponCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.callbacks.set", fields
        )
