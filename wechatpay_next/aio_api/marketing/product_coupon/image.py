"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerImageAPI"]


class PartnerImageAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.image 业务接口."""

    _client_type = PartnerClient

    @overload
    async def create_task(
        self, **fields: Unpack[req.ProductCouponImageCreateByCombineImageParams]
    ) -> res.ProductCouponImageReceipt: ...
    @overload
    async def create_task(
        self, **fields: Unpack[req.ProductCouponImageCreateByCutOutParams]
    ) -> res.ProductCouponImageReceipt: ...
    async def create_task(
        self, **fields: Unpack[req.ProductCouponImageCreateParams]
    ) -> res.ProductCouponImageReceipt:
        """提交商品券拼图或抠图任务，任务号在服务商内唯一.

        POST /v3/marketing/partner/product-coupon/image-generation-tasks

        Args:
            **fields: ProductCouponImageCreateParams 请求字段。

        Returns:
            res.ProductCouponImageReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.imageTasks.create", fields
        )

    async def query_task(
        self, **fields: Unpack[req.ProductCouponImageTaskParams]
    ) -> res.ProductCouponImageTask:
        """按品牌、任务号和类型查询商品券头图生成结果.

        GET /v3/marketing/partner/product-coupon/image-generation-tasks/{task_id}

        Args:
            **fields: ProductCouponImageTaskParams 请求字段。

        Returns:
            res.ProductCouponImageTask，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.imageTasks.get", fields
        )

    async def upload(
        self, **fields: Unpack[req.ProductCouponUploadParams]
    ) -> res.ProductCouponImage:
        """上传商品券专用图片，签名仅覆盖元信息，返回 image_url.

        POST /v3/marketing/partner/product-coupon/media/upload-image

        Args:
            **fields: ProductCouponUploadParams 请求字段。

        Returns:
            res.ProductCouponImage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.media.upload", fields
        )
