"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerStockBundleAPI"]


class PartnerStockBundleAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.stock_bundle 业务接口."""

    _client_type = PartnerClient

    async def associate_stores(
        self, **fields: Unpack[req.ProductStockBundleStoresParams]
    ) -> res.ProductStockStoreResult:
        """批量关联门店到批次组内所有批次.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stock-bundles/{stock_bundle_id}/associate-stores

        Args:
            **fields: ProductStockBundleStoresParams 请求字段。

        Returns:
            res.ProductStockStoreResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stockBundles.associateStores", fields
        )

    async def create(
        self, **fields: Unpack[req.ProductStockBundleCreateParams]
    ) -> res.ProductStockBundle:
        """添加多次优惠批次组，按优惠顺序批量建批.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stock-bundles

        Args:
            **fields: ProductStockBundleCreateParams 请求字段。

        Returns:
            res.ProductStockBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stockBundles.create", fields
        )

    async def disassociate_stores(
        self, **fields: Unpack[req.ProductStockBundleStoresParams]
    ) -> res.ProductStockStoreResult:
        """解除批次组内所有批次与门店的关联.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stock-bundles/{stock_bundle_id}/disassociate-stores

        Args:
            **fields: ProductStockBundleStoresParams 请求字段。

        Returns:
            res.ProductStockStoreResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stockBundles.disassociateStores",
            fields,
        )

    async def update(
        self, **fields: Unpack[req.ProductStockBundleUpdateParams]
    ) -> res.ProductStockBundle:
        """批量修改同组所有轮次展示、通知或门店配置.

        PATCH /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stock-bundles/{stock_bundle_id}

        Args:
            **fields: ProductStockBundleUpdateParams 请求字段。

        Returns:
            res.ProductStockBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stockBundles.update", fields
        )

    async def update_budget(
        self, **fields: Unpack[req.ProductStockBundleBudgetParams]
    ) -> res.ProductStockBundle:
        """修改批次组总预算或首轮每日预算.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stock-bundles/{stock_bundle_id}/update-budget

        Args:
            **fields: ProductStockBundleBudgetParams 请求字段。

        Returns:
            res.ProductStockBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stockBundles.updateBudget", fields
        )
