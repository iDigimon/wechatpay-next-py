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


class PartnerMarketingFavorStocksAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor.stocks 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.start", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.pause", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.restart", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.list", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.get", fields
        )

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
            "v3.partner.marketing.favor.stocks.merchants", fields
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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.items", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.flows.use", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.flows.refund", fields
        )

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


class PartnerMarketingFavorUsersCouponsAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor.users.coupons 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.favor.coupons.list", fields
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
        return await self._client._execute(
            "v3.partner.marketing.favor.coupons.send", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.coupons.get", fields
        )


class PartnerMarketingFavorUsersAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor.users 资源."""

    @cached_property
    def coupons(self) -> PartnerMarketingFavorUsersCouponsAPI:
        """访问 coupons 资源."""
        return self.__dict__.setdefault(
            "coupons", PartnerMarketingFavorUsersCouponsAPI(self._client)
        )


class PartnerMarketingFavorCallbacksAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor.callbacks 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.favor.callbacks.get", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.favor.callbacks.set", fields
        )


class PartnerMarketingFavorMediaAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor.media 资源."""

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
        return await self._client._execute("v3.partner.marketing.media.upload", fields)


class PartnerMarketingFavorAPI(Resource[AsyncExecutor]):
    """partner.marketing.favor 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.favor.stocks.create", fields
        )

    @cached_property
    def stocks(self) -> PartnerMarketingFavorStocksAPI:
        """访问 stocks 资源."""
        return self.__dict__.setdefault(
            "stocks", PartnerMarketingFavorStocksAPI(self._client)
        )

    @cached_property
    def users(self) -> PartnerMarketingFavorUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", PartnerMarketingFavorUsersAPI(self._client)
        )

    @cached_property
    def callbacks(self) -> PartnerMarketingFavorCallbacksAPI:
        """访问 callbacks 资源."""
        return self.__dict__.setdefault(
            "callbacks", PartnerMarketingFavorCallbacksAPI(self._client)
        )

    @cached_property
    def media(self) -> PartnerMarketingFavorMediaAPI:
        """访问 media 资源."""
        return self.__dict__.setdefault(
            "media", PartnerMarketingFavorMediaAPI(self._client)
        )


class PartnerMarketingPartnershipsAPI(Resource[AsyncExecutor]):
    """partner.marketing.partnerships 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.partnerships.build", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.partnerships.list", fields
        )


class PartnerMarketingBusiFavorStocksAPI(Resource[AsyncExecutor]):
    """partner.marketing.busi_favor.stocks 资源."""

    async def create(
        self, **fields: Unpack[req.PartnerBusiFavorStockCreateParams]
    ) -> res.BusiFavorStockCreated:
        """创建商家券批次，保留商户请求单号.

        POST /v3/marketing/busifavor/stocks

        Args:
            **fields: PartnerBusiFavorStockCreateParams 请求字段。

        Returns:
            res.BusiFavorStockCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.busiFavor.stocks.create", fields
        )


class PartnerMarketingBusiFavorUsersCouponsAppidsAPI(Resource[AsyncExecutor]):
    """partner.marketing.busi_favor.users.coupons.appids 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.busiFavor.coupons.get", fields
        )


class PartnerMarketingBusiFavorUsersCouponsAPI(Resource[AsyncExecutor]):
    """partner.marketing.busi_favor.users.coupons 资源."""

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
            "v3.partner.marketing.busiFavor.coupons.list", fields
        )

    @cached_property
    def appids(self) -> PartnerMarketingBusiFavorUsersCouponsAppidsAPI:
        """访问 appids 资源."""
        return self.__dict__.setdefault(
            "appids", PartnerMarketingBusiFavorUsersCouponsAppidsAPI(self._client)
        )


class PartnerMarketingBusiFavorUsersAPI(Resource[AsyncExecutor]):
    """partner.marketing.busi_favor.users 资源."""

    @cached_property
    def coupons(self) -> PartnerMarketingBusiFavorUsersCouponsAPI:
        """访问 coupons 资源."""
        return self.__dict__.setdefault(
            "coupons", PartnerMarketingBusiFavorUsersCouponsAPI(self._client)
        )


