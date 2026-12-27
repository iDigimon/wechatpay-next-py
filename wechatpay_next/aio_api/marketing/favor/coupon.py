"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["CouponAPI", "PartnerCouponAPI"]


class CouponAPI(Resource[Client]):
    """普通商户的 marketing.favor.coupon 业务接口."""

    _client_type = Client

    @overload
    async def list(
        self, **fields: Unpack[req.FavorCouponListByAvailableMchidParams]
    ) -> res.FavorCouponPage: ...
    @overload
    async def list(
        self, **fields: Unpack[req.FavorCouponListByCreatorMchidParams]
    ) -> res.FavorCouponPage: ...
    async def list(
        self, **fields: Unpack[req.FavorCouponListParams]
    ) -> res.FavorCouponPage:
        """按创建方或可核销商户查询用户券.

        GET /v3/marketing/favor/users/{openid}/coupons

        Args:
            **fields: FavorCouponListParams 请求字段。

        Returns:
            res.FavorCouponPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.coupons.list", fields)

    async def query(
        self, **fields: Unpack[req.FavorCouponGetParams]
    ) -> res.FavorCoupon:
        """查询代金券详情.

        GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}

        Args:
            **fields: FavorCouponGetParams 请求字段。

        Returns:
            res.FavorCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.coupons.get", fields)

    async def send(
        self, **fields: Unpack[req.FavorCouponSendParams]
    ) -> res.FavorCouponSent:
        """发放指定批次代金券，可由授权发券方跨商户发放.

        POST /v3/marketing/favor/users/{openid}/coupons

        Args:
            **fields: FavorCouponSendParams 请求字段。

        Returns:
            res.FavorCouponSent，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.favor.coupons.send", fields)


class PartnerCouponAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.favor.coupon 业务接口."""

    _client_type = PartnerClient

    @overload
    async def list(
        self, **fields: Unpack[req.FavorCouponListByAvailableMchidParams]
    ) -> res.FavorCouponPage: ...
    @overload
    async def list(
        self, **fields: Unpack[req.FavorCouponListByCreatorMchidParams]
    ) -> res.FavorCouponPage: ...
    async def list(
        self, **fields: Unpack[req.FavorCouponListParams]
    ) -> res.FavorCouponPage:
        """按创建方或可核销商户查询用户券.

        GET /v3/marketing/favor/users/{openid}/coupons

        Args:
            **fields: FavorCouponListParams 请求字段。

        Returns:
            res.FavorCouponPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.coupons.list", fields
        )

    async def query(
        self, **fields: Unpack[req.FavorCouponGetParams]
    ) -> res.FavorCoupon:
        """查询代金券详情.

        GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}

        Args:
            **fields: FavorCouponGetParams 请求字段。

        Returns:
            res.FavorCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.coupons.get", fields
        )

    async def send(
        self, **fields: Unpack[req.FavorCouponSendParams]
    ) -> res.FavorCouponSent:
        """发放指定批次代金券，可由授权发券方跨商户发放.

        POST /v3/marketing/favor/users/{openid}/coupons

        Args:
            **fields: FavorCouponSendParams 请求字段。

        Returns:
            res.FavorCouponSent，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.favor.coupons.send", fields
        )
