"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class FavorStockCreated(Response):
    """FavorStockCreated 响应字段.

    Attributes:
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
        create_time: 创建时间。必返。
    """

    stock_id: str
    create_time: str


class FavorStockStarted(Response):
    """FavorStockStarted 响应字段.

    Attributes:
        start_time: 批次激活时间。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
    """

    start_time: str
    stock_id: str


class FavorStockPaused(Response):
    """FavorStockPaused 响应字段.

    Attributes:
        pause_time: 批次暂停发放时间。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
    """

    pause_time: str
    stock_id: str


class FavorStockRestarted(Response):
    """FavorStockRestarted 响应字段.

    Attributes:
        restart_time: 批次恢复发放时间。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
    """

    restart_time: str
    stock_id: str


class FavorNormalCouponInfo(Response):
    """FavorNormalCouponInfo 响应字段.

    Attributes:
        coupon_amount: 券面额，单位为分。必返。
        transaction_minimum: 使用门槛，单位为分。必返。
    """

    coupon_amount: int
    transaction_minimum: int


class FavorDiscountInfo(Response):
    """FavorDiscountInfo 响应字段.

    Attributes:
        discount_amount_max: 最高折扣金额，单位为分。必返。
        discount_percent: 折扣百分比，例如 88 表示八八折。必返。
        transaction_minimum: 使用门槛，单位为分。可省略。
    """

    discount_amount_max: int
    discount_percent: int
    transaction_minimum: Optional[int] = None


class FavorCutToInfo(Response):
    """FavorCutToInfo 响应字段.

    Attributes:
        single_price_max: 单品最高价格，单位为分。必返。
        cut_to_price: 减至价格，单位为分。必返。
    """

    single_price_max: int
    cut_to_price: int


class FavorStockRules(Response):
    """FavorStockRules 响应字段.

    Attributes:
        max_coupons: 发放总上限，创建时为 5 至 1000 万张。必返。
        max_amount: 总预算，单位为分。固定面额时等于面额乘以发放总上限。必返。
        max_amount_by_day: 每日预算上限，单位为分，创建时不可超过总预算。必返。
        fixed_normal_coupon: 固定面额满减券规则。可省略。
        max_coupons_per_user: 每人可领张数，创建时为 1 至 60，不能超过发放总上限。必返。
        coupon_type: 券类型，NORMAL 为满减券，CUT_TO 为减至券。可省略。
        goods_tag: 订单优惠标记，须与下单时提供的值一致。可省略。
        trade_type: 可使用此券的支付方式。可省略。
        combine_use: 能否与同一商户创建的其他券叠加。可省略。
        fixed_discount_coupon: 固定面额优惠券的减免规则。可省略。
    """

    max_coupons: int
    max_amount: int
    max_amount_by_day: int
    fixed_normal_coupon: Optional[FavorNormalCouponInfo] = None
    max_coupons_per_user: int
    coupon_type: Optional[Literal["NORMAL", "CUT_TO"]] = None
    goods_tag: Optional[list[str]] = None
    trade_type: Optional[
        list[Literal["MICROAPP", "APPPAY", "PPAY", "CARD", "FACE", "OTHER"]]
    ] = None
    combine_use: Optional[bool] = None
    fixed_discount_coupon: Optional[FavorDiscountInfo] = None


class FavorRegion(Response):
    """FavorRegion 响应字段.

    Attributes:
        type: 优惠可用地区的行政区划层级。可省略。
        province: 适用地区的省级区域。可省略。
        city: 适用地区的城市。可省略。
        district: 适用地区的区县。可省略。
        country: 适用地区的国家或地区。可省略。
    """

    type: Optional[Literal["PROVINCE", "CITY", "DISTRICT", "COUNTRY"]] = None
    province: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    country: Optional[str] = None


class FavorStock(Response):
    """FavorStock 响应字段.

    Attributes:
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必返。
        stock_name: 批次名称，最多 9 个汉字或 20 个英文字母。必返。
        status: 未激活、审核中、运行中、已停止或暂停发放。必返。
        create_time: 创建时间。必返。
        description: 用户可见的使用说明。必返。
        stock_use_rule: 批次发放规则。可省略。
        available_begin_time: 可用开始时间，使用 RFC 3339 格式。必返。
        available_end_time: 可用结束时间，使用 RFC 3339 格式。必返。
        distributed_coupons: 已发放的数量。必返。
        no_cash: true 为免充值，false 为预充值。预充值批次激活时锁定预算。必返。
        start_time: 批次激活时间。可省略。
        stop_time: 批次停止时间。可省略。
        cut_to_message: 单品减至指定价格的优惠规则。可省略。
        singleitem: 是否为单品券。必返。
        stock_type: 批次类型。新建批次仅支持 NORMAL 固定面额满减券。必返。
        card_id: 微信卡包中的卡券标识。可省略。
        business_type: MULTIUSE 表示消费金。可省略。
        available_region_list: 可用地区列表。可省略。
        available_industry_list: 可用行业列表。可省略。
    """

    stock_id: str
    stock_creator_mchid: str
    stock_name: str
    status: Literal["unactivated", "audit", "running", "stoped", "paused"]
    create_time: str
    description: str
    stock_use_rule: Optional[FavorStockRules] = None
    available_begin_time: str
    available_end_time: str
    distributed_coupons: int
    no_cash: bool
    start_time: Optional[str] = None
    stop_time: Optional[str] = None
    cut_to_message: Optional[FavorCutToInfo] = None
    singleitem: bool
    stock_type: Literal["NORMAL", "DISCOUNT_CUT", "OTHER"]
    card_id: Optional[str] = None
    business_type: Optional[Literal["MULTIUSE"]] = None
    available_region_list: Optional[list[FavorRegion]] = None
    available_industry_list: Optional[list[str]] = None


class FavorStockPage(Response):
    """FavorStockPage 响应字段.

    Attributes:
        total_count: 符合查询条件的记录数。必返。
        data: 当前页的业务记录列表。可省略。
        limit: 每页条数。必返。
        offset: 分页页码，从 0 开始。必返。
    """

    total_count: int
    data: Optional[list[FavorStock]] = None
    limit: int
    offset: int


class FavorStockMerchants(Response):
    """FavorStockMerchants 响应字段.

    Attributes:
        total_count: 符合查询条件的记录数。必返。
        data: 当前页的业务记录列表。可省略。
        offset: 分页页码，从 0 开始。必返。
        limit: 每页条数。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
    """

    total_count: int
    data: Optional[list[str]] = None
    offset: int
    limit: int
    stock_id: str


class FavorStockItems(Response):
    """FavorStockItems 响应字段.

    Attributes:
        total_count: 符合查询条件的记录数。必返。
        data: 当前页的业务记录列表。可省略。
        offset: 分页页码，从 0 开始。必返。
        limit: 每页条数。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
    """

    total_count: int
    data: Optional[list[str]] = None
    offset: int
    limit: int
    stock_id: str


class FavorCouponSent(Response):
    """FavorCouponSent 响应字段.

    Attributes:
        coupon_id: 微信支付券号，最长 20 个字符。必返，最多 20 个字符。
    """

    coupon_id: str


class FavorCoupon(Response):
    """FavorCoupon 响应字段.

    Attributes:
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必返。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必返，最多 20 个字符。
        coupon_id: 微信支付券号，最长 20 个字符。必返，最多 20 个字符。
        cut_to_message: 单品减至指定价格的优惠规则。可省略。
        coupon_name: 代金券或消费金名称。必返。
        status: 可用、已实扣、已过期、已回收或已失效。必返。
        description: 用户可见的使用说明。必返。
        create_time: 创建时间。必返。
        coupon_type: 券类型，NORMAL 为满减券，CUT_TO 为减至券。必返。
        no_cash: true 为免充值，false 为预充值。预充值批次激活时锁定预算。必返。
        available_begin_time: 可用开始时间，使用 RFC 3339 格式。必返。
        available_end_time: 可用结束时间，使用 RFC 3339 格式。必返。
        singleitem: 是否为单品券。必返。
        normal_coupon_information: 满减券优惠规则。可省略。
        out_request_no: 商户单据号，建议由商户号、日期和流水号组成。保存原单号并确保全局唯一。可省略，最多 128 个字符。
        available_balance: 消费金剩余金额，单位为分。可省略。
        business_type: MULTIUSE 表示消费金。可省略。
        discount_msg: 折扣券优惠规则。可省略。
    """

    stock_creator_mchid: str
    stock_id: str
    coupon_id: str
    cut_to_message: Optional[FavorCutToInfo] = None
    coupon_name: str
    status: Literal["SENDED", "USED", "EXPIRED", "RECOVER", "REVOKED"]
    description: str
    create_time: str
    coupon_type: Literal["NORMAL", "CUT_TO"]
    no_cash: bool
    available_begin_time: str
    available_end_time: str
    singleitem: bool
    normal_coupon_information: Optional[FavorNormalCouponInfo] = None
    out_request_no: Optional[str] = None
    available_balance: Optional[int] = None
    business_type: Optional[Literal["MULTIUSE"]] = None
    discount_msg: Optional[FavorDiscountInfo] = None


class FavorCouponPage(Response):
    """FavorCouponPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 符合查询条件的记录数。必返。
        limit: 每页条数。可省略。
        offset: 分页页码，从 0 开始。可省略。
    """

    data: Optional[list[FavorCoupon]] = None
    total_count: int
    limit: Optional[int] = None
    offset: Optional[int] = None


class FavorCallback(Response):
    """FavorCallback 响应字段.

    Attributes:
        notify_url: 代金券核销回调地址，须为不带参数的 HTTPS 地址。必返，最多 256 个字符。
        appid: 回传用户 OpenID 使用的 AppID。可省略，最多 32 个字符。
        mchid: 设置通知的创建方商户号。必返。
    """

    notify_url: str
    appid: Optional[str] = None
    mchid: str


class FavorCallbackUpdated(Response):
    """FavorCallbackUpdated 响应字段.

    Attributes:
        update_time: 更新时间。必返。
        notify_url: 代金券核销回调地址，须为不带参数的 HTTPS 地址。必返，最多 256 个字符。
        appid: 回传用户 OpenID 使用的 AppID。可省略，最多 32 个字符。
    """

    update_time: str
    notify_url: str
    appid: Optional[str] = None