class PartnerMarketingBusiFavorAPI(Resource[AsyncExecutor]):
    """partner.marketing.busi_favor 资源."""

    @cached_property
    def stocks(self) -> PartnerMarketingBusiFavorStocksAPI:
        """访问 stocks 资源."""
        return self.__dict__.setdefault(
            "stocks", PartnerMarketingBusiFavorStocksAPI(self._client)
        )

    @cached_property
    def users(self) -> PartnerMarketingBusiFavorUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", PartnerMarketingBusiFavorUsersAPI(self._client)
        )


class PartnerMarketingMemberCardOpenCardsCodesAPI(Resource[AsyncExecutor]):
    """partner.marketing.member_card_open.cards.codes 资源."""

    async def rights(self, **fields: Unpack[req.PartnerMemberCardRightsParams]) -> None:
        """更新微信会员卡积分、专享价、发票或专属咨询信息.

        PATCH /v3/marketing/membercard-open/cards/{card_id}/codes/{code}/rights

        Args:
            **fields: PartnerMemberCardRightsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.memberCards.setRights", fields
        )


class PartnerMarketingMemberCardOpenCardsAPI(Resource[AsyncExecutor]):
    """partner.marketing.member_card_open.cards 资源."""

    @cached_property
    def codes(self) -> PartnerMarketingMemberCardOpenCardsCodesAPI:
        """访问 codes 资源."""
        return self.__dict__.setdefault(
            "codes", PartnerMarketingMemberCardOpenCardsCodesAPI(self._client)
        )


class PartnerMarketingMemberCardOpenAPI(Resource[AsyncExecutor]):
    """partner.marketing.member_card_open 资源."""

    @cached_property
    def cards(self) -> PartnerMarketingMemberCardOpenCardsAPI:
        """访问 cards 资源."""
        return self.__dict__.setdefault(
            "cards", PartnerMarketingMemberCardOpenCardsAPI(self._client)
        )


class PartnerMarketingPartnerDeliveryPlanDeliveryPlansAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.delivery_plan.delivery_plans 资源."""

    async def create(
        self, **fields: Unpack[req.DeliveryPlanCreateParams]
    ) -> res.DeliveryPlanResult:
        """按品牌创建单券或多次优惠投放计划.

        POST /v3/marketing/partner/delivery-plan/delivery-plans

        Args:
            **fields: DeliveryPlanCreateParams 请求字段。

        Returns:
            res.DeliveryPlanResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.deliveryPlans.create", fields
        )

    async def delivery_plans(
        self, **fields: Unpack[req.DeliveryPlanListParams]
    ) -> res.DeliveryPlanPage:
        """按品牌、计划和审核状态分页查询投放计划.

        GET /v3/marketing/partner/delivery-plan/delivery-plans/{brand_id}/delivery-plans

        Args:
            **fields: DeliveryPlanListParams 请求字段。

        Returns:
            res.DeliveryPlanPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.deliveryPlans.list", fields
        )

    async def update(
        self, **fields: Unpack[req.DeliveryPlanUpdateParams]
    ) -> res.DeliveryPlanResult:
        """部分更新投放计划，修改名称需重新审核.

        PATCH /v3/marketing/partner/delivery-plan/delivery-plans/{plan_id}

        Args:
            **fields: DeliveryPlanUpdateParams 请求字段。

        Returns:
            res.DeliveryPlanResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.deliveryPlans.update", fields
        )

    async def terminate(
        self, **fields: Unpack[req.DeliveryPlanTerminateParams]
    ) -> None:
        """终止投放计划，仅对路径签名，无请求正文.

        POST /v3/marketing/partner/delivery-plan/delivery-plans/{plan_id}/terminate

        Args:
            **fields: DeliveryPlanTerminateParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.deliveryPlans.terminate", fields
        )


