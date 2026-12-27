"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerUserCouponAPI"]


class PartnerUserCouponAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.product_coupon.user_coupon 业务接口."""

    _client_type = PartnerClient

    async def confirm(
        self, **fields: Unpack[req.ProductUserConfirmParams]
    ) -> res.ProductUserConfirmed:
        """按发券事件逐张确认商品券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}/confirm

        Args:
            **fields: ProductUserConfirmParams 请求字段。

        Returns:
            res.ProductUserConfirmed，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.confirm", fields
        )

    async def deactivate(
        self, **fields: Unpack[req.ProductUserDeactivateParams]
    ) -> res.ProductUserCoupon:
        """失效用户持有的单券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}/deactivate

        Args:
            **fields: ProductUserDeactivateParams 请求字段。

        Returns:
            res.ProductUserCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.deactivate", fields
        )

    async def list(
        self, **fields: Unpack[req.ProductUserListParams]
    ) -> res.ProductUserPage:
        """按品牌、状态或用户券组翻页查询用户商品券.

        GET /v3/marketing/partner/product-coupon/users/{openid}/coupons

        Args:
            **fields: ProductUserListParams 请求字段。

        Returns:
            res.ProductUserPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.list", fields
        )

    async def pre_send(
        self, **fields: Unpack[req.ProductUserPreSendParams]
    ) -> res.ProductUserPreSendToken:
        """为单券领券组件获取预发券凭据.

        POST /v3/marketing/partner/product-coupon/users/{openid}/pre-send-coupon

        Args:
            **fields: ProductUserPreSendParams 请求字段。

        Returns:
            res.ProductUserPreSendToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.preSend", fields
        )

    async def query(
        self, **fields: Unpack[req.ProductUserGetParams]
    ) -> res.ProductUserCoupon:
        """查询用户的单券或多次优惠券详情.

        GET /v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}

        Args:
            **fields: ProductUserGetParams 请求字段。

        Returns:
            res.ProductUserCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.get", fields
        )

    async def return_(
        self, **fields: Unpack[req.ProductUserReturnParams]
    ) -> res.ProductUserReturned:
        """退回用户已核销的商品券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}/return

        Args:
            **fields: ProductUserReturnParams 请求字段。

        Returns:
            res.ProductUserReturned，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.return", fields
        )

    async def send(
        self, **fields: Unpack[req.ProductUserSendParams]
    ) -> res.ProductUserCoupon:
        """向用户发放单券，API_ASSIGN 需自定券码.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupons

        Args:
            **fields: ProductUserSendParams 请求字段。

        Returns:
            res.ProductUserCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.send", fields
        )

    @overload
    async def use(
        self, **fields: Unpack[req.ProductUserUseByAssociatedOrderInfoParams]
    ) -> res.ProductUserCoupon: ...
    @overload
    async def use(
        self, **fields: Unpack[req.ProductUserUseByAssociatedPayScoreOrderInfoParams]
    ) -> res.ProductUserCoupon: ...
    async def use(
        self, **fields: Unpack[req.ProductUserUseParams]
    ) -> res.ProductUserCoupon:
        """按微信支付单或支付分服务单核销用户商品券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}/use

        Args:
            **fields: ProductUserUseParams 请求字段。

        Returns:
            res.ProductUserCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.productCoupons.users.use", fields
        )