class MarketingImage(Response):
    """MarketingImage 响应字段.

    Attributes:
        media_url: 营销图片永久地址，用于券、支付有礼等营销场景。必返，最多 256 个字符。
    """

    media_url: str


class FavorFlow(Response):
    """FavorFlow 响应字段.

    Attributes:
        url: 含下载凭证，30 秒内将原始响应传给本客户端的 marketing.favor.stocks.download 或 marketing.favor.stocks.download_to_file。必返。
        hash_type: 校验下载文件所用的摘要算法。必返。
        hash_value: 文件原文的 SHA1 摘要，下载时自动校验。必返，最多 40 个字符。
    """

    url: str
    hash_type: Literal["SHA1", "sha1"]
    hash_value: str


class MarketingPartnerInfo(Response):
    """MarketingPartnerInfo 响应字段.

    Attributes:
        type: 营销合作方的身份类型，区分应用和商户。必返。
        appid: 营销合作方的应用 AppID。可省略。
        merchant_id: 营销合作方商户号。可省略。
    """

    type: Literal["APPID", "MERCHANT"]
    appid: Optional[str] = None
    merchant_id: Optional[str] = None


class MarketingAuthorizedStock(Response):
    """MarketingAuthorizedStock 响应字段.

    Attributes:
        business_type: 合作方获授权的优惠券批次类型。必返。
        stock_id: 优惠券的发放批次标识。必返，最多 20 个字符。
    """

    business_type: Literal["FAVOR_STOCK", "BUSIFAVOR_STOCK"]
    stock_id: str


class MarketingPartnership(Response):
    """MarketingPartnership 响应字段.

    Attributes:
        partner: 营销合作方的类型与身份标识。必返。
        authorized_data: 授权合作方操作的营销批次信息。必返。
        build_time: 营销合作关系建立时间。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
        state: ESTABLISHED 为已建立，TERMINATED 为已终止。必返。
    """

    partner: MarketingPartnerInfo
    authorized_data: MarketingAuthorizedStock
    build_time: str
    create_time: str
    update_time: str
    state: Literal["ESTABLISHED", "TERMINATED"]


class MarketingPartnershipEntry(Response):
    """MarketingPartnershipEntry 响应字段.

    Attributes:
        partner: 营销合作方的类型与身份标识。必返。
        authorized_data: 授权合作方操作的营销批次信息。必返。
        build_time: 营销合作关系建立时间。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
        terminate_time: 终止合作的时间。可省略。
    """

    partner: MarketingPartnerInfo
    authorized_data: MarketingAuthorizedStock
    build_time: str
    create_time: str
    update_time: str
    terminate_time: Optional[str] = None


class MarketingPartnershipPage(Response):
    """MarketingPartnershipPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        offset: 分页起始偏移量，从 0 开始。必返。
        limit: 每页最多返回的记录数。必返。
        total_count: 第一页或查询结果为空时返回。可省略。
    """

    data: Optional[list[MarketingPartnershipEntry]] = None
    offset: int
    limit: int
    total_count: Optional[int] = None


class BusiFavorInfoDayRange(Response):
    """BusiFavorInfoDayRange 响应字段.

    Attributes:
        begin_time: 每日可用时段的起点，以距当日零点的秒数表示。可省略。
        end_time: 每日可用时段的终点，以距当日零点的秒数表示。可省略。
    """

    begin_time: Optional[int] = None
    end_time: Optional[int] = None


class BusiFavorInfoWeek(Response):
    """BusiFavorInfoWeek 响应字段.

    Attributes:
        week_day: 每周可用的日期，0 表示周日，1 至 6 表示周一至周六。可省略。
        available_day_time: 指定日期内每天可用的时段列表。可省略。
    """

    week_day: Optional[list[int]] = None
    available_day_time: Optional[list[BusiFavorInfoDayRange]] = None


class BusiFavorInfoDateRange(Response):
    """BusiFavorInfoDateRange 响应字段.

    Attributes:
        begin_time: 有效时段的起点。可省略。
        end_time: 有效时段的终点。可省略。
    """

    begin_time: Optional[str] = None
    end_time: Optional[str] = None


class BusiFavorInfoAvailability(Response):
    """BusiFavorInfoAvailability 响应字段.

    Attributes:
        available_begin_time: 优惠券可用期的起始时间。必返。
        available_end_time: 商家券可用期的截止时间。必返。
        available_day_after_receive: 券生效后可使用的天数，含生效日。可省略。
        available_week: 按星期设置的循环可用时段。可省略。
        irregulary_avaliable_time: 不定期可用的日期区间。可省略。
        wait_days_after_receive: 领券后等待生效的天数。可省略。
        available_second_after_receive: 从领券时起计算的可用时长，单位为秒。可省略。
    """

    available_begin_time: str
    available_end_time: str
    available_day_after_receive: Optional[int] = None
    available_week: Optional[BusiFavorInfoWeek] = None
    irregulary_avaliable_time: Optional[list[BusiFavorInfoDateRange]] = None
    wait_days_after_receive: Optional[int] = None
    available_second_after_receive: Optional[int] = None


class BusiFavorInfoFixed(Response):
    """BusiFavorInfoFixed 响应字段.

    Attributes:
        discount_amount: 该商品或券对应的优惠金额，单位为分。可省略。
        transaction_minimum: 用券所需的最低交易金额，单位为分。可省略。
    """

    discount_amount: Optional[int] = None
    transaction_minimum: Optional[int] = None


class BusiFavorInfoDiscount(Response):
    """BusiFavorInfoDiscount 响应字段.

    Attributes:
        discount_percent: 折扣百分比，88 表示 8.8 折。可省略。
        transaction_minimum: 用券所需的最低交易金额，单位为分。可省略。
    """

    discount_percent: Optional[int] = None
    transaction_minimum: Optional[int] = None


class BusiFavorInfoExchange(Response):
    """BusiFavorInfoExchange 响应字段.

    Attributes:
        exchange_price: 兑换商品需支付的金额，单位为分。可省略。
        transaction_minimum: 用券所需的最低交易金额，单位为分。可省略。
    """

    exchange_price: Optional[int] = None
    transaction_minimum: Optional[int] = None


class BusiFavorInfoUseRule(Response):
    """BusiFavorInfoUseRule 响应字段.

    Attributes:
        coupon_available_time: 优惠券有效期与可用时段。必返。
        fixed_normal_coupon: 固定面额满减券的门槛和减免金额。可省略。
        discount_coupon: 折扣券的使用条件及折扣规则。可省略。
        exchange_coupon: 兑换券的使用条件及兑换价格。可省略。
        use_method: 商家券核销方式。必返。
        mini_programs_appid: 用券时跳转的小程序 AppID。可省略。
        mini_programs_path: 用券时打开的小程序页面路径。可省略。
    """

    coupon_available_time: BusiFavorInfoAvailability
    fixed_normal_coupon: Optional[BusiFavorInfoFixed] = None
    discount_coupon: Optional[BusiFavorInfoDiscount] = None
    exchange_coupon: Optional[BusiFavorInfoExchange] = None
    use_method: Literal["OFF_LINE", "MINI_PROGRAMS", "PAYMENT_CODE", "SELF_CONSUME"]
    mini_programs_appid: Optional[str] = None
    mini_programs_path: Optional[str] = None


class BusiFavorInfoMiniProgram(Response):
    """BusiFavorInfoMiniProgram 响应字段.

    Attributes:
        mini_programs_appid: 用券时跳转的小程序 AppID。必返。
        mini_programs_path: 用券时打开的小程序页面路径。必返。
        entrance_words: 小程序入口的按钮文字。必返，最多 5 个字符。
        guiding_words: 入口旁引导用户操作的提示语。可省略，最多 6 个字符。
    """

    mini_programs_appid: str
    mini_programs_path: str
    entrance_words: str
    guiding_words: Optional[str] = None


class BusiFavorInfoEntrance(Response):
    """BusiFavorInfoEntrance 响应字段.

    Attributes:
        mini_programs_info: 自定义入口对应的小程序及展示文案。可省略。
        appid: 目标小程序的 AppID。可省略。
        hall_id: 更多优惠入口关联的营销馆标识。可省略。
        store_id: 关联的门店编号。可省略。
        code_display_mode: 券码展示方式，可隐藏或显示条形码、二维码。可省略。
    """

    mini_programs_info: Optional[BusiFavorInfoMiniProgram] = None
    appid: Optional[str] = None
    hall_id: Optional[str] = None
    store_id: Optional[str] = None
    code_display_mode: Optional[Literal["NOT_SHOW", "BARCODE", "QRCODE"]] = None


class BusiFavorInfoFinder(Response):
    """BusiFavorInfoFinder 响应字段.

    Attributes:
        finder_id: 商户视频号标识。可省略。
        finder_video_id: 用于展示的视频动态标识。可省略。
        finder_video_cover_image_url: 视频封面图片地址。可省略。
    """

    finder_id: Optional[str] = None
    finder_video_id: Optional[str] = None
    finder_video_cover_image_url: Optional[str] = None


class BusiFavorInfoDisplay(Response):
    """BusiFavorInfoDisplay 响应字段.

    Attributes:
        description: 商家券详情页展示的使用须知。可省略，最多 1000 个字符。
        merchant_logo_url: 商户标志图片地址。可省略。
        merchant_name: 商户名称。可省略，最多 16 个字符。
        background_color: 券面或活动页的背景色。可省略。
        coupon_image_url: 券面展示图片地址。可省略。
        finder_info: 券详情中展示的视频号内容。可省略。
    """

    description: Optional[str] = None
    merchant_logo_url: Optional[str] = None
    merchant_name: Optional[str] = None
    background_color: Optional[str] = None
    coupon_image_url: Optional[str] = None
    finder_info: Optional[BusiFavorInfoFinder] = None


class BusiFavorStockCreated(Response):
    """BusiFavorStockCreated 响应字段.

    Attributes:
        stock_id: 优惠券的发放批次标识。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
    """

    stock_id: str
    create_time: str


