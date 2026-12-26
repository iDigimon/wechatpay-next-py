"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from os import PathLike
from typing import Union, overload

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantMarketingFavorStocksAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor.stocks 资源."""

    async def start(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockStarted:
        """激活代金券批次，预充值批次将锁定营销资金.

        POST /v3/marketing/favor/stocks/{stock_id}/start

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockStarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.start", fields)

    async def pause(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockPaused:
        """暂停代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/pause

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockPaused，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.pause", fields)

    async def restart(
        self, **fields: Unpack[req.FavorStockParams]
    ) -> res.FavorStockRestarted:
        """重启代金券批次.

        POST /v3/marketing/favor/stocks/{stock_id}/restart

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStockRestarted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.restart", fields)

    async def list(
        self, **fields: Unpack[req.FavorStockListParams]
    ) -> res.FavorStockPage:
        """条件查询批次列表.

        GET /v3/marketing/favor/stocks

        Args:
            **fields: FavorStockListParams 请求字段。

        Returns:
            res.FavorStockPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.list", fields)

    async def get(self, **fields: Unpack[req.FavorStockParams]) -> res.FavorStock:
        """查询批次详情.

        GET /v3/marketing/favor/stocks/{stock_id}

        Args:
            **fields: FavorStockParams 请求字段。

        Returns:
            res.FavorStock，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.get", fields)

    async def merchants(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockMerchants:
        """查询代金券可用商户.

        GET /v3/marketing/favor/stocks/{stock_id}/merchants

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockMerchants，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.marketing.favor.stocks.merchants", fields
        )

    async def items(
        self, **fields: Unpack[req.FavorStockScopeParams]
    ) -> res.FavorStockItems:
        """查询代金券可用单品.

        GET /v3/marketing/favor/stocks/{stock_id}/items

        Args:
            **fields: FavorStockScopeParams 请求字段。

        Returns:
            res.FavorStockItems，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.items", fields)

    async def use_flow(self, **fields: Unpack[req.FavorFlowParams]) -> res.FavorFlow:
        """申请批次核销明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/use-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.flows.use", fields)

    async def refund_flow(self, **fields: Unpack[req.FavorFlowParams]) -> res.FavorFlow:
        """申请批次退款明细，下载链接 30 秒有效.

        GET /v3/marketing/favor/stocks/{stock_id}/refund-flow

        Args:
            **fields: FavorFlowParams 请求字段。

        Returns:
            res.FavorFlow，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.flows.refund", fields)

    async def download(
        self, result: res.FavorFlow, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.favor_flow(result, **limits)

    async def download_to_file(
        self,
        result: res.FavorFlow,
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file(
            "favor_flow", result, path, **limits
        )


class MerchantMarketingFavorUsersCouponsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor.users.coupons 资源."""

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
        return await self._client._execute("v3.marketing.favor.coupons.list", fields)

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
        return await self._client._execute("v3.marketing.favor.coupons.send", fields)

    async def get(self, **fields: Unpack[req.FavorCouponGetParams]) -> res.FavorCoupon:
        """查询代金券详情.

        GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}

        Args:
            **fields: FavorCouponGetParams 请求字段。

        Returns:
            res.FavorCoupon，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.coupons.get", fields)


class MerchantMarketingFavorUsersAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor.users 资源."""

    @cached_property
    def coupons(self) -> MerchantMarketingFavorUsersCouponsAPI:
        """访问 coupons 资源."""
        return self.__dict__.setdefault(
            "coupons", MerchantMarketingFavorUsersCouponsAPI(self._client)
        )


class MerchantMarketingFavorCallbacksAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor.callbacks 资源."""

    async def get(
        self, **fields: Unpack[req.FavorCallbackGetParams]
    ) -> res.FavorCallback:
        """查询代金券消息通知地址.

        GET /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackGetParams 请求字段。

        Returns:
            res.FavorCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.callbacks.get", fields)

    async def set(
        self, **fields: Unpack[req.FavorCallbackSetParams]
    ) -> res.FavorCallbackUpdated:
        """设置代金券核销通知地址和回传 OpenID 的应用.

        POST /v3/marketing/favor/callbacks

        Args:
            **fields: FavorCallbackSetParams 请求字段。

        Returns:
            res.FavorCallbackUpdated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.callbacks.set", fields)


class MerchantMarketingFavorMediaAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor.media 资源."""

    async def image_upload(
        self, **fields: Unpack[req.MarketingImageParams]
    ) -> res.MarketingImage:
        """上传营销图片，返回永久媒体地址.

        POST /v3/marketing/favor/media/image-upload

        Args:
            **fields: MarketingImageParams 请求字段。

        Returns:
            res.MarketingImage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.media.upload", fields)


class MerchantMarketingFavorAPI(Resource[AsyncExecutor]):
    """merchant.marketing.favor 资源."""

    async def coupon_stocks(
        self, **fields: Unpack[req.FavorStockCreateParams]
    ) -> res.FavorStockCreated:
        """创建代金券批次.

        POST /v3/marketing/favor/coupon-stocks

        Args:
            **fields: FavorStockCreateParams 请求字段。

        Returns:
            res.FavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.favor.stocks.create", fields)

    @cached_property
    def stocks(self) -> MerchantMarketingFavorStocksAPI:
        """访问 stocks 资源."""
        return self.__dict__.setdefault(
            "stocks", MerchantMarketingFavorStocksAPI(self._client)
        )

    @cached_property
    def users(self) -> MerchantMarketingFavorUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", MerchantMarketingFavorUsersAPI(self._client)
        )

    @cached_property
    def callbacks(self) -> MerchantMarketingFavorCallbacksAPI:
        """访问 callbacks 资源."""
        return self.__dict__.setdefault(
            "callbacks", MerchantMarketingFavorCallbacksAPI(self._client)
        )

    @cached_property
    def media(self) -> MerchantMarketingFavorMediaAPI:
        """访问 media 资源."""
        return self.__dict__.setdefault(
            "media", MerchantMarketingFavorMediaAPI(self._client)
        )


class MerchantMarketingPartnershipsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.partnerships 资源."""

    async def build(
        self, **fields: Unpack[req.MarketingPartnershipBuildParams]
    ) -> res.MarketingPartnership:
        """建立营销合作关系，使用唯一的 Idempotency-Key.

        POST /v3/marketing/partnerships/build

        Args:
            **fields: MarketingPartnershipBuildParams 请求字段。

        Returns:
            res.MarketingPartnership，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.partnerships.build", fields)

    async def list(
        self, **fields: Unpack[req.MarketingPartnershipListParams]
    ) -> res.MarketingPartnershipPage:
        """按批次及合作方查询营销合作关系.

        GET /v3/marketing/partnerships

        Args:
            **fields: MarketingPartnershipListParams 请求字段。

        Returns:
            res.MarketingPartnershipPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.partnerships.list", fields)


class MerchantMarketingBusiFavorStocksAPI(Resource[AsyncExecutor]):
    """merchant.marketing.busi_favor.stocks 资源."""

    async def create(
        self, **fields: Unpack[req.BusiFavorStockCreateParams]
    ) -> res.BusiFavorStockCreated:
        """创建商家券批次，保留商户请求单号.

        POST /v3/marketing/busifavor/stocks

        Args:
            **fields: BusiFavorStockCreateParams 请求字段。

        Returns:
            res.BusiFavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.marketing.busiFavor.stocks.create", fields
        )


class MerchantMarketingBusiFavorUsersCouponsAppidsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.busi_favor.users.coupons.appids 资源."""

    async def get(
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
        return await self._client._execute("v3.marketing.busiFavor.coupons.get", fields)


class MerchantMarketingBusiFavorUsersCouponsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.busi_favor.users.coupons 资源."""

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
        return await self._client._execute(
            "v3.marketing.busiFavor.coupons.list", fields
        )

    @cached_property
    def appids(self) -> MerchantMarketingBusiFavorUsersCouponsAppidsAPI:
        """访问 appids 资源."""
        return self.__dict__.setdefault(
            "appids", MerchantMarketingBusiFavorUsersCouponsAppidsAPI(self._client)
        )


class MerchantMarketingBusiFavorUsersAPI(Resource[AsyncExecutor]):
    """merchant.marketing.busi_favor.users 资源."""

    @cached_property
    def coupons(self) -> MerchantMarketingBusiFavorUsersCouponsAPI:
        """访问 coupons 资源."""
        return self.__dict__.setdefault(
            "coupons", MerchantMarketingBusiFavorUsersCouponsAPI(self._client)
        )


class MerchantMarketingBusiFavorAPI(Resource[AsyncExecutor]):
    """merchant.marketing.busi_favor 资源."""

    @cached_property
    def stocks(self) -> MerchantMarketingBusiFavorStocksAPI:
        """访问 stocks 资源."""
        return self.__dict__.setdefault(
            "stocks", MerchantMarketingBusiFavorStocksAPI(self._client)
        )

    @cached_property
    def users(self) -> MerchantMarketingBusiFavorUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", MerchantMarketingBusiFavorUsersAPI(self._client)
        )


class MerchantMarketingMemberCardOpenCardsCodesAPI(Resource[AsyncExecutor]):
    """merchant.marketing.member_card_open.cards.codes 资源."""

    async def rights(self, **fields: Unpack[req.MemberCardRightsParams]) -> None:
        """更新微信会员卡积分、专享价、发票或专属咨询信息.

        PATCH /v3/marketing/membercard-open/cards/{card_id}/codes/{code}/rights

        Args:
            **fields: MemberCardRightsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.memberCards.setRights", fields)


class MerchantMarketingMemberCardOpenCardsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.member_card_open.cards 资源."""

    @cached_property
    def codes(self) -> MerchantMarketingMemberCardOpenCardsCodesAPI:
        """访问 codes 资源."""
        return self.__dict__.setdefault(
            "codes", MerchantMarketingMemberCardOpenCardsCodesAPI(self._client)
        )


class MerchantMarketingMemberCardOpenAPI(Resource[AsyncExecutor]):
    """merchant.marketing.member_card_open 资源."""

    @cached_property
    def cards(self) -> MerchantMarketingMemberCardOpenCardsAPI:
        """访问 cards 资源."""
        return self.__dict__.setdefault(
            "cards", MerchantMarketingMemberCardOpenCardsAPI(self._client)
        )


class MerchantMarketingPayGiftActivityActivitiesMerchantsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.pay_gift_activity.activities.merchants 资源."""

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftMerchantPage:
        """查询存量支付有礼活动的发券商户.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftMerchantPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.marketing.payGifts.merchants.list", fields
        )

    async def add(
        self, **fields: Unpack[req.PayGiftAddParams]
    ) -> res.PayGiftMerchantsAdded:
        """新增存量支付有礼活动的发券商户，须核对失败列表.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add

        Args:
            **fields: PayGiftAddParams 请求字段。

        Returns:
            res.PayGiftMerchantsAdded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.marketing.payGifts.merchants.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.PayGiftRemoveParams]
    ) -> res.PayGiftMerchantsRemoved:
        """移除存量支付有礼活动的发券商户.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete

        Args:
            **fields: PayGiftRemoveParams 请求字段。

        Returns:
            res.PayGiftMerchantsRemoved，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.marketing.payGifts.merchants.remove", fields
        )


class MerchantMarketingPayGiftActivityActivitiesGoodsAPI(Resource[AsyncExecutor]):
    """merchant.marketing.pay_gift_activity.activities.goods 资源."""

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftGoodsPage:
        """查询存量支付有礼活动的指定商品.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftGoodsPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.payGifts.goods.list", fields)


class MerchantMarketingPayGiftActivityActivitiesAPI(Resource[AsyncExecutor]):
    """merchant.marketing.pay_gift_activity.activities 资源."""

    async def get(self, **fields: Unpack[req.PayGiftGetParams]) -> res.PayGiftActivity:
        """查询存量支付有礼活动详情.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftActivity，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.payGifts.get", fields)

    async def list(self, **fields: Unpack[req.PayGiftListParams]) -> res.PayGiftPage:
        """分页查询存量支付有礼活动，页码从零开始.

        GET /v3/marketing/paygiftactivity/activities

        Args:
            **fields: PayGiftListParams 请求字段。

        Returns:
            res.PayGiftPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.payGifts.list", fields)

    async def terminate(
        self, **fields: Unpack[req.PayGiftGetParams]
    ) -> res.PayGiftTerminated:
        """终止存量支付有礼活动，签名正文为空.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftTerminated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.payGifts.terminate", fields)

    @cached_property
    def merchants(self) -> MerchantMarketingPayGiftActivityActivitiesMerchantsAPI:
        """访问 merchants 资源."""
        return self.__dict__.setdefault(
            "merchants",
            MerchantMarketingPayGiftActivityActivitiesMerchantsAPI(self._client),
        )

    @cached_property
    def goods(self) -> MerchantMarketingPayGiftActivityActivitiesGoodsAPI:
        """访问 goods 资源."""
        return self.__dict__.setdefault(
            "goods", MerchantMarketingPayGiftActivityActivitiesGoodsAPI(self._client)
        )


class MerchantMarketingPayGiftActivityAPI(Resource[AsyncExecutor]):
    """merchant.marketing.pay_gift_activity 资源."""

    async def unique_threshold_activity(
        self, **fields: Unpack[req.PayGiftCreateParams]
    ) -> res.PayGiftCreated:
        """创建支付有礼全场满额送，仅限仍有权限的存量接入.

        POST /v3/marketing/paygiftactivity/unique-threshold-activity

        Args:
            **fields: PayGiftCreateParams 请求字段。

        Returns:
            res.PayGiftCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.marketing.payGifts.create", fields)

    @cached_property
    def activities(self) -> MerchantMarketingPayGiftActivityActivitiesAPI:
        """访问 activities 资源."""
        return self.__dict__.setdefault(
            "activities", MerchantMarketingPayGiftActivityActivitiesAPI(self._client)
        )


class MerchantMarketingAPI(Resource[AsyncExecutor]):
    """merchant.marketing 资源."""

    @cached_property
    def favor(self) -> MerchantMarketingFavorAPI:
        """访问 favor 资源."""
        return self.__dict__.setdefault(
            "favor", MerchantMarketingFavorAPI(self._client)
        )

    @cached_property
    def partnerships(self) -> MerchantMarketingPartnershipsAPI:
        """访问 partnerships 资源."""
        return self.__dict__.setdefault(
            "partnerships", MerchantMarketingPartnershipsAPI(self._client)
        )

    @cached_property
    def busi_favor(self) -> MerchantMarketingBusiFavorAPI:
        """访问 busi_favor 资源."""
        return self.__dict__.setdefault(
            "busi_favor", MerchantMarketingBusiFavorAPI(self._client)
        )

    @cached_property
    def member_card_open(self) -> MerchantMarketingMemberCardOpenAPI:
        """访问 member_card_open 资源."""
        return self.__dict__.setdefault(
            "member_card_open", MerchantMarketingMemberCardOpenAPI(self._client)
        )

    @cached_property
    def pay_gift_activity(self) -> MerchantMarketingPayGiftActivityAPI:
        """访问 pay_gift_activity 资源."""
        return self.__dict__.setdefault(
            "pay_gift_activity", MerchantMarketingPayGiftActivityAPI(self._client)
        )
