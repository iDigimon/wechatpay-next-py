"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerBrandApplymentsAPI(Resource[AsyncExecutor]):
    """partner.brand.applyments 资源."""

    async def create(
        self, **fields: Unpack[req.BrandApplicationCreateParams]
    ) -> res.BrandApplicationReceipt:
        """提交品牌入驻资料，管理员姓名和证件号由 SDK 加密.

        POST /v3/brand/applyments

        Args:
            **fields: BrandApplicationCreateParams 请求字段。

        Returns:
            res.BrandApplicationReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.applications.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.BrandApplicationGetByBusinessCodeParams]
    ) -> res.BrandApplication: ...
    @overload
    async def get(
        self, **fields: Unpack[req.BrandApplicationGetByApplymentIdParams]
    ) -> res.BrandApplication: ...
    async def get(
        self, **fields: Unpack[req.BrandApplicationGetParams]
    ) -> res.BrandApplication:
        """按业务申请编号查询品牌入驻状态或按微信支付申请单号查询品牌入驻状态.

        GET /v3/brand/applyments/business-code/{business_code}
        GET /v3/brand/applyments/applyment-id/{applyment_id}

        Args:
            **fields: BrandApplicationGetParams 请求字段。

        Returns:
            res.BrandApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "business_code" in fields:
            return await self._client._execute(
                "v3.partner.brand.applications.getByBusinessCode", fields
            )
        return await self._client._execute(
            "v3.partner.brand.applications.getByApplymentId", fields
        )

    @overload
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandApplicationCancelByApplymentIdParams]
    ) -> res.BrandApplicationReceipt: ...
    @overload
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandApplicationCancelByBusinessCodeParams]
    ) -> res.BrandApplicationReceipt: ...
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandApplicationCancelParams]
    ) -> res.BrandApplicationReceipt:
        """撤销品牌入驻申请，提交前先核实状态.

        POST /v3/brand/applyments/cancel-applyment

        Args:
            **fields: BrandApplicationCancelParams 请求字段。

        Returns:
            res.BrandApplicationReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.applications.cancel", fields
        )


class PartnerBrandCardCardConfigsAPI(Resource[AsyncExecutor]):
    """partner.brand.card.card_configs 资源."""

    async def create(
        self, **fields: Unpack[req.BrandCardCreateParams]
    ) -> res.BrandCardPreview:
        """提交商家名片全量配置并获取预览链接.

        POST /v3/brand/card/card-configs

        Args:
            **fields: BrandCardCreateParams 请求字段。

        Returns:
            res.BrandCardPreview，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.create", fields)

    @overload
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishByApplymentIdParams]
    ) -> res.BrandCardPublication: ...
    @overload
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishByBusinessCodeParams]
    ) -> res.BrandCardPublication: ...
    async def publish(
        self, **fields: Unpack[req.BrandCardPublishParams]
    ) -> res.BrandCardPublication:
        """申请立即或定时发布商家名片.

        POST /v3/brand/card/card-configs/publish

        Args:
            **fields: BrandCardPublishParams 请求字段。

        Returns:
            res.BrandCardPublication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.publish", fields)

    @overload
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardCancellation: ...
    @overload
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardCancellation: ...
    async def cancel_applyment(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardCancellation:
        """撤销尚未发布的商家名片配置申请.

        POST /v3/brand/card/card-configs/cancel-applyment

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardCancellation，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.cancel", fields)

    @overload
    async def get(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardConfiguration: ...
    @overload
    async def get(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardConfiguration: ...
    async def get(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardConfiguration:
        """查询商家名片配置申请状态.

        GET /v3/brand/card/card-configs

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardConfiguration，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.get", fields)

    @overload
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupByApplymentIdParams]
    ) -> res.BrandCardPreview: ...
    @overload
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupByBusinessCodeParams]
    ) -> res.BrandCardPreview: ...
    async def preview_url(
        self, **fields: Unpack[req.BrandCardLookupParams]
    ) -> res.BrandCardPreview:
        """发布前重新获取商家名片预览二维码链接.

        GET /v3/brand/card/card-configs/preview-url

        Args:
            **fields: BrandCardLookupParams 请求字段。

        Returns:
            res.BrandCardPreview，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.preview", fields)


class PartnerBrandCardCardLinksAPI(Resource[AsyncExecutor]):
    """partner.brand.card.card_links 资源."""

    async def create(
        self, **fields: Unpack[req.BrandCardLinkCreateParams]
    ) -> res.BrandCardLinkCreated:
        """申请按交易场景连接商家名片.

        POST /v3/brand/card/card-links

        Args:
            **fields: BrandCardLinkCreateParams 请求字段。

        Returns:
            res.BrandCardLinkCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.cards.links.create", fields
        )

    async def unbind_card_link(
        self, **fields: Unpack[req.BrandCardLinkUnbindParams]
    ) -> res.BrandCardLinkUnbound:
        """解除已生效的交易连接名片规则.

        POST /v3/brand/card/card-links/unbind-card-link

        Args:
            **fields: BrandCardLinkUnbindParams 请求字段。

        Returns:
            res.BrandCardLinkUnbound，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.cards.links.unbind", fields
        )

    async def cancel_applyment(
        self, **fields: Unpack[req.BrandCardLinkGetParams]
    ) -> res.BrandCardLinkCanceled:
        """撤销交易连接名片规则申请.

        POST /v3/brand/card/card-links/cancel-applyment

        Args:
            **fields: BrandCardLinkGetParams 请求字段。

        Returns:
            res.BrandCardLinkCanceled，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.cards.links.cancel", fields
        )

    async def list(
        self, **fields: Unpack[req.BrandCardLinkListParams]
    ) -> res.BrandCardLinkPage:
        """分页查询已生效的交易连接名片规则.

        GET /v3/brand/card/card-links

        Args:
            **fields: BrandCardLinkListParams 请求字段。

        Returns:
            res.BrandCardLinkPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.links.list", fields)

    async def get(
        self, **fields: Unpack[req.BrandCardLinkGetParams]
    ) -> res.BrandCardLink:
        """按业务编号查询交易连接名片规则申请状态.

        GET /v3/brand/card/card-links/business-code/{business_code}

        Args:
            **fields: BrandCardLinkGetParams 请求字段。

        Returns:
            res.BrandCardLink，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.cards.links.get", fields)


class PartnerBrandCardAPI(Resource[AsyncExecutor]):
    """partner.brand.card 资源."""

    @cached_property
    def card_configs(self) -> PartnerBrandCardCardConfigsAPI:
        """访问 card_configs 资源."""
        return self.__dict__.setdefault(
            "card_configs", PartnerBrandCardCardConfigsAPI(self._client)
        )

    @cached_property
    def card_links(self) -> PartnerBrandCardCardLinksAPI:
        """访问 card_links 资源."""
        return self.__dict__.setdefault(
            "card_links", PartnerBrandCardCardLinksAPI(self._client)
        )


class PartnerBrandPartnerStoreBrandStoresAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.store.brand_stores 资源."""

    async def create(
        self, **fields: Unpack[req.BrandStoreCreateParams]
    ) -> res.BrandStore:
        """创建品牌门店并提交资料审核.

        POST /v3/brand/partner/store/brandstores

        Args:
            **fields: BrandStoreCreateParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.create", fields)

    async def get(self, **fields: Unpack[req.BrandStoreParams]) -> res.BrandStore:
        """查询品牌门店及审核结果.

        GET /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.get", fields)

    async def list(
        self, **fields: Unpack[req.BrandStoreListParams]
    ) -> res.BrandStorePage:
        """按品牌及营业状态分页查询门店.

        GET /v3/brand/partner/store/brandstores

        Args:
            **fields: BrandStoreListParams 请求字段。

        Returns:
            res.BrandStorePage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.list", fields)

    async def update(
        self, **fields: Unpack[req.BrandStoreUpdateParams]
    ) -> res.BrandStore:
        """部分更新品牌门店资料，修改资料可能触发审核.

        PATCH /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreUpdateParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.update", fields)

    async def delete(self, **fields: Unpack[req.BrandStoreParams]) -> None:
        """永久删除品牌门店，删除后无法恢复.

        DELETE /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.delete", fields)

    async def close(
        self, **fields: Unpack[req.BrandStoreParams]
    ) -> res.BrandStoreState:
        """暂停品牌门店营业.

        POST /v3/brand/partner/store/brandstores/{store_id}/close

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStoreState，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.close", fields)

    async def resume(
        self, **fields: Unpack[req.BrandStoreParams]
    ) -> res.BrandStoreState:
        """恢复品牌门店营业.

        POST /v3/brand/partner/store/brandstores/{store_id}/resume

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStoreState，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.stores.resume", fields)


class PartnerBrandPartnerStoreAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.store 资源."""

    @cached_property
    def brand_stores(self) -> PartnerBrandPartnerStoreBrandStoresAPI:
        """访问 brand_stores 资源."""
        return self.__dict__.setdefault(
            "brand_stores", PartnerBrandPartnerStoreBrandStoresAPI(self._client)
        )


class PartnerBrandPartnerCardMemberCardsAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.cards 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.brand.members.cards.create", fields
        )

    async def list(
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
        return await self._client._execute(
            "v3.partner.brand.members.cards.list", fields
        )

    async def get(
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
        return await self._client._execute("v3.partner.brand.members.cards.get", fields)

    async def update(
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
        return await self._client._execute(
            "v3.partner.brand.members.cards.update", fields
        )

    async def invalidate(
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
        return await self._client._execute(
            "v3.partner.brand.members.cards.invalidate", fields
        )


class PartnerBrandPartnerCardMemberUserCardsAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.user_cards 资源."""

    async def get(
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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.get", fields
        )

    async def list(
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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.list", fields
        )

    async def update(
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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.update", fields
        )

    async def invalidate(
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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.invalidate", fields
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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.importByOpenid", fields
        )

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
        return await self._client._execute(
            "v3.partner.brand.members.userCards.confirm", fields
        )


class PartnerBrandPartnerCardMemberPreAuthTokensAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.pre_auth_tokens 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.brand.members.preAuthTokens.create", fields
        )


class PartnerBrandPartnerCardMemberUserFeedsAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.user_feeds 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.brand.members.feeds.create", fields
        )


class PartnerBrandPartnerCardMemberMemberDiscountActivitiesAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.member_discount_activities 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.brand.members.discountActivities.create", fields
        )


class PartnerBrandPartnerCardMemberUserPointsExchangeCouponAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.user_points.exchange_coupon 资源."""

    async def confirm(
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
        return await self._client._execute(
            "v3.partner.brand.members.points.confirmExchange", fields
        )


class PartnerBrandPartnerCardMemberUserPointsAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member.user_points 资源."""

    @cached_property
    def exchange_coupon(
        self,
    ) -> PartnerBrandPartnerCardMemberUserPointsExchangeCouponAPI:
        """访问 exchange_coupon 资源."""
        return self.__dict__.setdefault(
            "exchange_coupon",
            PartnerBrandPartnerCardMemberUserPointsExchangeCouponAPI(self._client),
        )

    async def sync(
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
        return await self._client._execute(
            "v3.partner.brand.members.points.sync", fields
        )


class PartnerBrandPartnerCardMemberAPI(Resource[AsyncExecutor]):
    """partner.brand.partner.card_member 资源."""

    @cached_property
    def cards(self) -> PartnerBrandPartnerCardMemberCardsAPI:
        """访问 cards 资源."""
        return self.__dict__.setdefault(
            "cards", PartnerBrandPartnerCardMemberCardsAPI(self._client)
        )

    @cached_property
    def user_cards(self) -> PartnerBrandPartnerCardMemberUserCardsAPI:
        """访问 user_cards 资源."""
        return self.__dict__.setdefault(
            "user_cards", PartnerBrandPartnerCardMemberUserCardsAPI(self._client)
        )

    @cached_property
    def pre_auth_tokens(self) -> PartnerBrandPartnerCardMemberPreAuthTokensAPI:
        """访问 pre_auth_tokens 资源."""
        return self.__dict__.setdefault(
            "pre_auth_tokens",
            PartnerBrandPartnerCardMemberPreAuthTokensAPI(self._client),
        )

    @cached_property
    def user_feeds(self) -> PartnerBrandPartnerCardMemberUserFeedsAPI:
        """访问 user_feeds 资源."""
        return self.__dict__.setdefault(
            "user_feeds", PartnerBrandPartnerCardMemberUserFeedsAPI(self._client)
        )

    @cached_property
    def member_discount_activities(
        self,
    ) -> PartnerBrandPartnerCardMemberMemberDiscountActivitiesAPI:
        """访问 member_discount_activities 资源."""
        return self.__dict__.setdefault(
            "member_discount_activities",
            PartnerBrandPartnerCardMemberMemberDiscountActivitiesAPI(self._client),
        )

    @cached_property
    def user_points(self) -> PartnerBrandPartnerCardMemberUserPointsAPI:
        """访问 user_points 资源."""
        return self.__dict__.setdefault(
            "user_points", PartnerBrandPartnerCardMemberUserPointsAPI(self._client)
        )


class PartnerBrandPartnerAPI(Resource[AsyncExecutor]):
    """partner.brand.partner 资源."""

    @cached_property
    def store(self) -> PartnerBrandPartnerStoreAPI:
        """访问 store 资源."""
        return self.__dict__.setdefault(
            "store", PartnerBrandPartnerStoreAPI(self._client)
        )

    @cached_property
    def card_member(self) -> PartnerBrandPartnerCardMemberAPI:
        """访问 card_member 资源."""
        return self.__dict__.setdefault(
            "card_member", PartnerBrandPartnerCardMemberAPI(self._client)
        )


class PartnerBrandProfitSharingOrdersAPI(Resource[AsyncExecutor]):
    """partner.brand.profit_sharing.orders 资源."""

    async def create(
        self, **fields: Unpack[req.BrandSharingCreateParams]
    ) -> res.BrandSharingCreated:
        """申请品牌连锁分账，接收方姓名由 SDK 加密.

        POST /v3/brand/profitsharing/orders

        Args:
            **fields: BrandSharingCreateParams 请求字段。

        Returns:
            res.BrandSharingCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.create", fields
        )

    async def get(
        self, **fields: Unpack[req.BrandSharingGetParams]
    ) -> res.BrandSharingOrder:
        """按收款商户、微信订单号与商户分账单号查询品牌分账或解冻.

        GET /v3/brand/profitsharing/orders

        Args:
            **fields: BrandSharingGetParams 请求字段。

        Returns:
            res.BrandSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.brand.profitSharing.get", fields)

    async def amounts(
        self, **fields: Unpack[req.BrandSharingRemainingParams]
    ) -> res.BrandSharingRemaining:
        """查询品牌订单剩余可分金额，单位分.

        GET /v3/brand/profitsharing/orders/{transaction_id}/amounts

        Args:
            **fields: BrandSharingRemainingParams 请求字段。

        Returns:
            res.BrandSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.remaining", fields
        )


class PartnerBrandProfitSharingReturnOrdersAPI(Resource[AsyncExecutor]):
    """partner.brand.profit_sharing.return_orders 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.BrandSharingReturnCreateByOrderIdParams]
    ) -> res.BrandSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.BrandSharingReturnCreateByOutOrderNoParams]
    ) -> res.BrandSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.BrandSharingReturnCreateParams]
    ) -> res.BrandSharingReturn:
        """向商户号接收方申请品牌分账回退.

        POST /v3/brand/profitsharing/returnorders

        Args:
            **fields: BrandSharingReturnCreateParams 请求字段。

        Returns:
            res.BrandSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.returns.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.BrandSharingReturnGetByOrderIdParams]
    ) -> res.BrandSharingReturn: ...
    @overload
    async def get(
        self, **fields: Unpack[req.BrandSharingReturnGetByOutOrderNoParams]
    ) -> res.BrandSharingReturn: ...
    async def get(
        self, **fields: Unpack[req.BrandSharingReturnGetParams]
    ) -> res.BrandSharingReturn:
        """按原分账单号与商户回退单号查询品牌回退.

        GET /v3/brand/profitsharing/returnorders

        Args:
            **fields: BrandSharingReturnGetParams 请求字段。

        Returns:
            res.BrandSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.returns.get", fields
        )


class PartnerBrandProfitSharingReceiversAPI(Resource[AsyncExecutor]):
    """partner.brand.profit_sharing.receivers 资源."""

    async def add(
        self, **fields: Unpack[req.BrandSharingReceiverAddParams]
    ) -> res.BrandSharingReceiver:
        """按品牌添加接收方，名称由 SDK 加密.

        POST /v3/brand/profitsharing/receivers/add

        Args:
            **fields: BrandSharingReceiverAddParams 请求字段。

        Returns:
            res.BrandSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.receivers.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.BrandSharingReceiverDeleteParams]
    ) -> res.BrandSharingReceiver:
        """从品牌主接收方列表移除接收方.

        POST /v3/brand/profitsharing/receivers/delete

        Args:
            **fields: BrandSharingReceiverDeleteParams 请求字段。

        Returns:
            res.BrandSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.receivers.delete", fields
        )


class PartnerBrandProfitSharingAPI(Resource[AsyncExecutor]):
    """partner.brand.profit_sharing 资源."""

    @cached_property
    def orders(self) -> PartnerBrandProfitSharingOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", PartnerBrandProfitSharingOrdersAPI(self._client)
        )

    @cached_property
    def return_orders(self) -> PartnerBrandProfitSharingReturnOrdersAPI:
        """访问 return_orders 资源."""
        return self.__dict__.setdefault(
            "return_orders", PartnerBrandProfitSharingReturnOrdersAPI(self._client)
        )

    async def finish_order(
        self, **fields: Unpack[req.BrandSharingUnfreezeParams]
    ) -> res.BrandSharingUnfrozen:
        """按新的商户分账单号解冻剩余资金.

        POST /v3/brand/profitsharing/finish-order

        Args:
            **fields: BrandSharingUnfreezeParams 请求字段。

        Returns:
            res.BrandSharingUnfrozen，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.unfreeze", fields
        )

    async def brand_configs(
        self, **fields: Unpack[req.BrandSharingRatioParams]
    ) -> res.BrandSharingRatio:
        """查询品牌最大分账比例，单位万分之一.

        GET /v3/brand/profitsharing/brand-configs/{brand_mchid}

        Args:
            **fields: BrandSharingRatioParams 请求字段。

        Returns:
            res.BrandSharingRatio，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.brand.profitSharing.maxRatio", fields
        )

    @cached_property
    def receivers(self) -> PartnerBrandProfitSharingReceiversAPI:
        """访问 receivers 资源."""
        return self.__dict__.setdefault(
            "receivers", PartnerBrandProfitSharingReceiversAPI(self._client)
        )


class PartnerBrandAPI(Resource[AsyncExecutor]):
    """partner.brand 资源."""

    @cached_property
    def applyments(self) -> PartnerBrandApplymentsAPI:
        """访问 applyments 资源."""
        return self.__dict__.setdefault(
            "applyments", PartnerBrandApplymentsAPI(self._client)
        )

    @cached_property
    def card(self) -> PartnerBrandCardAPI:
        """访问 card 资源."""
        return self.__dict__.setdefault("card", PartnerBrandCardAPI(self._client))

    @cached_property
    def partner(self) -> PartnerBrandPartnerAPI:
        """访问 partner 资源."""
        return self.__dict__.setdefault("partner", PartnerBrandPartnerAPI(self._client))

    @cached_property
    def profit_sharing(self) -> PartnerBrandProfitSharingAPI:
        """访问 profit_sharing 资源."""
        return self.__dict__.setdefault(
            "profit_sharing", PartnerBrandProfitSharingAPI(self._client)
        )