class BusiFavorCoupon(Response):
    """BusiFavorCoupon 响应字段.

    Attributes:
        belong_merchant: 商家券归属商户号。必返。
        stock_name: 优惠券批次名称。必返，最多 21 个字符。
        comment: 商户为券批次设置的备注。可省略，最多 20 个字符。
        goods_name: 商品或服务名称。必返，最多 15 个字符。
        stock_type: 优惠券批次类型。必返。
        transferable: 是否允许将券转赠给他人。可省略。
        shareable: 是否允许分享领券链接。可省略。
        coupon_state: 可用、已核销、已过期、已删除或已失效。可省略。
        display_pattern_info: 券面样式、商户标志及展示内容。可省略。
        coupon_use_rule: 券的使用门槛、优惠内容与有效期规则。必返。
        custom_entrance: 券详情页的自定义跳转入口。可省略。
        coupon_code: 优惠券券码。可省略。
        stock_id: 优惠券的发放批次标识。可省略。
        available_start_time: 商家券可用期的开始时间。可省略。
        expire_time: 商家券过期时间。可省略。
        receive_time: 用户领券时间。可省略。
        send_request_no: 商户发券请求单号。可省略。
        use_request_no: 商户核销请求单号。可省略。
        use_time: 商家券核销时间。可省略。
        associate_out_trade_no: 核销商家券所关联的商户订单号。可省略。
        return_request_no: 商户退券请求单号。可省略。
        return_time: 商家券退回时间。可省略。
        deactivate_request_no: 商户申请将券或批次设为失效的请求单号。可省略。
        deactivate_time: 券或批次的失效时间。可省略。
        deactivate_reason: 将券或批次设为失效的原因。可省略。
    """

    belong_merchant: str
    stock_name: str
    comment: Optional[str] = None
    goods_name: str
    stock_type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    transferable: Optional[bool] = None
    shareable: Optional[bool] = None
    coupon_state: Optional[
        Literal["SENDED", "USED", "EXPIRED", "DELETED", "DEACTIVATED"]
    ] = None
    display_pattern_info: Optional[BusiFavorInfoDisplay] = None
    coupon_use_rule: BusiFavorInfoUseRule
    custom_entrance: Optional[BusiFavorInfoEntrance] = None
    coupon_code: Optional[str] = None
    stock_id: Optional[str] = None
    available_start_time: Optional[str] = None
    expire_time: Optional[str] = None
    receive_time: Optional[str] = None
    send_request_no: Optional[str] = None
    use_request_no: Optional[str] = None
    use_time: Optional[str] = None
    associate_out_trade_no: Optional[str] = None
    return_request_no: Optional[str] = None
    return_time: Optional[str] = None
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None


class BusiFavorCouponPage(Response):
    """BusiFavorCouponPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 符合查询条件的记录总数。必返。
        limit: 每页最多返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
    """

    data: Optional[list[BusiFavorCoupon]] = None
    total_count: int
    limit: int
    offset: int


class DeliveryPlan(Response):
    """DeliveryPlan 响应字段.

    Attributes:
        plan_id: 投放计划标识。必返，最多 32 个字符。
        plan_state: 投放计划的当前状态。必返。
        plan_name: 商户设置的投放计划名称。必返，最多 36 个字符。
        total_count: 为投放计划分配的总库存数量。必返。
        user_limit: 同一用户在该投放计划下的领取上限。必返。
        daily_limit: 投放计划每天允许领取的数量上限。必返。
        delivery_start_time: 投放计划开始时间。必返。
        delivery_end_time: 投放计划结束时间。必返。
        recommend_word: 向用户推荐该优惠的展示文案。可省略，最多 27 个字符。
        product_coupon_id: 商品券标识，用于区分不同券产品。必返，最多 40 个字符。
        usage_mode: 优惠券的单次或多次使用方式。必返。
        stock_id: 优惠券的发放批次标识。可省略，最多 40 个字符。
        stock_bundle_id: 多次优惠商品券的批次组标识。可省略。
        brand_id: 微信支付分配的品牌标识。必返，最多 32 个字符。
        reuse_coupon_config: 是否沿用商品券和批次配置。必返。
        exclude_expired_coupon_from_limit: 计算领券限额时是否排除过期券。可省略。
    """

    plan_id: str
    plan_state: Literal["CREATED", "TERMINATED", "EXPIRED", "DELIVERING", "PAUSED"]
    plan_name: str
    total_count: int
    user_limit: int
    daily_limit: int
    delivery_start_time: str
    delivery_end_time: str
    recommend_word: Optional[str] = None
    product_coupon_id: str
    usage_mode: Literal["SINGLE", "PROGRESSIVE_BUNDLE"]
    stock_id: Optional[str] = None
    stock_bundle_id: Optional[str] = None
    brand_id: str
    reuse_coupon_config: bool
    exclude_expired_coupon_from_limit: Optional[bool] = None


class DeliveryPlanResult(Response):
    """DeliveryPlanResult 响应字段.

    Attributes:
        plan: 商品券投放计划详情。必返。
    """

    plan: DeliveryPlan


class DeliveryPlanPage(Response):
    """DeliveryPlanPage 响应字段.

    Attributes:
        total_count: 符合查询条件的记录总数。必返。
        plan_list: 商品券投放计划列表。可省略。
    """

    total_count: int
    plan_list: Optional[list[DeliveryPlan]] = None


class DeliveryPlanCallback(Response):
    """DeliveryPlanCallback 响应字段.

    Attributes:
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必返，最多 256 个字符。
    """

    notify_url: str


class ProductCouponImage(Response):
    """ProductCouponImage 响应字段.

    Attributes:
        image_url: 商品或素材图片地址。必返，最多 256 个字符。
    """

    image_url: str


class ProductCouponChoiceInfo(Response):
    """ProductCouponChoiceInfo 响应字段.

    Attributes:
        name: 套餐可选单品名称。必返，最多 25 个字符。
        price: 套餐内单品价格，单位为分。必返。
        count: 选择此项可获得的单品件数。必返。
        image_url: 商品或素材图片地址。可省略。
        mini_program_appid: 目标小程序的 AppID。可省略。
        mini_program_path: 目标小程序内的页面路径。可省略。
    """

    name: str
    price: int
    count: int
    image_url: Optional[str] = None
    mini_program_appid: Optional[str] = None
    mini_program_path: Optional[str] = None


class ProductCouponPackageInfo(Response):
    """ProductCouponPackageInfo 响应字段.

    Attributes:
        name: 商品券套餐名称。必返，最多 25 个字符。
        pick_count: 用户可从选项中挑选的单品件数。必返。
        choice_list: 套餐中可选的单品列表。必返。
    """

    name: str
    pick_count: int
    choice_list: list[ProductCouponChoiceInfo]


class ProductCouponDisplayInfo(Response):
    """ProductCouponDisplayInfo 响应字段.

    Attributes:
        name: 商品券名称。必返，最多 25 个字符。
        image_url: 商品或素材图片地址。必返。
        background_url: 商品券背景图地址。必返。
        detail_image_url_list: 商品券详情页的图片地址列表。可省略。
        original_price: 商品展示原价，单位为分。可省略。
        combo_package_list: 可供用户选择的商品套餐列表。可省略。
    """

    name: str
    image_url: str
    background_url: str
    detail_image_url_list: Optional[list[str]] = None
    original_price: Optional[int] = None
    combo_package_list: Optional[list[ProductCouponPackageInfo]] = None


class ProductStockNormalInfo(Response):
    """ProductStockNormalInfo 响应字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必返。
        discount_amount: 减免金额，单位为分。必返。
    """

    threshold: int
    discount_amount: int


class ProductStockDiscountInfo(Response):
    """ProductStockDiscountInfo 响应字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必返。
        percent_off: 减免百分比，30 表示减免 30%，即七折。必返。
    """

    threshold: int
    percent_off: int


class ProductCouponSingleInfo(Response):
    """ProductCouponSingleInfo 响应字段.

    Attributes:
        normal_coupon: 满减券的优惠规则。可省略。
        discount_coupon: 折扣券的使用条件及折扣规则。可省略。
    """

    normal_coupon: Optional[ProductStockNormalInfo] = None
    discount_coupon: Optional[ProductStockDiscountInfo] = None


class ProductCouponProgressiveInfo(Response):
    """ProductCouponProgressiveInfo 响应字段.

    Attributes:
        count: 多次优惠允许使用的总次数。必返。
        interval_days: 多次优惠相邻两次使用的间隔天数，0 表示不限。可省略。
    """

    count: int
    interval_days: Optional[int] = None


class ProductCoupon(Response):
    """ProductCoupon 响应字段.

    Attributes:
        product_coupon_id: 商品券标识，用于区分不同券产品。必返，最多 40 个字符。
        scope: 优惠适用的商品范围。必返。
        type: 商品券的优惠类型，区分满减、折扣与换购。必返。
        usage_mode: 优惠券的单次或多次使用方式。必返。
        single_usage_info: 单次使用的优惠规则。可省略。
        progressive_bundle_usage_info: 多次优惠券各次使用的安排。可省略。
        display_info: 商品券的名称、图片与价格等展示信息。必返。
        out_product_no: 品牌方自定义的商品编号。可省略。
        state: 商品券的审核、生效或失效状态。必返。
        brand_id: 微信支付分配的品牌标识。必返。
        available_product_no_list: 可使用商品券的商品编号列表。可省略。
        business_mode: 商品券业务模式。必返。
        deactivate_request_no: 商户申请将券或批次设为失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 券或批次的失效时间。可省略。
        deactivate_reason: 将券或批次设为失效的原因。可省略，最多 150 个字符。
    """

    product_coupon_id: str
    scope: Literal["ALL", "SINGLE", "CATEGORY"]
    type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    usage_mode: Literal["SINGLE", "PROGRESSIVE_BUNDLE"]
    single_usage_info: Optional[ProductCouponSingleInfo] = None
    progressive_bundle_usage_info: Optional[ProductCouponProgressiveInfo] = None
    display_info: ProductCouponDisplayInfo
    out_product_no: Optional[str] = None
    state: Literal["AUDITING", "EFFECTIVE", "DEACTIVATED"]
    brand_id: str
    available_product_no_list: Optional[list[str]] = None
    business_mode: Literal["FREE"]
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None


