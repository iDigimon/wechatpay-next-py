"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["CouponAPI", "PartnerCouponAPI"]


class CouponAPI(Resource[Client]):
    """普通商户的 marketing.busi_favor.coupon 业务接口."""

    _client_type = Client

    async def list(
        self, **fields: Unpack[req.BusiFavorCouponListParams]
    ) -> res.BusiFavorCouponPage:
        """按商户身份、批次及状态查询用户的商家券.

        GET /v3/marketing/busifavor/users/{openid}/coupons

        Args:
            **fields: BusiFavorCouponListParams 请求字段。

        Returns:
            res.BusiFavorCouponPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.busiFavor.coupons.list", fields
        )

    async def query(
        self, **fields: Unpack[req.BusiFavorCouponGetParams]
    ) -> res.BusiFavorCoupon:
        """按券码与用户身份查询商家券详情.

        GET /v3/marketing/busifavor/users/{openid}/coupons/{coupon_code}/appids/{appid}

        Args:
            **fields: BusiFavorCouponGetParams 请求字段。

        Returns:
            res.BusiFavorCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.busiFavor.coupons.get", fields
        )


class PartnerCouponAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.busi_favor.coupon 业务接口."""

    _client_type = PartnerClient

    async def list(
        self, **fields: Unpack[req.BusiFavorCouponListParams]
    ) -> res.BusiFavorCouponPage:
        """按商户身份、批次及状态查询用户的商家券.

        GET /v3/marketing/busifavor/users/{openid}/coupons

        Args:
            **fields: BusiFavorCouponListParams 请求字段。

        Returns:
            res.BusiFavorCouponPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.busiFavor.coupons.list", fields
        )

    async def query(
        self, **fields: Unpack[req.BusiFavorCouponGetParams]
    ) -> res.BusiFavorCoupon:
        """按券码与用户身份查询商家券详情.

        GET /v3/marketing/busifavor/users/{openid}/coupons/{coupon_code}/appids/{appid}

        Args:
            **fields: BusiFavorCouponGetParams 请求字段。

        Returns:
            res.BusiFavorCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.busiFavor.coupons.get", fields
        )