class PartnerMarketingPartnerDeliveryPlanAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.delivery_plan 资源."""

    @cached_property
    def delivery_plans(self) -> PartnerMarketingPartnerDeliveryPlanDeliveryPlansAPI:
        """访问 delivery_plans 资源."""
        return self.__dict__.setdefault(
            "delivery_plans",
            PartnerMarketingPartnerDeliveryPlanDeliveryPlansAPI(self._client),
        )

    async def notify_url(
        self, **fields: Unpack[req.DeliveryPlanCallbackParams]
    ) -> res.DeliveryPlanCallback:
        """配置投放计划通知地址，路径中的服务商号取自签名配置.

        POST /v3/marketing/partner/delivery-plan/{sp_mchid}/notify-url

        Args:
            **fields: DeliveryPlanCallbackParams 请求字段。

        Returns:
            res.DeliveryPlanCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.deliveryPlans.callbacks.set", fields
        )


class PartnerMarketingPartnerProductCouponMediaAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon.media 资源."""

    async def upload_image(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.media.upload", fields
        )


class PartnerMarketingPartnerProductCouponProductCouponsStocksAPI(
    Resource[AsyncExecutor]
):
    """partner.marketing.partner.product_coupon.product_coupons.stocks 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.create", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.list", fields
        )

    async def get(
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
        return await self._client._execute(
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
        return await self._client._execute(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.updateBudget", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.deactivate", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.associateStores", fields
        )

    async def associated_stores(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.listStores", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.disassociateStores", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stocks.uploadCodes", fields
        )


class PartnerMarketingPartnerProductCouponProductCouponsStockBundlesAPI(
    Resource[AsyncExecutor]
):
    """partner.marketing.partner.product_coupon.product_coupons.stock_bundles 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stockBundles.create", fields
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
        return await self._client._execute(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stockBundles.updateBudget", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stockBundles.associateStores", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.stockBundles.disassociateStores",
            fields,
        )


class PartnerMarketingPartnerProductCouponProductCouponsAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon.product_coupons 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.create", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.update", fields
        )

    async def get(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.get", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.deactivate", fields
        )

    @cached_property
    def stocks(self) -> PartnerMarketingPartnerProductCouponProductCouponsStocksAPI:
        """访问 stocks 资源."""
        return self.__dict__.setdefault(
            "stocks",
            PartnerMarketingPartnerProductCouponProductCouponsStocksAPI(self._client),
        )

    @cached_property
    def stock_bundles(
        self,
    ) -> PartnerMarketingPartnerProductCouponProductCouponsStockBundlesAPI:
        """访问 stock_bundles 资源."""
        return self.__dict__.setdefault(
            "stock_bundles",
            PartnerMarketingPartnerProductCouponProductCouponsStockBundlesAPI(
                self._client
            ),
        )


class PartnerMarketingPartnerProductCouponNotifyConfigsAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon.notify_configs 资源."""

    async def get(
        self, **fields: Unpack[req.ProductCouponCallbackGetParams]
    ) -> res.ProductCouponCallback:
        """查询服务商级商品券事件通知地址.

        GET /v3/marketing/partner/product-coupon/notify-configs

        Args:
            **fields: ProductCouponCallbackGetParams 请求字段。

        Returns:
            res.ProductCouponCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.callbacks.get", fields
        )

    async def set(
        self, **fields: Unpack[req.ProductCouponCallbackSetParams]
    ) -> res.ProductCouponCallback:
        """设置服务商级领券与图片生成通知地址.

        POST /v3/marketing/partner/product-coupon/notify-configs

        Args:
            **fields: ProductCouponCallbackSetParams 请求字段。

        Returns:
            res.ProductCouponCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.callbacks.set", fields
        )


class PartnerMarketingPartnerProductCouponImageGenerationTasksAPI(
    Resource[AsyncExecutor]
):
    """partner.marketing.partner.product_coupon.image_generation_tasks 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.ProductCouponImageCreateByCombineImageParams]
    ) -> res.ProductCouponImageReceipt: ...
    @overload
    async def create(
        self, **fields: Unpack[req.ProductCouponImageCreateByCutOutParams]
    ) -> res.ProductCouponImageReceipt: ...
    async def create(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.imageTasks.create", fields
        )

    async def get(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.imageTasks.get", fields
        )


class PartnerMarketingPartnerProductCouponUsersCouponsAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon.users.coupons 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.send", fields
        )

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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.confirm", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.use", fields
        )

    async def get(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.get", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.list", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.deactivate", fields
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.return", fields
        )


class PartnerMarketingPartnerProductCouponUsersCouponBundlesAPI(
    Resource[AsyncExecutor]
):
    """partner.marketing.partner.product_coupon.users.coupon_bundles 资源."""

    async def send(
        self, **fields: Unpack[req.ProductUserBundleSendParams]
    ) -> res.ProductUserBundle:
        """向用户发放多次优惠券组，首次只发第一张.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupon-bundles

        Args:
            **fields: ProductUserBundleSendParams 请求字段。

        Returns:
            res.ProductUserBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.userBundles.send", fields
        )

    async def deactivate(
        self, **fields: Unpack[req.ProductUserBundleDeactivateParams]
    ) -> res.ProductUserBundle:
        """按用户券组 ID 失效整组商品券.

        POST /v3/marketing/partner/product-coupon/users/{openid}/coupon-bundles/{user_coupon_bundle_id}/deactivate

        Args:
            **fields: ProductUserBundleDeactivateParams 请求字段。

        Returns:
            res.ProductUserBundle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.userBundles.deactivate", fields
        )


class PartnerMarketingPartnerProductCouponUsersAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon.users 资源."""

    @cached_property
    def coupons(self) -> PartnerMarketingPartnerProductCouponUsersCouponsAPI:
        """访问 coupons 资源."""
        return self.__dict__.setdefault(
            "coupons", PartnerMarketingPartnerProductCouponUsersCouponsAPI(self._client)
        )

    async def pre_send_coupon(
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
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.users.preSend", fields
        )

    @cached_property
    def coupon_bundles(
        self,
    ) -> PartnerMarketingPartnerProductCouponUsersCouponBundlesAPI:
        """访问 coupon_bundles 资源."""
        return self.__dict__.setdefault(
            "coupon_bundles",
            PartnerMarketingPartnerProductCouponUsersCouponBundlesAPI(self._client),
        )

    async def pre_send_coupon_bundle(
        self, **fields: Unpack[req.ProductUserBundlePreSendParams]
    ) -> res.ProductUserPreSendToken:
        """为多次优惠领券组件获取预发券凭据.

        POST /v3/marketing/partner/product-coupon/users/{openid}/pre-send-coupon-bundle

        Args:
            **fields: ProductUserBundlePreSendParams 请求字段。

        Returns:
            res.ProductUserPreSendToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.productCoupons.userBundles.preSend", fields
        )


class PartnerMarketingPartnerProductCouponAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner.product_coupon 资源."""

    @cached_property
    def media(self) -> PartnerMarketingPartnerProductCouponMediaAPI:
        """访问 media 资源."""
        return self.__dict__.setdefault(
            "media", PartnerMarketingPartnerProductCouponMediaAPI(self._client)
        )

    @cached_property
    def product_coupons(self) -> PartnerMarketingPartnerProductCouponProductCouponsAPI:
        """访问 product_coupons 资源."""
        return self.__dict__.setdefault(
            "product_coupons",
            PartnerMarketingPartnerProductCouponProductCouponsAPI(self._client),
        )

    @cached_property
    def notify_configs(self) -> PartnerMarketingPartnerProductCouponNotifyConfigsAPI:
        """访问 notify_configs 资源."""
        return self.__dict__.setdefault(
            "notify_configs",
            PartnerMarketingPartnerProductCouponNotifyConfigsAPI(self._client),
        )

    @cached_property
    def image_generation_tasks(
        self,
    ) -> PartnerMarketingPartnerProductCouponImageGenerationTasksAPI:
        """访问 image_generation_tasks 资源."""
        return self.__dict__.setdefault(
            "image_generation_tasks",
            PartnerMarketingPartnerProductCouponImageGenerationTasksAPI(self._client),
        )

    @cached_property
    def users(self) -> PartnerMarketingPartnerProductCouponUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", PartnerMarketingPartnerProductCouponUsersAPI(self._client)
        )