class ProductStockCodeCount(Response):
    """ProductStockCodeCount 响应字段.

    Attributes:
        total_count: 本批次已上传的券码总数。必返。
        available_count: 本批次已上传且仍可使用的券码数。必返。
    """

    total_count: int
    available_count: int


class ProductStockSendRuleInfo(Response):
    """ProductStockSendRuleInfo 响应字段.

    Attributes:
        max_count: 总发放次数上限，最多一亿次。必返。
        max_count_per_day: 每日发放次数上限，最多一亿次。批次组仅首轮受限。可省略。
        max_count_per_user: 每位用户可领次数，最多 100 次。必返。
    """

    max_count: int
    max_count_per_day: Optional[int] = None
    max_count_per_user: int


class ProductStockDayPeriodInfo(Response):
    """ProductStockDayPeriodInfo 响应字段.

    Attributes:
        begin_time: 当日零点起算的秒数，须早于结束时刻。必返。
        end_time: 当日零点起算的秒数，最大为 86399。必返。
    """

    begin_time: int
    end_time: int


class ProductStockWeeklyInfo(Response):
    """ProductStockWeeklyInfo 响应字段.

    Attributes:
        day_list: 可用的星期数，不可重复。必返。
        day_period_list: 最多三个当天有效时段，省略时全天有效。可省略。
    """

    day_list: list[
        Literal[
            "MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"
        ]
    ]
    day_period_list: Optional[list[ProductStockDayPeriodInfo]] = None


class ProductStockIntervalInfo(Response):
    """ProductStockIntervalInfo 响应字段.

    Attributes:
        begin_time: 有效时段的起点。必返。
        end_time: 有效时段的终点。必返。
    """

    begin_time: str
    end_time: str


class ProductStockPeriodInfo(Response):
    """ProductStockPeriodInfo 响应字段.

    Attributes:
        available_begin_time: 批次起始时间，RFC 3339。创建时最晚为当前时间后 90 天。必返。
        available_end_time: 批次截止时间，最长有效期 366 天。必返。
        available_days: 券生效后的可用天数，最多 365 天。可省略。
        wait_days_after_receive: 领券后等待天数，最多 30 天，须同时提供可用天数。可省略。
        weekly_available_period: 每周固定时段，可与按天有效期取交集。可省略。
        irregular_available_period_list: 最多两个不重叠区间，不能叠加按天、按周或按秒规则。可省略。
        available_seconds: 立即生效的秒数，整小时且最多 86400 秒，与其他细分规则互斥。可省略。
    """

    available_begin_time: str
    available_end_time: str
    available_days: Optional[int] = None
    wait_days_after_receive: Optional[int] = None
    weekly_available_period: Optional[ProductStockWeeklyInfo] = None
    irregular_available_period_list: Optional[list[ProductStockIntervalInfo]] = None
    available_seconds: Optional[int] = None


class ProductStockExchangeInfo(Response):
    """ProductStockExchangeInfo 响应字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必返。
        exchange_price: 兑换金额，单位为分，可为 0。必返。
    """

    threshold: int
    exchange_price: int


class ProductStockSingleRuleInfo(Response):
    """ProductStockSingleRuleInfo 响应字段.

    Attributes:
        coupon_available_period: 该批次商品券的可用时间范围。必返。
        normal_coupon: 满减规则，单券全场或品类优惠从商品券继承。可省略。
        discount_coupon: 折扣规则，单券全场或品类优惠从商品券继承。可省略。
        exchange_coupon: 兑换规则，仅部分商品适用。可省略。
    """

    coupon_available_period: ProductStockPeriodInfo
    normal_coupon: Optional[ProductStockNormalInfo] = None
    discount_coupon: Optional[ProductStockDiscountInfo] = None
    exchange_coupon: Optional[ProductStockExchangeInfo] = None


class ProductStockStoreDisplayInfo(Response):
    """ProductStockStoreDisplayInfo 响应字段.

    Attributes:
        description: 可核销商品券的门店范围说明。必返，最多 1000 个字符。
        mini_program_appid: 目标小程序的 AppID。可省略。
        mini_program_path: 目标小程序内的页面路径。可省略。
    """

    description: str
    mini_program_appid: Optional[str] = None
    mini_program_path: Optional[str] = None


class ProductStockUsageInfo(Response):
    """ProductStockUsageInfo 响应字段.

    Attributes:
        coupon_usage_method_list: 核销方式，投放计划暂不支持 OFFLINE。必返。
        mini_program_appid: 支持小程序核销时填写已绑定的小程序 AppID。可省略。
        mini_program_path: 须与小程序 AppID 同传。可省略。
        app_path: 打开应用后定位到的页面路径。可省略。
        usage_description: 券核销规则说明，最多 1000 字。必返，最多 1000 个字符。
        coupon_available_store_info: 向用户展示的适用门店信息。可省略。
        app_jump_type: APP 核销填写跳转方式，H5 填写 app_path，口令链接填写 passcode_link。可省略。
        passcode_link: 通过口令跳转到用券页面的链接。可省略。
    """

    coupon_usage_method_list: list[
        Literal["OFFLINE", "MINI_PROGRAM", "APP", "PAYMENT_CODE"]
    ]
    mini_program_appid: Optional[str] = None
    mini_program_path: Optional[str] = None
    app_path: Optional[str] = None
    usage_description: str
    coupon_available_store_info: Optional[ProductStockStoreDisplayInfo] = None
    app_jump_type: Optional[Literal["H5", "PASSCODE_LINK", "USAGE_GUIDE"]] = None
    passcode_link: Optional[str] = None


class ProductStockMiniProgramInfo(Response):
    """ProductStockMiniProgramInfo 响应字段.

    Attributes:
        appid: 目标小程序的 AppID。必返。
        path: 小程序内的目标页面路径。必返。
        entrance_wording: 跳转入口的显示文字。必返，最多 5 个字符。
        guidance_wording: 引导用户进入目标页面的提示语。必返，最多 6 个字符。
    """

    appid: str
    path: str
    entrance_wording: str
    guidance_wording: str


class ProductStockOfficialAccountInfo(Response):
    """ProductStockOfficialAccountInfo 响应字段.

    Attributes:
        appid: 接收用户跳转的公众号 AppID。必返。
    """

    appid: str


class ProductStockDisplayInfo(Response):
    """ProductStockDisplayInfo 响应字段.

    Attributes:
        code_display_mode: 隐藏、条形码或二维码。必返。
        background_color: 卡包背景色名称，默认 Color020。可省略。
        entrance_mini_program: 券面上跳转小程序的入口设置。可省略。
        entrance_official_account: 券面上跳转公众号的入口设置。可省略。
    """

    code_display_mode: Literal["INVISIBLE", "BARCODE", "QRCODE"]
    background_color: Optional[str] = None
    entrance_mini_program: Optional[ProductStockMiniProgramInfo] = None
    entrance_official_account: Optional[ProductStockOfficialAccountInfo] = None


class ProductStockNotifyInfo(Response):
    """ProductStockNotifyInfo 响应字段.

    Attributes:
        notify_appid: 品牌或服务商绑定的应用，用于计算事件通知中的用户 OpenID。必返。
    """

    notify_appid: str


class ProductStockSent(Response):
    """ProductStockSent 响应字段.

    Attributes:
        total_count: 本批次累计发券次数。必返。
        today_count: 本批次当天已发券次数。必返。
    """

    total_count: int
    today_count: int


class ProductStock(Response):
    """ProductStock 响应字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必返，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必返，最多 40 个字符。
        remark: 商户为商品券批次设置的备注。可省略，最多 20 个字符。
        coupon_code_mode: 商品券券码生成或提供方式。必返。
        coupon_code_count_info: 仅预上传模式提供。可省略。
        stock_send_rule: 批次的发放总量及限领规则。必返。
        single_usage_rule: 单次用券的条件和优惠规则。必返。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。必返。
        coupon_display_info: 券面内容和入口的展示设置。必返。
        notify_config: 优惠券相关通知设置。必返。
        store_scope: 可核销商品券的门店范围。必返。
        sent_count_info: 累计及当日已发放数量。必返。
        state: 商品券批次的审核或发放状态。必返。
        deactivate_request_no: 商户申请将券或批次设为失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 券或批次的失效时间。可省略。
        deactivate_reason: 将券或批次设为失效的原因。可省略，最多 150 个字符。
        brand_id: 已授权品牌 ID。必返。
    """

    product_coupon_id: str
    stock_id: str
    remark: Optional[str] = None
    coupon_code_mode: Literal["WECHATPAY", "UPLOAD", "API_ASSIGN"]
    coupon_code_count_info: Optional[ProductStockCodeCount] = None
    stock_send_rule: ProductStockSendRuleInfo
    single_usage_rule: ProductStockSingleRuleInfo
    usage_rule_display_info: ProductStockUsageInfo
    coupon_display_info: ProductStockDisplayInfo
    notify_config: ProductStockNotifyInfo
    store_scope: Literal["NONE", "ALL", "SPECIFIC"]
    sent_count_info: ProductStockSent
    state: Literal["AUDITING", "SENDING", "PAUSED", "STOPPED", "DEACTIVATED"]
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    brand_id: str


class ProductStockBundleInfo(Response):
    """ProductStockBundleInfo 响应字段.

    Attributes:
        stock_bundle_id: 多次优惠的批次组 ID。必返，最多 40 个字符。
        stock_bundle_index: 批次组内的轮次，从 0 开始。必返。
    """

    stock_bundle_id: str
    stock_bundle_index: int


