"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerCouponAPI"]


class PartnerCouponAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.coupon 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.ProductCouponCreateParams]
    ) -> res.ProductCouponCreated:
        """创建商品券及首个批次或批次组，须先设置回调地址.

        POST /v3/marketing/partner/product-coupon/product-coupons

        Args:
            **fields: ProductCouponCreateParams 请求字段。

        Returns:
            res.ProductCouponCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.create", fields
        )

    async def deactivate(
        self, **fields: Unpack[req.ProductCouponDeactivateParams]
    ) -> res.ProductCoupon:
        """失效商品券，核对品牌和原请求单号.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/deactivate

        Args:
            **fields: ProductCouponDeactivateParams 请求字段。

        Returns:
            res.ProductCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.deactivate", fields
        )

    async def query(
        self, **fields: Unpack[req.ProductCouponGetParams]
    ) -> res.ProductCoupon:
        """查询商品券范围、使用模式和生效状态.

        GET /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}

        Args:
            **fields: ProductCouponGetParams 请求字段。

        Returns:
            res.ProductCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.get", fields
        )

    async def update(
        self, **fields: Unpack[req.ProductCouponUpdateParams]
    ) -> res.ProductCoupon:
        """修改商品券展示或商品编码，仅影响新发券.

        PATCH /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}

        Args:
            **fields: ProductCouponUpdateParams 请求字段。

        Returns:
            res.ProductCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.update", fields
        )
