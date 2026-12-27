"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerStockAPI"]


class PartnerStockAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.stock 业务接口."""

    _client_type = PartnerClient

    async def associate_stores(
        self, **fields: Unpack[req.ProductStockStoresParams]
    ) -> res.ProductStockStoreResult:
        """将品牌门店关联到指定单券批次.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/associate-stores

        Args:
            **fields: ProductStockStoresParams 请求字段。

        Returns:
            res.ProductStockStoreResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.associateStores", fields
        )

    async def create(
        self, **fields: Unpack[req.ProductStockCreateParams]
    ) -> res.ProductStock:
        """为已生效的单券添加一个批次.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks

        Args:
            **fields: ProductStockCreateParams 请求字段。

        Returns:
            res.ProductStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.create", fields
        )

    async def deactivate(
        self, **fields: Unpack[req.ProductStockDeactivateParams]
    ) -> res.ProductStock:
        """失效商品券批次，历史发券仍有效.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/deactivate

        Args:
            **fields: ProductStockDeactivateParams 请求字段。

        Returns:
            res.ProductStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.deactivate", fields
        )

    async def disassociate_stores(
        self, **fields: Unpack[req.ProductStockStoresParams]
    ) -> res.ProductStockStoreResult:
        """解除指定单券批次与品牌门店的关联.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/disassociate-stores

        Args:
            **fields: ProductStockStoresParams 请求字段。

        Returns:
            res.ProductStockStoreResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.disassociateStores", fields
        )

    async def list(
        self, **fields: Unpack[req.ProductStockListParams]
    ) -> res.ProductStockPage:
        """分页查询商品券批次，支持按状态及批次组过滤.

        GET /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks

        Args:
            **fields: ProductStockListParams 请求字段。

        Returns:
            res.ProductStockPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.list", fields
        )

    async def list_stores(
        self, **fields: Unpack[req.ProductStockStoreListParams]
    ) -> res.ProductStockStorePage:
        """按批次分页查询已关联门店.

        GET /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/associated-stores

        Args:
            **fields: ProductStockStoreListParams 请求字段。

        Returns:
            res.ProductStockStorePage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.listStores", fields
        )

    async def query(
        self, **fields: Unpack[req.ProductStockGetParams]
    ) -> res.ProductStockDetail:
        """查询单券批次或多次优惠的指定轮次.

        GET /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}

        Args:
            **fields: ProductStockGetParams 请求字段。

        Returns:
            res.ProductStockDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.get", fields
        )

    async def update(
        self, **fields: Unpack[req.ProductStockUpdateParams]
    ) -> res.ProductStock:
        """修改单券批次展示、通知或门店配置.

        PATCH /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}

        Args:
            **fields: ProductStockUpdateParams 请求字段。

        Returns:
            res.ProductStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.update", fields
        )

    async def update_budget(
        self, **fields: Unpack[req.ProductStockBudgetParams]
    ) -> res.ProductStock:
        """修改单券批次总预算或每日预算.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/update-budget

        Args:
            **fields: ProductStockBudgetParams 请求字段。

        Returns:
            res.ProductStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.updateBudget", fields
        )

    async def upload_coupon_codes(
        self, **fields: Unpack[req.ProductStockUploadCodesParams]
    ) -> res.ProductStockCodeResult:
        """按批次预上传自定义券 Code.

        POST /v3/marketing/partner/product-coupon/product-coupons/{product_coupon_id}/stocks/{stock_id}/upload-coupon-codes

        Args:
            **fields: ProductStockUploadCodesParams 请求字段。

        Returns:
            res.ProductStockCodeResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.stocks.uploadCodes", fields
        )