class ProductStockBundleItem(Response):
    """ProductStockBundleItem 响应字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必返，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必返，最多 40 个字符。
        remark: 商户为商品券批次设置的备注。可省略，最多 20 个字符。
        coupon_code_mode: 商品券券码生成或提供方式。必返。
        coupon_code_count_info: 仅预上传模式提供。可省略。
        stock_send_rule: 批次的发放总量及限领规则。必返。
        progressive_bundle_usage_rule: 多次优惠券各次使用的条件和优惠规则。必返。
        stock_bundle_info: 所属批次组及从 0 开始的轮次。必返。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。必返。
        coupon_display_info: 券面内容和入口的展示设置。必返。
        notify_config: 优惠券相关通知设置。必返。
        store_scope: 可核销商品券的门店范围。必返。
        sent_count_info: 累计及当日已发放数量。必返。
        state: 商品券批次的审核或发放状态。必返。
        deactivate_request_no: 商户申请将券或批次设为失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 券或批次的失效时间。可省略。
        deactivate_reason: 将券或批次设为失效的原因。可省略，最多 150 个字符。
        brand_id: 已授权品牌 ID。必返。
    """

    product_coupon_id: str
    stock_id: str
    remark: Optional[str] = None
    coupon_code_mode: Literal["WECHATPAY", "UPLOAD"]
    coupon_code_count_info: Optional[ProductStockCodeCount] = None
    stock_send_rule: ProductStockSendRuleInfo
    progressive_bundle_usage_rule: ProductStockSingleRuleInfo
    stock_bundle_info: ProductStockBundleInfo
    usage_rule_display_info: ProductStockUsageInfo
    coupon_display_info: ProductStockDisplayInfo
    notify_config: ProductStockNotifyInfo
    store_scope: Literal["NONE", "ALL", "SPECIFIC"]
    sent_count_info: ProductStockSent
    state: Literal["AUDITING", "SENDING", "PAUSED", "STOPPED", "DEACTIVATED"]
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    brand_id: str


class ProductStockBundle(Response):
    """ProductStockBundle 响应字段.

    Attributes:
        stock_bundle_id: 多次优惠的批次组 ID。必返，最多 40 个字符。
        stock_list: 组合包包含的商品券批次列表。必返。
    """

    stock_bundle_id: str
    stock_list: list[ProductStockBundleItem]


class ProductCouponCreated(Response):
    """ProductCouponCreated 响应字段.

    Attributes:
        product_coupon_id: 商品券标识，用于区分不同券产品。必返，最多 40 个字符。
        scope: 优惠适用的商品范围。必返。
        type: 商品券的优惠类型，区分满减、折扣与换购。必返。
        usage_mode: 优惠券的单次或多次使用方式。必返。
        single_usage_info: 单次使用的优惠规则。可省略。
        progressive_bundle_usage_info: 多次优惠券各次使用的安排。可省略。
        display_info: 商品券的名称、图片与价格等展示信息。必返。
        out_product_no: 品牌方自定义的商品编号。可省略。
        state: 商品券的审核、生效或失效状态。必返。
        brand_id: 微信支付分配的品牌标识。必返。
        available_product_no_list: 可使用商品券的商品编号列表。可省略。
        business_mode: 商品券业务模式。必返。
        stock: 单券批次及发放设置。可省略。
        stock_bundle: 多次优惠券的批次组及发放设置。可省略。
    """

    product_coupon_id: str
    scope: Literal["ALL", "SINGLE", "CATEGORY"]
    type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    usage_mode: Literal["SINGLE", "PROGRESSIVE_BUNDLE"]
    single_usage_info: Optional[ProductCouponSingleInfo] = None
    progressive_bundle_usage_info: Optional[ProductCouponProgressiveInfo] = None
    display_info: ProductCouponDisplayInfo
    out_product_no: Optional[str] = None
    state: Literal["AUDITING", "EFFECTIVE", "DEACTIVATED"]
    brand_id: str
    available_product_no_list: Optional[list[str]] = None
    business_mode: Literal["FREE"]
    stock: Optional[ProductStock] = None
    stock_bundle: Optional[ProductStockBundle] = None


