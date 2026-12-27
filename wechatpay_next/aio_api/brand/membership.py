"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerMembershipAPI"]


class PartnerMembershipAPI(Resource[PartnerClient]):
    """合作伙伴的 brand.membership 业务接口."""

    _client_type = PartnerClient

    async def confirm(
        self, **fields: Unpack[req.BrandMemberUserCardConfirmParams]
    ) -> res.BrandMemberUserCard:
        """同步入会组件或商家名片的开卡结果.

        POST /v3/brand/partner/card-member/user-cards/{user_card_code}/confirm

        Args:
            **fields: BrandMemberUserCardConfirmParams 请求字段。

        Returns:
            res.BrandMemberUserCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.confirm", fields
        )

    async def confirm_exchange(
        self, **fields: Unpack[req.BrandMemberExchangeConfirmParams]
    ) -> res.BrandMemberExchange:
        """同步积分兑券决策，按平台返回的最终结果处理积分.

        POST /v3/brand/partner/card-member/user-points/exchange-coupon/confirm

        Args:
            **fields: BrandMemberExchangeConfirmParams 请求字段。

        Returns:
            res.BrandMemberExchange，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.points.confirmExchange", fields
        )

    async def create_card(
        self, **fields: Unpack[req.BrandMemberCardCreateParams]
    ) -> res.BrandMemberCard:
        """创建普通会员卡模板，主动入会须提供权益、通知地址与协议.

        POST /v3/brand/partner/card-member/cards

        Args:
            **fields: BrandMemberCardCreateParams 请求字段。

        Returns:
            res.BrandMemberCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.cards.create", fields
        )

    async def create_discount(
        self, **fields: Unpack[req.BrandMemberDiscountActivityCreateParams]
    ) -> res.BrandMemberDiscountActivity:
        """创建会员优惠活动，须继续核对活动状态和审核状态.

        POST /v3/brand/partner/card-member/member-discount-activities

        Args:
            **fields: BrandMemberDiscountActivityCreateParams 请求字段。

        Returns:
            res.BrandMemberDiscountActivity，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.discountActivities.create", fields
        )

    async def create_pre_auth_token(
        self, **fields: Unpack[req.BrandMemberPreAuthTokenParams]
    ) -> res.BrandMemberPreAuthToken:
        """创建一小时有效的入会组件预授权凭证.

        POST /v3/brand/partner/card-member/pre-auth-tokens

        Args:
            **fields: BrandMemberPreAuthTokenParams 请求字段。

        Returns:
            res.BrandMemberPreAuthToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.preAuthTokens.create", fields
        )

    async def import_by_openid(
        self, **fields: Unpack[req.BrandMemberUserCardImportParams]
    ) -> res.BrandMemberUserCard:
        """按 OpenID 导入存量会员卡，需提供唯一会员卡号.

        POST /v3/brand/partner/card-member/user-cards/import-by-openid

        Args:
            **fields: BrandMemberUserCardImportParams 请求字段。

        Returns:
            res.BrandMemberUserCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.importByOpenid", fields
        )

    async def invalidate_card(
        self, **fields: Unpack[req.BrandMemberCardParams]
    ) -> res.BrandMemberCard:
        """作废会员卡模板，停止投放.

        POST /v3/brand/partner/card-member/cards/{card_id}/invalidate

        Args:
            **fields: BrandMemberCardParams 请求字段。

        Returns:
            res.BrandMemberCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.cards.invalidate", fields
        )

    async def invalidate_user_card(
        self, **fields: Unpack[req.BrandMemberUserCardInvalidateParams]
    ) -> res.BrandMemberUserCard:
        """取得用户同意后作废用户会员卡，操作不可逆.

        POST /v3/brand/partner/card-member/user-cards/{user_card_code}/invalidate

        Args:
            **fields: BrandMemberUserCardInvalidateParams 请求字段。

        Returns:
            res.BrandMemberUserCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.invalidate", fields
        )

    async def list_cards(
        self, **fields: Unpack[req.BrandMemberCardListParams]
    ) -> res.BrandMemberCardPage:
        """按品牌查询会员卡模板列表.

        GET /v3/brand/partner/card-member/cards

        Args:
            **fields: BrandMemberCardListParams 请求字段。

        Returns:
            res.BrandMemberCardPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.cards.list", fields
        )

    async def list_user_cards(
        self, **fields: Unpack[req.BrandMemberUserCardListParams]
    ) -> res.BrandMemberUserCardPage:
        """查询用户在品牌下的会员卡.

        GET /v3/brand/partner/card-member/user-cards

        Args:
            **fields: BrandMemberUserCardListParams 请求字段。

        Returns:
            res.BrandMemberUserCardPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.list", fields
        )

    async def query_card(
        self, **fields: Unpack[req.BrandMemberCardParams]
    ) -> res.BrandMemberCard:
        """查询会员卡模板信息.

        GET /v3/brand/partner/card-member/cards/{card_id}

        Args:
            **fields: BrandMemberCardParams 请求字段。

        Returns:
            res.BrandMemberCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.cards.get", fields
        )

    async def query_user_card(
        self, **fields: Unpack[req.BrandMemberUserCardParams]
    ) -> res.BrandMemberUserCard:
        """查询用户会员卡，自动解密开卡信息.

        GET /v3/brand/partner/card-member/user-cards/{user_card_code}

        Args:
            **fields: BrandMemberUserCardParams 请求字段。

        Returns:
            res.BrandMemberUserCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.get", fields
        )

    async def sync_activity(
        self, **fields: Unpack[req.BrandMemberFeedCreateParams]
    ) -> res.BrandMemberFeed:
        """同步非微信支付渠道的会员动态.

        POST /v3/brand/partner/card-member/user-feeds

        Args:
            **fields: BrandMemberFeedCreateParams 请求字段。

        Returns:
            res.BrandMemberFeed，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.feeds.create", fields
        )

    async def sync_points(
        self, **fields: Unpack[req.BrandMemberPointsSyncParams]
    ) -> res.BrandMemberPoints:
        """同步会员积分余额.

        POST /v3/brand/partner/card-member/user-points/sync

        Args:
            **fields: BrandMemberPointsSyncParams 请求字段。

        Returns:
            res.BrandMemberPoints，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.points.sync", fields
        )

    async def update_card(
        self, **fields: Unpack[req.BrandMemberCardUpdateParams]
    ) -> res.BrandMemberCard:
        """修改会员卡模板信息，仅提交变更项.

        PATCH /v3/brand/partner/card-member/cards/{card_id}

        Args:
            **fields: BrandMemberCardUpdateParams 请求字段。

        Returns:
            res.BrandMemberCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.cards.update", fields
        )

    async def update_user_card(
        self, **fields: Unpack[req.BrandMemberUserCardUpdateParams]
    ) -> res.BrandMemberUserCard:
        """修改已激活的用户会员卡，仅提交变更项.

        PATCH /v3/brand/partner/card-member/user-cards/{user_card_code}

        Args:
            **fields: BrandMemberUserCardUpdateParams 请求字段。

        Returns:
            res.BrandMemberUserCard，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.members.userCards.update", fields
        )