class PartnerMarketingPartnerAPI(Resource[AsyncExecutor]):
    """partner.marketing.partner 资源."""

    @cached_property
    def delivery_plan(self) -> PartnerMarketingPartnerDeliveryPlanAPI:
        """访问 delivery_plan 资源."""
        return self.__dict__.setdefault(
            "delivery_plan", PartnerMarketingPartnerDeliveryPlanAPI(self._client)
        )

    @cached_property
    def product_coupon(self) -> PartnerMarketingPartnerProductCouponAPI:
        """访问 product_coupon 资源."""
        return self.__dict__.setdefault(
            "product_coupon", PartnerMarketingPartnerProductCouponAPI(self._client)
        )


class PartnerMarketingPayGiftActivityActivitiesMerchantsAPI(Resource[AsyncExecutor]):
    """partner.marketing.pay_gift_activity.activities.merchants 资源."""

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
            "v3.partner.marketing.payGifts.merchants.list", fields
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
            "v3.partner.marketing.payGifts.merchants.add", fields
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
            "v3.partner.marketing.payGifts.merchants.remove", fields
        )


class PartnerMarketingPayGiftActivityActivitiesGoodsAPI(Resource[AsyncExecutor]):
    """partner.marketing.pay_gift_activity.activities.goods 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.payGifts.goods.list", fields
        )


class PartnerMarketingPayGiftActivityActivitiesAPI(Resource[AsyncExecutor]):
    """partner.marketing.pay_gift_activity.activities 资源."""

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
        return await self._client._execute("v3.partner.marketing.payGifts.get", fields)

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
        return await self._client._execute("v3.partner.marketing.payGifts.list", fields)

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
        return await self._client._execute(
            "v3.partner.marketing.payGifts.terminate", fields
        )

    @cached_property
    def merchants(self) -> PartnerMarketingPayGiftActivityActivitiesMerchantsAPI:
        """访问 merchants 资源."""
        return self.__dict__.setdefault(
            "merchants",
            PartnerMarketingPayGiftActivityActivitiesMerchantsAPI(self._client),
        )

    @cached_property
    def goods(self) -> PartnerMarketingPayGiftActivityActivitiesGoodsAPI:
        """访问 goods 资源."""
        return self.__dict__.setdefault(
            "goods", PartnerMarketingPayGiftActivityActivitiesGoodsAPI(self._client)
        )


class PartnerMarketingPayGiftActivityAPI(Resource[AsyncExecutor]):
    """partner.marketing.pay_gift_activity 资源."""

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
        return await self._client._execute(
            "v3.partner.marketing.payGifts.create", fields
        )

    @cached_property
    def activities(self) -> PartnerMarketingPayGiftActivityActivitiesAPI:
        """访问 activities 资源."""
        return self.__dict__.setdefault(
            "activities", PartnerMarketingPayGiftActivityActivitiesAPI(self._client)
        )


class PartnerMarketingAPI(Resource[AsyncExecutor]):
    """partner.marketing 资源."""

    @cached_property
    def favor(self) -> PartnerMarketingFavorAPI:
        """访问 favor 资源."""
        return self.__dict__.setdefault("favor", PartnerMarketingFavorAPI(self._client))

    @cached_property
    def partnerships(self) -> PartnerMarketingPartnershipsAPI:
        """访问 partnerships 资源."""
        return self.__dict__.setdefault(
            "partnerships", PartnerMarketingPartnershipsAPI(self._client)
        )

    @cached_property
    def busi_favor(self) -> PartnerMarketingBusiFavorAPI:
        """访问 busi_favor 资源."""
        return self.__dict__.setdefault(
            "busi_favor", PartnerMarketingBusiFavorAPI(self._client)
        )

    @cached_property
    def member_card_open(self) -> PartnerMarketingMemberCardOpenAPI:
        """访问 member_card_open 资源."""
        return self.__dict__.setdefault(
            "member_card_open", PartnerMarketingMemberCardOpenAPI(self._client)
        )

    @cached_property
    def partner(self) -> PartnerMarketingPartnerAPI:
        """访问 partner 资源."""
        return self.__dict__.setdefault(
            "partner", PartnerMarketingPartnerAPI(self._client)
        )

    @cached_property
    def pay_gift_activity(self) -> PartnerMarketingPayGiftActivityAPI:
        """访问 pay_gift_activity 资源."""
        return self.__dict__.setdefault(
            "pay_gift_activity", PartnerMarketingPayGiftActivityAPI(self._client)
        )