class ProductCouponCallback(Response):
    """ProductCouponCallback 响应字段.

    Attributes:
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必返，最多 256 个字符。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    notify_url: str
    update_time: str


class ProductCouponImageReceipt(Response):
    """ProductCouponImageReceipt 响应字段.

    Attributes:
        task_id: 图片生成任务标识。必返，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必返。
    """

    task_id: str
    brand_id: str


class ProductCouponImageResult(Response):
    """ProductCouponImageResult 响应字段.

    Attributes:
        image_url: 商品或素材图片地址。必返。
    """

    image_url: str


class ProductCouponImageTask(Response):
    """ProductCouponImageTask 响应字段.

    Attributes:
        task_id: 图片生成任务标识。必返，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必返。
        image_generation_type: 头图生成方式，支持图片合成或抠图。必返。
        task_state: 商品券图片处理任务状态。必返。
        combine_image_result: 商品券图片合成结果。可省略。
        cut_out_result: 商品图片抠图结果。可省略。
    """

    task_id: str
    brand_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]
    task_state: Literal["PROCESSING", "FAIL", "SUCCESS"]
    combine_image_result: Optional[ProductCouponImageResult] = None
    cut_out_result: Optional[ProductCouponImageResult] = None


class ProductStockStoreInfo(Response):
    """ProductStockStoreInfo 响应字段.

    Attributes:
        store_id: 品牌门店 ID。必返。
    """

    store_id: str


class ProductStockDetail(Response):
    """ProductStockDetail 响应字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必返，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必返，最多 40 个字符。
        remark: 商户为商品券批次设置的备注。可省略，最多 20 个字符。
        coupon_code_mode: 商品券券码生成或提供方式。必返。
        coupon_code_count_info: 仅预上传模式提供。可省略。
        stock_send_rule: 批次的发放总量及限领规则。必返。
        single_usage_rule: 单次用券的条件和优惠规则。可省略。
        progressive_bundle_usage_rule: 多次优惠券各次使用的条件和优惠规则。可省略。
        stock_bundle_info: 所属批次组及从 0 开始的轮次。可省略。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。必返。
        coupon_display_info: 券面内容和入口的展示设置。必返。
        notify_config: 优惠券相关通知设置。必返。
        store_scope: 可核销商品券的门店范围。必返。
        sent_count_info: 累计及当日已发放数量。必返。
        state: 商品券批次的审核或发放状态。必返。
        deactivate_request_no: 商户申请将券或批次设为失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 券或批次的失效时间。可省略。
        deactivate_reason: 将券或批次设为失效的原因。可省略，最多 150 个字符。
        brand_id: 已授权品牌 ID。必返。
    """

    product_coupon_id: str
    stock_id: str
    remark: Optional[str] = None
    coupon_code_mode: Literal["WECHATPAY", "UPLOAD", "API_ASSIGN"]
    coupon_code_count_info: Optional[ProductStockCodeCount] = None
    stock_send_rule: ProductStockSendRuleInfo
    single_usage_rule: Optional[ProductStockSingleRuleInfo] = None
    progressive_bundle_usage_rule: Optional[ProductStockSingleRuleInfo] = None
    stock_bundle_info: Optional[ProductStockBundleInfo] = None
    usage_rule_display_info: ProductStockUsageInfo
    coupon_display_info: ProductStockDisplayInfo
    notify_config: ProductStockNotifyInfo
    store_scope: Literal["NONE", "ALL", "SPECIFIC"]
    sent_count_info: ProductStockSent
    state: Literal["AUDITING", "SENDING", "PAUSED", "STOPPED", "DEACTIVATED"]
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    brand_id: str


class ProductStockPage(Response):
    """ProductStockPage 响应字段.

    Attributes:
        total_count: 首批返回总数，续页时可省略。
        stock_list: 组合包包含的商品券批次列表。可省略。
        next_page_token: 有更多记录时返回，下一次查询须保持相同筛选条件。可省略，最多 100 个字符。
    """

    total_count: Optional[int] = None
    stock_list: Optional[list[ProductStockDetail]] = None
    next_page_token: Optional[str] = None


class ProductStockStoreFailure(Response):
    """ProductStockStoreFailure 响应字段.

    Attributes:
        store_id: 品牌门店 ID。必返。
        code: 处理结果代码。必返，最多 40 个字符。
        message: 处理结果说明。必返，最多 200 个字符。
    """

    store_id: str
    code: str
    message: str


class ProductStockStoreResult(Response):
    """ProductStockStoreResult 响应字段.

    Attributes:
        total_count: 请求门店去重后的总数。必返。
        success_store_list: 处理成功的门店列表。可省略。
        failed_store_list: 逐项处理失败的门店，不能仅按 HTTP 状态判定。可省略。
    """

    total_count: int
    success_store_list: Optional[list[ProductStockStoreInfo]] = None
    failed_store_list: Optional[list[ProductStockStoreFailure]] = None


class ProductStockStorePage(Response):
    """ProductStockStorePage 响应字段.

    Attributes:
        total_count: 首批返回总数，续页时可省略。
        store_list: 关联的门店列表。可省略。
        next_page_token: 有更多记录时返回，下一次查询须保持相同筛选条件。可省略，最多 100 个字符。
    """

    total_count: Optional[int] = None
    store_list: Optional[list[ProductStockStoreInfo]] = None
    next_page_token: Optional[str] = None


class ProductStockCodeFailure(Response):
    """ProductStockCodeFailure 响应字段.

    Attributes:
        coupon_code: 优惠券券码。必返，最多 40 个字符。
        code: 处理结果代码。必返。
        message: 处理结果说明。必返。
    """

    coupon_code: str
    code: str
    message: str


class ProductStockCodeResult(Response):
    """ProductStockCodeResult 响应字段.

    Attributes:
        total_count: 请求券码去重后的总数。必返。
        success_code_list: 上传成功的券码列表。可省略，每项最多 40 个字符。
        failed_code_list: 上传失败的券码及失败原因。可省略。
        already_exist_code_list: 系统中已经存在的券码。可省略，每项最多 40 个字符。
        duplicate_code_list: 同一请求内重复的券码，也可能出现在成功列表。可省略，每项最多 40 个字符。
    """

    total_count: int
    success_code_list: Optional[list[str]] = None
    failed_code_list: Optional[list[ProductStockCodeFailure]] = None
    already_exist_code_list: Optional[list[str]] = None
    duplicate_code_list: Optional[list[str]] = None


class ProductUserTagInfo(Response):
    """ProductUserTagInfo 响应字段.

    Attributes:
        coupon_tag_list: 会员活动券可标记 MEMBER_ACTIVITY。可省略。
    """

    coupon_tag_list: Optional[list[Literal["MEMBER_ACTIVITY"]]] = None


class ProductUserPaymentInfo(Response):
    """ProductUserPaymentInfo 响应字段.

    Attributes:
        transaction_id: 微信支付单号，与商户订单号至少填一项，同时填写时指向同一支付单。可省略。
        out_trade_no: 核销对应的商户订单号。可省略。
        mchid: 关联订单的下单商户号，传商户侧订单号时必填。可省略。
        sub_mchid: 关联订单的子商户号，服务商模式传商户侧订单号时必填。可省略。
    """

    transaction_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    mchid: Optional[str] = None
    sub_mchid: Optional[str] = None


class ProductUserScorePaymentInfo(Response):
    """ProductUserScorePaymentInfo 响应字段.

    Attributes:
        order_id: 微信支付分服务单号，与商户服务订单号至少填一项。可省略。
        out_order_no: 商户服务订单号，仅允许数字、大小写字母、下划线、短横线和竖线。可省略，最多 32 个字符。
        mchid: 关联订单的下单商户号，传商户侧订单号时必填。可省略。
        sub_mchid: 关联订单的子商户号，服务商模式传商户侧订单号时必填。可省略。
    """

    order_id: Optional[str] = None
    out_order_no: Optional[str] = None
    mchid: Optional[str] = None
    sub_mchid: Optional[str] = None


class ProductUserUsage(Response):
    """ProductUserUsage 响应字段.

    Attributes:
        use_request_no: 品牌方核销时的原始请求单号。可省略，最多 40 个字符。
        use_time: 核销时间，带时区的 RFC 3339 日期时间。可省略。
        return_request_no: 品牌方退券时的原始请求单号。可省略，最多 40 个字符。
        return_time: 退券时间。可省略。
        associated_order_info: 核销关联的微信支付单。可省略。
        associated_pay_score_order_info: 核销关联的微信支付分服务单。可省略。
        saved_amount: 券实际抵扣金额，单位为分，可为零。可省略。
        use_product_no_list: 本次核销的商品编码，须在该券的可用范围内。可省略，每项最多 20 个字符。
    """

    use_request_no: Optional[str] = None
    use_time: Optional[str] = None
    return_request_no: Optional[str] = None
    return_time: Optional[str] = None
    associated_order_info: Optional[ProductUserPaymentInfo] = None
    associated_pay_score_order_info: Optional[ProductUserScorePaymentInfo] = None
    saved_amount: Optional[int] = None
    use_product_no_list: Optional[list[str]] = None


class ProductUserBundleInfo(Response):
    """ProductUserBundleInfo 响应字段.

    Attributes:
        user_coupon_bundle_id: 用户领券产生的券组 ID。必返，最多 40 个字符。
        user_coupon_bundle_index: 从零开始的组内序号。必返。
        total_count: 用户券组的总使用次数。必返。
        used_count: 用户券组已使用次数。必返。
    """

    user_coupon_bundle_id: str
    user_coupon_bundle_index: int
    total_count: int
    used_count: int


class ProductUserCoupon(Response):
    """ProductUserCoupon 响应字段.

    Attributes:
        coupon_code: 用户商品券的唯一券码。必返，最多 40 个字符。
        coupon_state: 券状态，CONFIRMING 表示待品牌方确认发放。必返。
        valid_begin_time: 本张券开始可用时间。必返。
        valid_end_time: 本张券有效期结束时间。必返。
        receive_time: 用户领券时间。必返。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必返，最多 128 个字符。
        send_channel: 发券渠道，不同渠道均需确认发放。必返。
        confirm_request_no: 品牌确认发放的请求单号。可省略，最多 40 个字符。
        confirm_time: 品牌确认发放的时间。可省略。
        deactivate_request_no: 使券失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 使券失效的时间。可省略。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。可省略。
        single_usage_detail: 单券核销和退券流水，仅单券模式返回。可省略。
        progressive_bundle_usage_detail: 多次优惠当前轮次的核销和退券流水。可省略。
        user_product_coupon_bundle_info: 多次优惠下所持用户券组及进度。可省略。
        product_coupon: 本张券所属的商品券。必返。
        stock: 本张券的实际发券批次。必返。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。可省略。
        channel_custom_info: 营销渠道附加信息，按发券渠道解析。可省略，最多 1000 个字符。
        coupon_tag_info: 用户商品券标签。可省略。
        brand_id: 已授权的品牌 ID。必返。
    """

    coupon_code: str
    coupon_state: Literal[
        "CONFIRMING",
        "PENDING",
        "EFFECTIVE",
        "USED",
        "EXPIRED",
        "DELETED",
        "DEACTIVATED",
    ]
    valid_begin_time: str
    valid_end_time: str
    receive_time: str
    send_request_no: str
    send_channel: Literal[
        "BRAND_MANAGE", "API", "RECEIVE_COMPONENT", "MEMBER", "STICKER_GIFT"
    ]
    confirm_request_no: Optional[str] = None
    confirm_time: Optional[str] = None
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    single_usage_detail: Optional[ProductUserUsage] = None
    progressive_bundle_usage_detail: Optional[ProductUserUsage] = None
    user_product_coupon_bundle_info: Optional[ProductUserBundleInfo] = None
    product_coupon: ProductCoupon
    stock: ProductStockDetail
    attach: Optional[str] = None
    channel_custom_info: Optional[str] = None
    coupon_tag_info: Optional[ProductUserTagInfo] = None
    brand_id: str


class ProductUserConfirmed(Response):
    """ProductUserConfirmed 响应字段.

    Attributes:
        coupon_code: 用户商品券的唯一券码。必返，最多 40 个字符。
        coupon_state: 券状态，CONFIRMING 表示待品牌方确认发放。必返。
        valid_begin_time: 本张券开始可用时间。必返。
        valid_end_time: 本张券有效期结束时间。必返。
        receive_time: 用户领券时间。必返。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必返，最多 128 个字符。
        send_channel: 发券渠道，不同渠道均需确认发放。必返。
        deactivate_request_no: 使券失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 使券失效的时间。可省略。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。可省略。
        single_usage_detail: 单券核销和退券流水，仅单券模式返回。可省略。
        progressive_bundle_usage_detail: 多次优惠当前轮次的核销和退券流水。可省略。
        user_product_coupon_bundle_info: 多次优惠下所持用户券组及进度。可省略。
        product_coupon: 本张券所属的商品券。必返。
        stock: 本张券的实际发券批次。必返。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。可省略。
        channel_custom_info: 营销渠道附加信息，按发券渠道解析。可省略，最多 1000 个字符。
        coupon_tag_info: 用户商品券标签。可省略。
        brand_id: 已授权的品牌 ID。必返。
        confirm_request_no: 品牌确认发放的请求单号。必返，最多 40 个字符。
        confirm_time: 品牌确认发放的时间。必返。
    """

    coupon_code: str
    coupon_state: Literal[
        "CONFIRMING",
        "PENDING",
        "EFFECTIVE",
        "USED",
        "EXPIRED",
        "DELETED",
        "DEACTIVATED",
    ]
    valid_begin_time: str
    valid_end_time: str
    receive_time: str
    send_request_no: str
    send_channel: Literal[
        "BRAND_MANAGE", "API", "RECEIVE_COMPONENT", "MEMBER", "STICKER_GIFT"
    ]
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    single_usage_detail: Optional[ProductUserUsage] = None
    progressive_bundle_usage_detail: Optional[ProductUserUsage] = None
    user_product_coupon_bundle_info: Optional[ProductUserBundleInfo] = None
    product_coupon: ProductCoupon
    stock: ProductStockDetail
    attach: Optional[str] = None
    channel_custom_info: Optional[str] = None
    coupon_tag_info: Optional[ProductUserTagInfo] = None
    brand_id: str
    confirm_request_no: str
    confirm_time: str


class ProductUserReturned(Response):
    """ProductUserReturned 响应字段.

    Attributes:
        coupon_code: 用户商品券的唯一券码。必返，最多 40 个字符。
        coupon_state: 券状态，CONFIRMING 表示待品牌方确认发放。必返。
        valid_begin_time: 本张券开始可用时间。必返。
        valid_end_time: 本张券有效期结束时间。必返。
        receive_time: 用户领券时间。必返。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必返，最多 128 个字符。
        send_channel: 发券渠道，不同渠道均需确认发放。必返。
        confirm_request_no: 品牌确认发放的请求单号。可省略，最多 40 个字符。
        confirm_time: 品牌确认发放的时间。可省略。
        deactivate_request_no: 使券失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 使券失效的时间。可省略。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。可省略。
        single_usage_detail: 单券核销和退券流水，仅单券模式返回。可省略。
        progressive_bundle_usage_detail: 多次优惠当前轮次的核销和退券流水。可省略。
        user_product_coupon_bundle_info: 多次优惠下所持用户券组及进度。可省略。
        product_coupon: 本张券所属的商品券。必返。
        stock: 本张券的实际发券批次。必返。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。可省略。
        channel_custom_info: 营销渠道附加信息，按发券渠道解析。可省略，最多 1000 个字符。
        coupon_tag_info: 用户商品券标签。可省略。
        brand_id: 已授权的品牌 ID。必返。
    """

    coupon_code: str
    coupon_state: Literal[
        "CONFIRMING",
        "PENDING",
        "EFFECTIVE",
        "USED",
        "EXPIRED",
        "DELETED",
        "DEACTIVATED",
    ]
    valid_begin_time: str
    valid_end_time: str
    receive_time: str
    send_request_no: str
    send_channel: Literal[
        "BRAND_MANAGE", "API", "RECEIVE_COMPONENT", "MEMBER", "STICKER_GIFT"
    ]
    confirm_request_no: Optional[str] = None
    confirm_time: Optional[str] = None
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    single_usage_detail: Optional[ProductUserUsage] = None
    progressive_bundle_usage_detail: Optional[ProductUserUsage] = None
    user_product_coupon_bundle_info: Optional[ProductUserBundleInfo] = None
    product_coupon: ProductCoupon
    stock: ProductStockDetail
    attach: Optional[str] = None
    channel_custom_info: Optional[str] = None
    coupon_tag_info: Optional[ProductUserTagInfo] = None
    brand_id: str


class ProductUserBundleItem(Response):
    """ProductUserBundleItem 响应字段.

    Attributes:
        coupon_code: 用户商品券的唯一券码。必返，最多 40 个字符。
        coupon_state: 券状态，CONFIRMING 表示待品牌方确认发放。必返。
        valid_begin_time: 本张券开始可用时间。必返。
        valid_end_time: 本张券有效期结束时间。必返。
        receive_time: 用户领券时间。必返。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必返，最多 128 个字符。
        send_channel: 发券渠道，不同渠道均需确认发放。必返。
        confirm_request_no: 品牌确认发放的请求单号。可省略，最多 40 个字符。
        confirm_time: 品牌确认发放的时间。可省略。
        deactivate_request_no: 使券失效的请求单号。可省略，最多 128 个字符。
        deactivate_time: 使券失效的时间。可省略。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。可省略。
        single_usage_detail: 单券核销和退券流水，仅单券模式返回。可省略。
        product_coupon: 本张券所属的商品券。必返。
        stock: 本张券的实际发券批次。必返。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。可省略。
        channel_custom_info: 营销渠道附加信息，按发券渠道解析。可省略，最多 1000 个字符。
        coupon_tag_info: 用户商品券标签。可省略。
        brand_id: 已授权的品牌 ID。必返。
        user_product_coupon_bundle_info: 多次优惠下所持用户券组及进度。必返。
        progressive_bundle_usage_detail: 多次优惠当前轮次的核销和退券流水。必返。
    """

    coupon_code: str
    coupon_state: Literal[
        "CONFIRMING",
        "PENDING",
        "EFFECTIVE",
        "USED",
        "EXPIRED",
        "DELETED",
        "DEACTIVATED",
    ]
    valid_begin_time: str
    valid_end_time: str
    receive_time: str
    send_request_no: str
    send_channel: Literal[
        "BRAND_MANAGE", "API", "RECEIVE_COMPONENT", "MEMBER", "STICKER_GIFT"
    ]
    confirm_request_no: Optional[str] = None
    confirm_time: Optional[str] = None
    deactivate_request_no: Optional[str] = None
    deactivate_time: Optional[str] = None
    deactivate_reason: Optional[str] = None
    single_usage_detail: Optional[ProductUserUsage] = None
    product_coupon: ProductCoupon
    stock: ProductStockDetail
    attach: Optional[str] = None
    channel_custom_info: Optional[str] = None
    coupon_tag_info: Optional[ProductUserTagInfo] = None
    brand_id: str
    user_product_coupon_bundle_info: ProductUserBundleInfo
    progressive_bundle_usage_detail: ProductUserUsage


class ProductUserBundle(Response):
    """ProductUserBundle 响应字段.

    Attributes:
        user_coupon_bundle_id: 用户领券产生的券组 ID。必返，最多 40 个字符。
        user_product_coupon_list: 本次返回的组内用户券，首次发放只返回第一张。必返。
    """

    user_coupon_bundle_id: str
    user_product_coupon_list: list[ProductUserBundleItem]


class ProductUserPreSendToken(Response):
    """ProductUserPreSendToken 响应字段.

    Attributes:
        token: 预发券凭据，有效期 5 分钟，勿记录或共享。必返，最多 1024 个字符。
    """

    token: str


class ProductUserPage(Response):
    """ProductUserPage 响应字段.

    Attributes:
        total_count: 满足条件的总数，仅第一页保证提供。可省略。
        user_coupon_list: 当前页匹配的商品券。可省略。
        next_page_token: 还有下一页时返回，作为不透明字符串使用。可省略，最多 100 个字符。
    """

    total_count: Optional[int] = None
    user_coupon_list: Optional[list[ProductUserCoupon]] = None
    next_page_token: Optional[str] = None


class PayGiftTimeInfo(Response):
    """PayGiftTimeInfo 响应字段.

    Attributes:
        begin_time: 有效时段的起点。必返。
        end_time: 有效时段的终点。必返。
    """

    begin_time: str
    end_time: str


class PayGiftDayTimeInfo(Response):
    """PayGiftDayTimeInfo 响应字段.

    Attributes:
        begin_day_time: 每日活动开始时间，格式为 HHMMSS。必返，最多 6 个字符。
        end_day_time: 活动每天可参与的结束时刻，格式为 HHMMSS。必返，最多 6 个字符。
    """

    begin_day_time: str
    end_day_time: str


class PayGiftPeriodsInfo(Response):
    """PayGiftPeriodsInfo 响应字段.

    Attributes:
        available_time: 活动有效期内允许参与的时间段列表。可省略。
        available_day_time: 指定日期内每天可用的时段列表。可省略。
    """

    available_time: Optional[list[PayGiftTimeInfo]] = None
    available_day_time: Optional[list[PayGiftDayTimeInfo]] = None


class PayGiftBaseInfo(Response):
    """PayGiftBaseInfo 响应字段.

    Attributes:
        activity_name: 支付有礼活动名称。必返，最多 10 个字符。
        activity_second_title: 活动展示副标题。必返，最多 9 个字符。
        merchant_logo_url: 商户标志图片地址。必返，最多 128 个字符。
        background_color: 券面或活动页的背景色。可省略。
        begin_time: 有效时段的起点。必返。
        end_time: 有效时段的终点。必返。
        available_periods: 活动允许参与的日期及每日时段。可省略。
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必返，最多 128 个字符。
        delivery_purpose: 支付有礼活动引导用户消费的方式。必返。
        mini_programs_appid: 用券时跳转的小程序 AppID。可省略。
        mini_programs_path: 用券时打开的小程序页面路径。可省略，最多 128 个字符。
    """

    activity_name: str
    activity_second_title: str
    merchant_logo_url: str
    background_color: Optional[str] = None
    begin_time: str
    end_time: str
    available_periods: Optional[PayGiftPeriodsInfo] = None
    out_request_no: str
    delivery_purpose: Literal["OFF_LINE_PAY", "JUMP_MINI_APP"]
    mini_programs_appid: Optional[str] = None
    mini_programs_path: Optional[str] = None


class PayGiftAwardInfo(Response):
    """PayGiftAwardInfo 响应字段.

    Attributes:
        stock_id: 优惠券的发放批次标识。必返，最多 20 个字符。
        original_image_url: 奖品展示原图地址。必返，最多 128 个字符。
        thumbnail_url: 奖品展示缩略图地址。可省略，最多 128 个字符。
    """

    stock_id: str
    original_image_url: str
    thumbnail_url: Optional[str] = None


class PayGiftRuleInfo(Response):
    """PayGiftRuleInfo 响应字段.

    Attributes:
        transaction_amount_minimum: 触发赠礼的最低交易金额，单位为分。必返。
        send_content: 赠送单张优惠券或礼包。必返。
        award_type: 活动发放的奖励类型。必返。
        award_list: 活动关联的奖品列表。必返。
        merchant_option: 确定参与商户名单的方式。必返。
        merchant_id_list: 参与活动的商户号列表。可省略。
    """

    transaction_amount_minimum: int
    send_content: Literal["SINGLE_COUPON", "GIFT_PACKAGE"]
    award_type: Literal["BUSIFAVOR"]
    award_list: list[PayGiftAwardInfo]
    merchant_option: Literal["MANUAL_INPUT_MERCHANT", "IN_SEVICE_COUPON_MERCHANT"]
    merchant_id_list: Optional[list[str]] = None


class PayGiftPaymentMode(Response):
    """PayGiftPaymentMode 响应字段.

    Attributes:
        payment_scene_list: 可参与活动的支付场景列表。可省略。
    """

    payment_scene_list: Optional[
        list[
            Literal[
                "APP_SCENE",
                "SWING_CARD_SCENE",
                "NO_SECRET_SCENE",
                "MINIAPP_SCENE",
                "FACE_PAY_SCENE",
                "OTHER_SCENE",
            ]
        ]
    ] = None


class PayGiftPaymentMethod(Response):
    """PayGiftPaymentMethod 响应字段.

    Attributes:
        payment_method: 可参与活动的支付方式。必返。
        bank_abbreviation: 活动指定银行卡的银行简称。可省略。
    """

    payment_method: Literal["CFT", "SPECIFIC_BANK_CARD"]
    bank_abbreviation: Optional[str] = None


class PayGiftAdvancedInfo(Response):
    """PayGiftAdvancedInfo 响应字段.

    Attributes:
        delivery_user_category: 支付有礼活动覆盖的用户群体。可省略。
        merchant_member_appid: 识别商户会员身份所用的 AppID。可省略。
        goods_tags: 可触发活动的订单优惠标记列表。可省略，每项最多 15 个字符。
        payment_mode: 支付有礼活动的支付场景限制。可省略。
        payment_method_information: 支付有礼活动的支付方式限制。可省略。
    """

    delivery_user_category: Optional[
        Literal["DELIVERY_ALL_PERSON", "DELIVERY_MEMBER_PERSON"]
    ] = None
    merchant_member_appid: Optional[str] = None
    goods_tags: Optional[list[str]] = None
    payment_mode: Optional[PayGiftPaymentMode] = None
    payment_method_information: Optional[PayGiftPaymentMethod] = None


class PayGiftAwardInfoSet(Response):
    """PayGiftAwardInfoSet 响应字段.

    Attributes:
        full_send_rule: 支付满额赠礼规则。可省略。
    """

    full_send_rule: Optional[PayGiftRuleInfo] = None


class PayGiftCreated(Response):
    """PayGiftCreated 响应字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
        create_time: 业务记录创建时间，不代表处理成功。必返。
    """

    activity_id: str
    create_time: str


class PayGiftActivity(Response):
    """PayGiftActivity 响应字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
        activity_type: 支付有礼活动类型。可省略。
        activity_base_info: 活动名称、有效期等基本信息。必返。
        award_send_rule: 奖品及其发放条件。必返。
        advanced_setting: 活动的参与人群、商品等附加设置。可省略。
        activity_status: 活动当前的生命周期状态。必返。
        creator_merchant_id: 创建活动的商户号。必返。
        belong_merchant_id: 活动归属商户号。必返。
        pause_time: 活动暂停时间。可省略。
        recovery_time: 活动恢复时间。可省略。
        create_time: 业务记录创建时间，不代表处理成功。可省略。
        update_time: 平台最近一次更新该记录的时间。可省略。
    """

    activity_id: str
    activity_type: Optional[
        Literal["FULL_SEND_ACT_TYPE", "STEP_SEND_ACT_TYPE", "SPECIFIC_SEND_ACT_TYPE"]
    ] = None
    activity_base_info: PayGiftBaseInfo
    award_send_rule: PayGiftAwardInfoSet
    advanced_setting: Optional[PayGiftAdvancedInfo] = None
    activity_status: Literal[
        "ACT_STATUS_UNKNOWN",
        "CREATE_ACT_STATUS",
        "ONGOING_ACT_STATUS",
        "TERMINATE_ACT_STATUS",
        "STOP_ACT_STATUS",
        "OVER_TIME_ACT_STATUS",
        "CREATE_ACT_FAILED",
    ]
    creator_merchant_id: str
    belong_merchant_id: str
    pause_time: Optional[str] = None
    recovery_time: Optional[str] = None
    create_time: Optional[str] = None
    update_time: Optional[str] = None


class PayGiftSummary(Response):
    """PayGiftSummary 响应字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。可省略，最多 20 个字符。
        activity_type: 支付有礼活动类型。可省略。
        activity_base_info: 活动名称、有效期等基本信息。可省略。
        award_send_rule: 奖品及其发放条件。可省略。
        advanced_setting: 活动的参与人群、商品等附加设置。可省略。
        activity_status: 活动当前的生命周期状态。可省略。
        creator_merchant_id: 创建活动的商户号。可省略。
        belong_merchant_id: 活动归属商户号。可省略。
        create_time: 业务记录创建时间，不代表处理成功。可省略。
        update_time: 平台最近一次更新该记录的时间。可省略。
    """

    activity_id: Optional[str] = None
    activity_type: Optional[
        Literal["FULL_SEND_ACT_TYPE", "STEP_SEND_ACT_TYPE", "SPECIFIC_SEND_ACT_TYPE"]
    ] = None
    activity_base_info: Optional[PayGiftBaseInfo] = None
    award_send_rule: Optional[PayGiftAwardInfoSet] = None
    advanced_setting: Optional[PayGiftAdvancedInfo] = None
    activity_status: Optional[
        Literal[
            "ACT_STATUS_UNKNOWN",
            "CREATE_ACT_STATUS",
            "ONGOING_ACT_STATUS",
            "TERMINATE_ACT_STATUS",
            "STOP_ACT_STATUS",
            "OVER_TIME_ACT_STATUS",
            "CREATE_ACT_FAILED",
        ]
    ] = None
    creator_merchant_id: Optional[str] = None
    belong_merchant_id: Optional[str] = None
    create_time: Optional[str] = None
    update_time: Optional[str] = None


class PayGiftPage(Response):
    """PayGiftPage 响应字段.

    Attributes:
        data: 存量活动列表，记录可能仅返回部分字段。发券商户以独立商户列表为准。可省略。
        total_count: 符合查询条件的记录总数。可省略。
        offset: 分页起始偏移量，从 0 开始。可省略。
        limit: 每页最多返回的记录数。可省略。
    """

    data: Optional[list[PayGiftSummary]] = None
    total_count: Optional[int] = None
    offset: Optional[int] = None
    limit: Optional[int] = None


class PayGiftTerminated(Response):
    """PayGiftTerminated 响应字段.

    Attributes:
        terminate_time: 活动终止时间。必返。
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
    """

    terminate_time: str
    activity_id: str


class PayGiftMerchant(Response):
    """PayGiftMerchant 响应字段.

    Attributes:
        mchid: 参与支付有礼活动的商户号。必返。
        merchant_name: 商户名称。可省略。
        create_time: 业务记录创建时间，不代表处理成功。可省略。
        update_time: 平台最近一次更新该记录的时间。可省略。
    """

    mchid: str
    merchant_name: Optional[str] = None
    create_time: Optional[str] = None
    update_time: Optional[str] = None


class PayGiftMerchantPage(Response):
    """PayGiftMerchantPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 符合查询条件的记录总数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        limit: 每页最多返回的记录数。必返。
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
    """

    data: Optional[list[PayGiftMerchant]] = None
    total_count: int
    offset: int
    limit: int
    activity_id: str


class PayGiftInvalidMerchant(Response):
    """PayGiftInvalidMerchant 响应字段.

    Attributes:
        mchid: 参与支付有礼活动的商户号。可省略。
        invalid_reason: 商户无法参与活动的原因。可省略。
    """

    mchid: Optional[str] = None
    invalid_reason: Optional[str] = None


class PayGiftMerchantsAdded(Response):
    """PayGiftMerchantsAdded 响应字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。可省略，最多 20 个字符。
        invalid_merchant_id_list: 未通过校验的商户，应按活动查询实际发券商户后核对。可省略。
        add_time: 商户加入活动的时间。可省略。
    """

    activity_id: Optional[str] = None
    invalid_merchant_id_list: Optional[list[PayGiftInvalidMerchant]] = None
    add_time: Optional[str] = None


class PayGiftMerchantsRemoved(Response):
    """PayGiftMerchantsRemoved 响应字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
        delete_time: 商户从活动中移除的时间。可省略。
    """

    activity_id: str
    delete_time: Optional[str] = None


class PayGiftGoods(Response):
    """PayGiftGoods 响应字段.

    Attributes:
        goods_id: 优惠关联的商品编号。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    goods_id: str
    create_time: str
    update_time: str


