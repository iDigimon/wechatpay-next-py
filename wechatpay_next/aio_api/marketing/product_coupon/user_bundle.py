"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerUserBundleAPI"]


class PartnerUserBundleAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.user_bundle 业务接口."""

    _client_type = PartnerClient

    async def deactivate(
        self, **fields: Unpack[req.ProductUserBundleDeactivateParams]
    ) -> res.ProductUserBundle:
        """按用户券组 ID 失效整组商品券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupon-bundles/{user_coupon_bundle_id}/deactivate

        Args:
            **fields: ProductUserBundleDeactivateParams 请求字段。

        Returns:
            res.ProductUserBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.userBundles.deactivate", fields
        )

    async def pre_send(
        self, **fields: Unpack[req.ProductUserBundlePreSendParams]
    ) -> res.ProductUserPreSendToken:
        """为多次优惠领券组件获取预发券凭据.

        POST /v3/marketing/partner/product-coupon/users/{openid}/pre-send-coupon-bundle

        Args:
            **fields: ProductUserBundlePreSendParams 请求字段。

        Returns:
            res.ProductUserPreSendToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.userBundles.preSend", fields
        )

    async def send(
        self, **fields: Unpack[req.ProductUserBundleSendParams]
    ) -> res.ProductUserBundle:
        """向用户发放多次优惠券组，首次只发第一张.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupon-bundles

        Args:
            **fields: ProductUserBundleSendParams 请求字段。

        Returns:
            res.ProductUserBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.userBundles.send", fields
        )