class PayGiftGoodsPage(Response):
    """PayGiftGoodsPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 符合查询条件的记录总数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        limit: 每页最多返回的记录数。必返。
        activity_id: 微信支付生成的活动标识。必返，最多 20 个字符。
    """

    data: Optional[list[PayGiftGoods]] = None
    total_count: int
    offset: int
    limit: int
    activity_id: str


for _model in (
    FavorStockCreated,
    FavorStockStarted,
    FavorStockPaused,
    FavorStockRestarted,
    FavorNormalCouponInfo,
    FavorDiscountInfo,
    FavorCutToInfo,
    FavorStockRules,
    FavorRegion,
    FavorStock,
    FavorStockPage,
    FavorStockMerchants,
    FavorStockItems,
    FavorCouponSent,
    FavorCoupon,
    FavorCouponPage,
    FavorCallback,
    FavorCallbackUpdated,
    MarketingImage,
    FavorFlow,
    MarketingPartnerInfo,
    MarketingAuthorizedStock,
    MarketingPartnership,
    MarketingPartnershipEntry,
    MarketingPartnershipPage,
    BusiFavorInfoDayRange,
    BusiFavorInfoWeek,
    BusiFavorInfoDateRange,
    BusiFavorInfoAvailability,
    BusiFavorInfoFixed,
    BusiFavorInfoDiscount,
    BusiFavorInfoExchange,
    BusiFavorInfoUseRule,
    BusiFavorInfoMiniProgram,
    BusiFavorInfoEntrance,
    BusiFavorInfoFinder,
    BusiFavorInfoDisplay,
    BusiFavorStockCreated,
    BusiFavorCoupon,
    BusiFavorCouponPage,
    DeliveryPlan,
    DeliveryPlanResult,
    DeliveryPlanPage,
    DeliveryPlanCallback,
    ProductCouponImage,
    ProductCouponChoiceInfo,
    ProductCouponPackageInfo,
    ProductCouponDisplayInfo,
    ProductCouponSingleInfo,
    ProductCouponProgressiveInfo,
    ProductCoupon,
    ProductCouponCreated,
    ProductCouponCallback,
    ProductCouponImageReceipt,
    ProductCouponImageResult,
    ProductCouponImageTask,
    ProductStockDayPeriodInfo,
    ProductStockWeeklyInfo,
    ProductStockIntervalInfo,
    ProductStockPeriodInfo,
    ProductStockNormalInfo,
    ProductStockDiscountInfo,
    ProductStockExchangeInfo,
    ProductStockSingleRuleInfo,
    ProductStockSendRuleInfo,
    ProductStockStoreDisplayInfo,
    ProductStockUsageInfo,
    ProductStockMiniProgramInfo,
    ProductStockOfficialAccountInfo,
    ProductStockDisplayInfo,
    ProductStockNotifyInfo,
    ProductStockStoreInfo,
    ProductStockSent,
    ProductStockCodeCount,
    ProductStockBundleInfo,
    ProductStock,
    ProductStockDetail,
    ProductStockBundleItem,
    ProductStockBundle,
    ProductStockPage,
    ProductStockStoreFailure,
    ProductStockStoreResult,
    ProductStockStorePage,
    ProductStockCodeFailure,
    ProductStockCodeResult,
    ProductUserTagInfo,
    ProductUserPaymentInfo,
    ProductUserScorePaymentInfo,
    ProductUserUsage,
    ProductUserBundleInfo,
    ProductUserCoupon,
    ProductUserConfirmed,
    ProductUserReturned,
    ProductUserBundleItem,
    ProductUserBundle,
    ProductUserPreSendToken,
    ProductUserPage,
    PayGiftTimeInfo,
    PayGiftDayTimeInfo,
    PayGiftPeriodsInfo,
    PayGiftBaseInfo,
    PayGiftAwardInfo,
    PayGiftRuleInfo,
    PayGiftAdvancedInfo,
    PayGiftPaymentMode,
    PayGiftPaymentMethod,
    PayGiftAwardInfoSet,
    PayGiftCreated,
    PayGiftActivity,
    PayGiftSummary,
    PayGiftPage,
    PayGiftTerminated,
    PayGiftMerchant,
    PayGiftMerchantPage,
    PayGiftInvalidMerchant,
    PayGiftMerchantsAdded,
    PayGiftMerchantsRemoved,
    PayGiftGoods,
    PayGiftGoodsPage,
):
    _model.__module__ = f"{__package__}.responses"
