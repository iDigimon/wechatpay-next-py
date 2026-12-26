"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class FavorStockUseRule(TypedDict):
    """FavorStockUseRule 请求字段.

    Attributes:
        max_coupons: 发放总上限，创建时为 5 至 1000 万张。必填。
        max_amount: 总预算，单位为分。固定面额时等于面额乘以发放总上限。必填。
        max_amount_by_day: 每日预算上限，单位为分，创建时不可超过总预算。选填。
        max_coupons_per_user: 每人可领张数，创建时为 1 至 60，不能超过发放总上限。必填。
        natural_person_limit: 是否按自然人限制领取次数。必填。
        prevent_api_abuse: 是否开启防刷拦截。必填。
    """

    max_coupons: int
    max_amount: int
    max_amount_by_day: NotRequired[int]
    max_coupons_per_user: int
    natural_person_limit: bool
    prevent_api_abuse: bool


class FavorPatternInfo(TypedDict):
    """FavorPatternInfo 请求字段.

    Attributes:
        description: 用户可见的使用说明。必填，最多 1000 个字符。
        merchant_logo: 营销图片上传返回的商户标志地址。选填，最多 128 个字符。
        merchant_name: 品牌名称，最多 12 个汉字或 36 个英文字母。选填，最多 36 个字符。
        background_color: 券背景色名称。选填。
        coupon_image: 营销图片上传返回的券详情图片地址。选填，最多 128 个字符。
        jump_target: 卡包跳转目标。跳转小程序时须同时提供应用标识和页面路径。选填。
        mini_program_appid: 跳转目标小程序的 AppID。选填，最多 128 个字符。
        mini_program_path: 小程序页面路径。选填，最多 128 个字符。
    """

    description: str
    merchant_logo: NotRequired[str]
    merchant_name: NotRequired[str]
    background_color: NotRequired[
        Literal[
            "COLOR010",
            "COLOR020",
            "COLOR030",
            "COLOR040",
            "COLOR050",
            "COLOR060",
            "COLOR070",
            "COLOR080",
            "COLOR081",
            "COLOR082",
            "COLOR090",
            "COLOR100",
            "COLOR101",
            "COLOR102",
        ]
    ]
    coupon_image: NotRequired[str]
    jump_target: NotRequired[Literal["PAYMENT_CODE", "MINI_PROGRAM", "DEFAULT_PAGE"]]
    mini_program_appid: NotRequired[str]
    mini_program_path: NotRequired[str]


class FavorFixedNormalCoupon(TypedDict):
    """FavorFixedNormalCoupon 请求字段.

    Attributes:
        coupon_amount: 券面额，单位为分。必填。
        transaction_minimum: 使用门槛，单位为分。必填。
    """

    coupon_amount: int
    transaction_minimum: int


class FavorLimitCard(TypedDict):
    """FavorLimitCard 请求字段.

    Attributes:
        name: 银行卡显示名称。必填，最多 4 个字符。
        bin: 1 至 10 个银行卡 BIN，每个 6 至 9 位数字。必填，每项最多 9 个字符。
    """

    name: str
    bin: list[str]


class FavorCouponUseRule(TypedDict):
    """FavorCouponUseRule 请求字段.

    Attributes:
        fixed_normal_coupon: 固定面额满减券规则。必填。
        goods_tag: 订单优惠标记，须与下单时提供的值一致。选填，每项最多 128 个字符。
        trade_type: 可使用此券的支付方式。选填。
        combine_use: 能否与同一商户创建的其他券叠加。选填。
        available_items: 允许核销的商品编码，最多 50 项。选填，每项最多 128 个字符。
        available_merchants: 允许核销的商户号，1 至 50 项。免充值批次须先核实授权。必填。
        limit_card: 限制指定银行卡 BIN。选填。
    """

    fixed_normal_coupon: FavorFixedNormalCoupon
    goods_tag: NotRequired[list[str]]
    trade_type: NotRequired[
        list[Literal["MICROAPP", "APPPAY", "PPAY", "CARD", "FACE", "OTHER"]]
    ]
    combine_use: NotRequired[bool]
    available_items: NotRequired[list[str]]
    available_merchants: list[str]
    limit_card: NotRequired[FavorLimitCard]


class FavorStockCreateParams(TypedDict):
    """FavorStockCreateParams 请求字段.

    Attributes:
        stock_name: 批次名称，最多 9 个汉字或 20 个英文字母。必填，最多 20 个字符。
        comment: 仅创建商户可见的备注。选填，最多 60 个字符。
        available_begin_time: 开始时间须在未来 365 天内，批次有效期最多 90 天。必填。
        available_end_time: 可用结束时间，使用 RFC 3339 格式。必填。
        stock_use_rule: 批次发放规则。必填。
        pattern_info: 代金券详情页配置。选填。
        coupon_use_rule: 券核销规则。必填。
        no_cash: true 为免充值，false 为预充值。预充值批次激活时锁定预算。必填。
        stock_type: 批次类型。新建批次仅支持 NORMAL 固定面额满减券。必填。
        out_request_no: 商户单据号，建议由商户号、日期和流水号组成。保存原单号并确保全局唯一。必填，最多 128 个字符。
    """

    stock_name: str
    comment: NotRequired[str]
    available_begin_time: str
    available_end_time: str
    stock_use_rule: FavorStockUseRule
    pattern_info: NotRequired[FavorPatternInfo]
    coupon_use_rule: FavorCouponUseRule
    no_cash: bool
    stock_type: Literal["NORMAL"]
    out_request_no: str


class FavorStockParams(TypedDict):
    """FavorStockParams 请求字段.

    Attributes:
        stock_id: 微信支付代金券批次号，最长 20 个字符。必填，最多 20 个字符。
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必填。
    """

    stock_id: str
    stock_creator_mchid: str


class FavorStockScopeParams(TypedDict):
    """FavorStockScopeParams 请求字段.

    Attributes:
        stock_id: 微信支付代金券批次号，最长 20 个字符。必填，最多 20 个字符。
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必填。
        offset: 商户页码最多 1000，单品最多 500，从 0 开始。必填。
        limit: 商户每页最多 50 条，单品每页最多 100 条。必填。
    """

    stock_id: str
    stock_creator_mchid: str
    offset: int
    limit: int


class FavorStockListParams(TypedDict):
    """FavorStockListParams 请求字段.

    Attributes:
        offset: 分页页码，从 0 开始。必填。
        limit: 批次每页最多 10 条。必填。
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必填。
        create_start_time: 按创建时间筛选的起点，传入未编码的 RFC 3339 时间。选填。
        create_end_time: 按创建时间筛选的终点，传入未编码的 RFC 3339 时间。选填。
        status: 批次状态。停止按协议拼写为 stoped。选填。
    """

    offset: int
    limit: int
    stock_creator_mchid: str
    create_start_time: NotRequired[str]
    create_end_time: NotRequired[str]
    status: NotRequired[Literal["unactivated", "audit", "running", "stoped", "paused"]]


class FavorCouponListParams(TypedDict):
    """FavorCouponListParams 请求字段.

    Attributes:
        openid: 用户在调用客户端 appId 下的 OpenID。必填，最多 128 个字符。
        stock_id: 微信支付代金券批次号，最长 20 个字符。选填，最多 20 个字符。
        status: SENDED 只查可用券，USED 同时返回可用和已实扣的券。选填。
        business_type: MULTIUSE 表示消费金。选填。
        creator_mchid: 按批次创建方查询，可筛选状态和批次。与 available_mchid 必须且只能选一项。
        available_mchid: 按可核销商户查询，仅返回可用券。不要传入批次、状态和分页条件。与 creator_mchid 必须且只能选一项。
        offset: 分页页码，从 0 开始。选填。
        limit: 每页条数。选填。
    """

    openid: str
    stock_id: NotRequired[str]
    status: NotRequired[Literal["SENDED", "USED"]]
    business_type: NotRequired[Literal["MULTIUSE"]]
    creator_mchid: NotRequired[str]
    available_mchid: NotRequired[str]
    offset: NotRequired[int]
    limit: NotRequired[int]


class FavorCouponSendParams(TypedDict):
    """FavorCouponSendParams 请求字段.

    Attributes:
        openid: 用户在调用客户端 appId 下的 OpenID。必填，最多 128 个字符。
        stock_id: 微信支付代金券批次号，最长 20 个字符。必填，最多 20 个字符。
        out_request_no: 商户单据号，建议由商户号、日期和流水号组成。保存原单号并确保全局唯一。必填，最多 128 个字符。
        stock_creator_mchid: 批次创建方商户号。跨商户发券前须取得授权。必填。
    """

    openid: str
    stock_id: str
    out_request_no: str
    stock_creator_mchid: str


class FavorCouponGetParams(TypedDict):
    """FavorCouponGetParams 请求字段.

    Attributes:
        openid: 用户在调用客户端 appId 下的 OpenID。必填，最多 128 个字符。
        coupon_id: 微信支付券号，最长 20 个字符。必填，最多 20 个字符。
    """

    openid: str
    coupon_id: str


class FavorCallbackGetParams(TypedDict):
    """FavorCallbackGetParams 请求字段."""


class FavorCallbackSetParams(TypedDict):
    """FavorCallbackSetParams 请求字段.

    Attributes:
        notify_url: 代金券核销回调地址，须为不带参数的 HTTPS 地址。必填，最多 256 个字符。
        switch: 仅支持开启推送。关闭请在商户平台操作。选填。
        appid: 设置核销通知回传 OpenID 的 AppID。空串清除配置，省略则保留原配置。选填，最多 32 个字符。
    """

    notify_url: str
    switch: NotRequired[Literal[True]]
    appid: NotRequired[str]


class MarketingImageParams(TypedDict):
    """MarketingImageParams 请求字段.

    Attributes:
        filename: 营销图片仅支持 JPG、PNG 和 BMP 文件名，最长 128 字符。必填，最多 128 个字符。
        file: 原始图片字节，最大 2 MiB。SDK 按实际文件内容构造签名元数据。必填。
    """

    filename: str
    file: bytes


class FavorFlowParams(TypedDict):
    """FavorFlowParams 请求字段.

    Attributes:
        stock_id: 由当前调用方创建的代金券批次 ID，活动结束次日上午 10 点后可申请。必填，最多 20 个字符。
    """

    stock_id: str


class MarketingPartner(TypedDict):
    """MarketingPartner 请求字段.

    Attributes:
        type: 合作方类别。APPID 指小程序，MERCHANT 指商户号。必填。
        appid: 合作小程序，需与批次归属商户绑定。与 merchant_id 必须且只能选一项。
        merchant_id: 合作商户号，最多 15 位数字。与 appid 必须且只能选一项。
    """

    type: Literal["APPID", "MERCHANT"]
    appid: NotRequired[str]
    merchant_id: NotRequired[str]


class MarketingStockAuthorization(TypedDict):
    """MarketingStockAuthorization 请求字段.

    Attributes:
        business_type: FAVOR_STOCK 为代金券批次，BUSIFAVOR_STOCK 为商家券批次。必填。
        stock_id: 授权营销资源的批次 ID。必填，最多 20 个字符。
    """

    business_type: Literal["FAVOR_STOCK", "BUSIFAVOR_STOCK"]
    stock_id: str


class MarketingPartnershipBuildParams(TypedDict):
    """MarketingPartnershipBuildParams 请求字段.

    Attributes:
        idempotency_key: 本地持久化的唯一业务请求标识，仅作为 Idempotency-Key 请求头发送。必填。
        partner: 营销合作方的类型与身份标识。必填。
        authorized_data: 授权合作方操作的营销批次信息。必填。
    """

    idempotency_key: str
    partner: MarketingPartner
    authorized_data: MarketingStockAuthorization


class MarketingPartnershipListParams(TypedDict):
    """MarketingPartnershipListParams 请求字段.

    Attributes:
        limit: 每页最多 50 条，默认 20 条。选填。
        offset: 分页起始偏移量，从 0 开始。选填。
        authorized_data: 授权合作方操作的营销批次信息。必填。
        partner: 按合作方筛选，省略时返回该批次的全部关系。选填。
    """

    limit: NotRequired[int]
    offset: NotRequired[int]
    authorized_data: MarketingStockAuthorization
    partner: NotRequired[MarketingPartner]


class BusiFavorDayRange(TypedDict):
    """BusiFavorDayRange 请求字段.

    Attributes:
        begin_time: 每日可用时段的起点，以距当日零点的秒数表示。选填。
        end_time: 每日可用时段的终点，以距当日零点的秒数表示。选填。
    """

    begin_time: NotRequired[int]
    end_time: NotRequired[int]


class BusiFavorWeek(TypedDict):
    """BusiFavorWeek 请求字段.

    Attributes:
        week_day: 星期列表，0 表示周日，6 表示周六。指定时段时必填。
        available_day_time: 按当天零点后的秒数指定，最多两个时段。选填。
    """

    week_day: NotRequired[list[int]]
    available_day_time: NotRequired[list[BusiFavorDayRange]]


class BusiFavorDateRange(TypedDict):
    """BusiFavorDateRange 请求字段.

    Attributes:
        begin_time: 有效时段的起点。选填。
        end_time: 有效时段的终点。选填。
    """

    begin_time: NotRequired[str]
    end_time: NotRequired[str]


class BusiFavorAvailability(TypedDict):
    """BusiFavorAvailability 请求字段.

    Attributes:
        available_begin_time: 优惠券可用期的起始时间。必填。
        available_end_time: 须晚于开始时间，批次有效期最长一年。必填。
        available_day_after_receive: 券生效后可使用的天数，含生效日。选填。
        available_week: 按星期设置的循环可用时段。选填。
        irregulary_avaliable_time: 自定义有效区间，沿用微信支付的原字段拼写。选填。
        wait_days_after_receive: 领取后等待天数，最多 30 天，必须搭配 available_day_after_receive。
        available_second_after_receive: 领券后立即生效的秒数，须为 3600 的整数倍，最多 86400。与按天、按周和不规则时段互斥。选填。
    """

    available_begin_time: str
    available_end_time: str
    available_day_after_receive: NotRequired[int]
    available_week: NotRequired[BusiFavorWeek]
    irregulary_avaliable_time: NotRequired[list[BusiFavorDateRange]]
    wait_days_after_receive: NotRequired[int]
    available_second_after_receive: NotRequired[int]


class BusiFavorFixed(TypedDict):
    """BusiFavorFixed 请求字段.

    Attributes:
        discount_amount: 优惠金额，单位分。选填。
        transaction_minimum: 用券所需的最低交易金额，单位为分。选填。
    """

    discount_amount: NotRequired[int]
    transaction_minimum: NotRequired[int]


class BusiFavorDiscount(TypedDict):
    """BusiFavorDiscount 请求字段.

    Attributes:
        discount_percent: 折扣百分比，例如 88 表示八八折。选填。
        transaction_minimum: 用券所需的最低交易金额，单位为分。选填。
    """

    discount_percent: NotRequired[int]
    transaction_minimum: NotRequired[int]


class BusiFavorExchange(TypedDict):
    """BusiFavorExchange 请求字段.

    Attributes:
        exchange_price: 单品换购金额，单位分。选填。
        transaction_minimum: 用券所需的最低交易金额，单位为分。选填。
    """

    exchange_price: NotRequired[int]
    transaction_minimum: NotRequired[int]


class BusiFavorUseRule(TypedDict):
    """BusiFavorUseRule 请求字段.

    Attributes:
        coupon_available_time: 优惠券有效期与可用时段。必填。
        fixed_normal_coupon: 固定面额满减券的门槛和减免金额。选填。
        discount_coupon: 折扣券的使用条件及折扣规则。选填。
        exchange_coupon: 兑换券的使用条件及兑换价格。选填。
        use_method: 线下、小程序或付款码核销。小程序须同时提交应用标识和路径。必填。
        mini_programs_appid: 用券时跳转的小程序 AppID。选填。
        mini_programs_path: 用券时打开的小程序页面路径。选填。
    """

    coupon_available_time: BusiFavorAvailability
    fixed_normal_coupon: NotRequired[BusiFavorFixed]
    discount_coupon: NotRequired[BusiFavorDiscount]
    exchange_coupon: NotRequired[BusiFavorExchange]
    use_method: Literal["OFF_LINE", "MINI_PROGRAMS", "PAYMENT_CODE"]
    mini_programs_appid: NotRequired[str]
    mini_programs_path: NotRequired[str]


class BusiFavorMiniProgram(TypedDict):
    """BusiFavorMiniProgram 请求字段.

    Attributes:
        mini_programs_appid: 用券时跳转的小程序 AppID。必填。
        mini_programs_path: 用券时打开的小程序页面路径。必填。
        entrance_words: 小程序入口的按钮文字。必填，最多 5 个字符。
        guiding_words: 入口旁引导用户操作的提示语。选填，最多 6 个字符。
    """

    mini_programs_appid: str
    mini_programs_path: str
    entrance_words: str
    guiding_words: NotRequired[str]


class BusiFavorEntrance(TypedDict):
    """BusiFavorEntrance 请求字段.

    Attributes:
        mini_programs_info: 自定义入口对应的小程序及展示文案。选填。
        appid: 目标小程序的 AppID。选填。
        hall_id: 更多优惠入口关联的营销馆标识。选填。
        store_id: 关联的门店编号。选填。
        code_display_mode: 券码展示方式，可隐藏或显示条形码、二维码。选填。
    """

    mini_programs_info: NotRequired[BusiFavorMiniProgram]
    appid: NotRequired[str]
    hall_id: NotRequired[str]
    store_id: NotRequired[str]
    code_display_mode: NotRequired[Literal["NOT_SHOW", "BARCODE", "QRCODE"]]


class BusiFavorFinder(TypedDict):
    """BusiFavorFinder 请求字段.

    Attributes:
        finder_id: 商户视频号标识。选填。
        finder_video_id: 用于展示的视频动态标识。选填。
        finder_video_cover_image_url: 视频封面图片地址。选填。
    """

    finder_id: NotRequired[str]
    finder_video_id: NotRequired[str]
    finder_video_cover_image_url: NotRequired[str]


class BusiFavorDisplay(TypedDict):
    """BusiFavorDisplay 请求字段.

    Attributes:
        description: 商家券详情页展示的使用须知。选填，最多 1000 个字符。
        merchant_logo_url: 商户标志图片地址。选填。
        background_color: 券面或活动页的背景色。选填。
        coupon_image_url: 券面展示图片地址。选填。
        finder_info: 券详情中展示的视频号内容。选填。
    """

    description: NotRequired[str]
    merchant_logo_url: NotRequired[str]
    background_color: NotRequired[str]
    coupon_image_url: NotRequired[str]
    finder_info: NotRequired[BusiFavorFinder]


class BusiFavorSendRule(TypedDict):
    """BusiFavorSendRule 请求字段.

    Attributes:
        max_coupons: 该批次最多可发放的券张数。选填。
        max_coupons_per_user: 每用户最多领取 100 张。必填。
        max_coupons_by_day: 仅折扣与换购券支持每日发放上限。选填。
        natural_person_limit: 是否合并同一自然人名下各账户的领券次数。选填。
        prevent_api_abuse: 是否拦截可疑账户领券。选填。
    """

    max_coupons: NotRequired[int]
    max_coupons_per_user: int
    max_coupons_by_day: NotRequired[int]
    natural_person_limit: NotRequired[bool]
    prevent_api_abuse: NotRequired[bool]


class BusiFavorNotifyConfig(TypedDict):
    """BusiFavorNotifyConfig 请求字段.

    Attributes:
        notify_appid: 接收优惠券事件通知的应用 AppID。选填，最多 64 个字符。
    """

    notify_appid: NotRequired[str]


class BusiFavorStockCreateParams(TypedDict):
    """BusiFavorStockCreateParams 请求字段.

    Attributes:
        stock_name: 商家券批次名称，最多 21 字。必填，最多 21 个字符。
        comment: 商户为券批次设置的备注。选填，最多 20 个字符。
        goods_name: 适用商品描述，最多 15 字。必填，最多 15 个字符。
        stock_type: 满减、折扣和换购对应三种互斥核销规则。必填。
        coupon_use_rule: 券的使用门槛、优惠内容与有效期规则。必填。
        stock_send_rule: 批次的发放总量及限领规则。必填。
        out_request_no: 商户请求单号，按商户号、日期和流水号组成。创建前保存并保证唯一。必填，最多 128 个字符。
        custom_entrance: 券详情页的自定义跳转入口。选填。
        display_pattern_info: 券面样式、商户标志及展示内容。选填。
        coupon_code_mode: 微信分配券码、发放时指定券码或使用预上传券码。必填。
        notify_config: 优惠券相关通知设置。选填。
    """

    stock_name: str
    comment: NotRequired[str]
    goods_name: str
    stock_type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    coupon_use_rule: BusiFavorUseRule
    stock_send_rule: BusiFavorSendRule
    out_request_no: str
    custom_entrance: NotRequired[BusiFavorEntrance]
    display_pattern_info: NotRequired[BusiFavorDisplay]
    coupon_code_mode: Literal["WECHATPAY_MODE", "MERCHANT_API", "MERCHANT_UPLOAD"]
    notify_config: NotRequired[BusiFavorNotifyConfig]


class PartnerBusiFavorStockCreateParams(TypedDict):
    """PartnerBusiFavorStockCreateParams 请求字段.

    Attributes:
        stock_name: 商家券批次名称，最多 21 字。必填，最多 21 个字符。
        comment: 商户为券批次设置的备注。选填，最多 20 个字符。
        goods_name: 适用商品描述，最多 15 字。必填，最多 15 个字符。
        stock_type: 满减、折扣和换购对应三种互斥核销规则。必填。
        coupon_use_rule: 券的使用门槛、优惠内容与有效期规则。必填。
        stock_send_rule: 批次的发放总量及限领规则。必填。
        out_request_no: 商户请求单号，按商户号、日期和流水号组成。创建前保存并保证唯一。必填，最多 128 个字符。
        custom_entrance: 券详情页的自定义跳转入口。选填。
        display_pattern_info: 券面样式、商户标志及展示内容。选填。
        coupon_code_mode: 微信分配券码、发放时指定券码或使用预上传券码。必填。
        notify_config: 优惠券相关通知设置。选填。
        belong_merchant: 归属子商户号，最多 15 位。必填。
    """

    stock_name: str
    comment: NotRequired[str]
    goods_name: str
    stock_type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    coupon_use_rule: BusiFavorUseRule
    stock_send_rule: BusiFavorSendRule
    out_request_no: str
    custom_entrance: NotRequired[BusiFavorEntrance]
    display_pattern_info: NotRequired[BusiFavorDisplay]
    coupon_code_mode: Literal["WECHATPAY_MODE", "MERCHANT_API", "MERCHANT_UPLOAD"]
    notify_config: NotRequired[BusiFavorNotifyConfig]
    belong_merchant: str


class BusiFavorCouponListParams(TypedDict):
    """BusiFavorCouponListParams 请求字段.

    Attributes:
        openid: 领券人在调用方应用下的 OpenID。必填。
        appid: 取得用户 OpenID 的 AppID，须与调用方或归属商户有绑定关系。必填。
        stock_id: 优惠券的发放批次标识。选填。
        creator_merchant: 按批次创建方查询时填写创建方商户号。选填。
        belong_merchant: 按批次归属方查询时填写归属商户号。选填。
        sender_merchant: 按发放方查询时填写发放商户号，委托发券时填写受委托发券的商户号。选填。
        coupon_state: 用户手中优惠券的当前状态。选填。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页最多返回的记录数。选填。
    """

    openid: str
    appid: str
    stock_id: NotRequired[str]
    creator_merchant: NotRequired[str]
    belong_merchant: NotRequired[str]
    sender_merchant: NotRequired[str]
    coupon_state: NotRequired[
        Literal["SENDED", "USED", "EXPIRED", "DELETED", "DEACTIVATED"]
    ]
    offset: NotRequired[int]
    limit: NotRequired[int]


class BusiFavorCouponGetParams(TypedDict):
    """BusiFavorCouponGetParams 请求字段.

    Attributes:
        openid: 领券人在调用方应用下的 OpenID。必填。
        appid: 取得用户 OpenID 的 AppID，须与调用方或归属商户有绑定关系。必填。
        coupon_code: 商家券唯一券码，不是代金券 coupon_id。必填。
    """

    openid: str
    appid: str
    coupon_code: str


class MemberCardGuide(TypedDict):
    """MemberCardGuide 请求字段.

    Attributes:
        staff_name: 会员服务人员姓名。必填，最多 12 个字符。
        head_image_url: 营销图片上传返回的 HTTPS 地址，头像须 120×120，图片小于 1 MiB。必填，最多 128 个字符。
        contact_information_name: 向会员展示的联系方式名称。选填，最多 5 个字符。
        contact_information_value: 与联系方式名称对应的具体联系信息。选填，最多 14 个字符。
        phone_number: 供用户联系的服务电话。选填，最多 13 个字符。
    """

    staff_name: str
    head_image_url: str
    contact_information_name: NotRequired[str]
    contact_information_value: NotRequired[str]
    phone_number: NotRequired[str]


class PartnerMemberCardGuide(TypedDict):
    """PartnerMemberCardGuide 请求字段.

    Attributes:
        staff_name: 会员服务人员姓名。必填，最多 12 个字符。
        head_image_url: 营销图片上传返回的 HTTPS 地址，头像须 120×120，图片小于 1 MiB。必填，最多 128 个字符。
        contact_information_name: 向会员展示的联系方式名称。选填，最多 5 个字符。
        contact_information_value: 与联系方式名称对应的具体联系信息。选填，最多 14 个字符。
        phone_number: 供用户联系的服务电话。选填。
    """

    staff_name: str
    head_image_url: str
    contact_information_name: NotRequired[str]
    contact_information_value: NotRequired[str]
    phone_number: NotRequired[str]


class MemberCardRightsParams(TypedDict):
    """MemberCardRightsParams 请求字段.

    Attributes:
        card_id: 微信会员卡模板 ID，使用 membercard-open 接口。必填，最多 32 个字符。
        code: 用户持有的微信会员卡 Code。必填，最多 32 个字符。
        out_request_no: 唯一业务单号，提交前持久化请求，避免重复调整积分。必填，最多 128 个字符。
        before_bonus_value: 变更前积分。选填。
        bonus_value: 变更后的积分余额。选填。
        add_bonus_value: 积分变化值，扣减传负数。三项同时提交时必须等于变更后减变更前。
        need_inform_bonus: 积分变更时是否通知，默认 true。选填。
        member_price_word: 会员专享价栏目文案。选填，最多 8 个字符。
        fapiao_jump_word: 发票栏跳转文案。选填，最多 6 个字符。
        guide: 会员专属咨询信息。选填。
    """

    card_id: str
    code: str
    out_request_no: str
    before_bonus_value: NotRequired[int]
    bonus_value: NotRequired[int]
    add_bonus_value: NotRequired[int]
    need_inform_bonus: NotRequired[bool]
    member_price_word: NotRequired[str]
    fapiao_jump_word: NotRequired[str]
    guide: NotRequired[MemberCardGuide]


class PartnerMemberCardRightsParams(TypedDict):
    """PartnerMemberCardRightsParams 请求字段.

    Attributes:
        card_id: 微信会员卡模板 ID，使用 membercard-open 接口。必填，最多 32 个字符。
        code: 用户持有的微信会员卡 Code。必填，最多 32 个字符。
        out_request_no: 唯一业务单号，提交前持久化请求，避免重复调整积分。必填，最多 128 个字符。
        before_bonus_value: 变更前积分。选填。
        bonus_value: 变更后的积分余额。选填。
        add_bonus_value: 积分变化值，扣减传负数。三项同时提交时必须等于变更后减变更前。
        need_inform_bonus: 积分变更时是否通知，默认 true。选填。
        member_price_word: 会员专享价栏目文案。选填，最多 8 个字符。
        fapiao_jump_word: 发票栏跳转文案。选填，最多 6 个字符。
        guide: 会员专属咨询信息。选填。
    """

    card_id: str
    code: str
    out_request_no: str
    before_bonus_value: NotRequired[int]
    bonus_value: NotRequired[int]
    add_bonus_value: NotRequired[int]
    need_inform_bonus: NotRequired[bool]
    member_price_word: NotRequired[str]
    fapiao_jump_word: NotRequired[str]
    guide: NotRequired[PartnerMemberCardGuide]


class DeliveryPlanCreateParams(TypedDict):
    """DeliveryPlanCreateParams 请求字段.

    Attributes:
        out_request_no: 按品牌去重，使用 6 至 40 位字母、数字、短横线或下划线。必填，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必填，最多 32 个字符。
        product_coupon_id: 商品券标识，用于区分不同券产品。必填，最多 40 个字符。
        stock_id: 优惠券的发放批次标识。选填，最多 40 个字符。
        reuse_coupon_config: 仅单券可复用商品券名称、库存、限额和投放起止时间。多次优惠必须自定义。必填。
        plan_name: 商户设置的投放计划名称。选填，最多 36 个字符。
        total_count: 投放库存不得低于 10000，且不可超过券可用库存。选填。
        user_limit: 同一用户在该投放计划下的领取上限。选填。
        daily_limit: 投放计划每天允许领取的数量上限。选填。
        delivery_start_time: 晚于当前时间和批次开始时间。选填。
        delivery_end_time: 预留领券等待天数和可用天数，在批次结束前停止投放。选填。
        recommend_word: 向用户推荐该优惠的展示文案。选填，最多 27 个字符。
        usage_mode: 默认 SINGLE 传 stock_id，多次优惠传 stock_bundle_id。选填。
        stock_bundle_id: 多次优惠商品券的批次组标识。选填。
        exclude_expired_coupon_from_limit: 仅未核销的券过期后释放用户领取次数，未设置时不释放。选填。
    """

    out_request_no: str
    brand_id: str
    product_coupon_id: str
    stock_id: NotRequired[str]
    reuse_coupon_config: bool
    plan_name: NotRequired[str]
    total_count: NotRequired[int]
    user_limit: NotRequired[int]
    daily_limit: NotRequired[int]
    delivery_start_time: NotRequired[str]
    delivery_end_time: NotRequired[str]
    recommend_word: NotRequired[str]
    usage_mode: NotRequired[Literal["SINGLE", "PROGRESSIVE_BUNDLE"]]
    stock_bundle_id: NotRequired[str]
    exclude_expired_coupon_from_limit: NotRequired[bool]


class DeliveryPlanListParams(TypedDict):
    """DeliveryPlanListParams 请求字段.

    Attributes:
        brand_id: 微信支付分配的品牌标识。必填，最多 32 个字符。
        page_size: 每页 1 至 50 条，默认 10 条。选填。
        offset: 分页起始偏移量，从 0 开始。选填。
        plan_state: 投放计划的当前状态。选填。
        audit_state: 查询使用带 AUDIT_ 前缀的审核状态，通知中的审核状态不带该前缀。选填。
        plan_id: 投放计划标识。选填，最多 32 个字符。
    """

    brand_id: str
    page_size: NotRequired[int]
    offset: NotRequired[int]
    plan_state: NotRequired[
        Literal["CREATED", "TERMINATED", "EXPIRED", "DELIVERING", "PAUSED"]
    ]
    audit_state: NotRequired[
        Literal["AUDIT_INITIAL", "AUDIT_PROCESSING", "AUDIT_PASSED", "AUDIT_REJECTED"]
    ]
    plan_id: NotRequired[str]


class DeliveryPlanChanges(TypedDict):
    """DeliveryPlanChanges 请求字段.

    Attributes:
        plan_name: 改名触发审核。选填，最多 36 个字符。
        total_count: 为投放计划分配的总库存数量。选填。
        user_limit: 同一用户在该投放计划下的领取上限。选填。
        daily_limit: 投放计划每天允许领取的数量上限。选填。
        delivery_end_time: 仅可延长，且不能超过批次允许的最晚时间。选填。
        recommend_word: 最多 9 个中文字符或 18 个英文字符。复用券信息时仅能修改此项。选填，最多 27 个字符。
    """

    plan_name: NotRequired[str]
    total_count: NotRequired[int]
    user_limit: NotRequired[int]
    daily_limit: NotRequired[int]
    delivery_end_time: NotRequired[str]
    recommend_word: NotRequired[str]


class DeliveryPlanUpdateParams(TypedDict):
    """DeliveryPlanUpdateParams 请求字段.

    Attributes:
        plan_id: 投放计划标识。必填，最多 32 个字符。
        modify_content: 本次要变更的投放计划设置。必填。
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必填，最多 40 个字符。
    """

    plan_id: str
    modify_content: DeliveryPlanChanges
    out_request_no: str


class DeliveryPlanTerminateParams(TypedDict):
    """DeliveryPlanTerminateParams 请求字段.

    Attributes:
        plan_id: 投放计划标识。必填，最多 32 个字符。
    """

    plan_id: str


class DeliveryPlanCallbackParams(TypedDict):
    """DeliveryPlanCallbackParams 请求字段.

    Attributes:
        notify_url: 回调地址按签名服务商配置。投放状态或审核状态变更时接收通知。必填，最多 256 个字符。
    """

    notify_url: str


class ProductCouponUploadParams(TypedDict):
    """ProductCouponUploadParams 请求字段.

    Attributes:
        filename: JPG、BMP 或 PNG 文件名，最多 150 个字符。必填。
        file: 图片字节，最大 2 MiB，SDK 计算摘要并签名。必填。
    """

    filename: str
    file: bytes


class ProductCouponChoice(TypedDict):
    """ProductCouponChoice 请求字段.

    Attributes:
        name: 套餐可选单品名称。必填，最多 25 个字符。
        price: 套餐内单品价格，单位为分。必填。
        count: 选择此项可获得的单品件数。必填。
        image_url: 商品或素材图片地址。选填。
        mini_program_appid: 目标小程序的 AppID。选填。
        mini_program_path: 目标小程序内的页面路径。选填。
    """

    name: str
    price: int
    count: int
    image_url: NotRequired[str]
    mini_program_appid: NotRequired[str]
    mini_program_path: NotRequired[str]


class ProductCouponPackage(TypedDict):
    """ProductCouponPackage 请求字段.

    Attributes:
        name: 商品券套餐名称。必填，最多 25 个字符。
        pick_count: 用户可从选项中挑选的单品件数。必填。
        choice_list: 套餐中可选的单品列表。必填。
    """

    name: str
    pick_count: int
    choice_list: list[ProductCouponChoice]


class ProductCouponDisplay(TypedDict):
    """ProductCouponDisplay 请求字段.

    Attributes:
        name: 商品券名称。必填，最多 25 个字符。
        image_url: 商品券图片上传所得地址。省略时由平台生成。选填。
        background_url: 专用上传的商品券背景图。必填。
        detail_image_url_list: 商品详情图最多 8 张。选填。
        original_price: 商品展示原价，单位为分。选填。
        combo_package_list: 指定商品券必填，最多 50 个组合。
    """

    name: str
    image_url: NotRequired[str]
    background_url: str
    detail_image_url_list: NotRequired[list[str]]
    original_price: NotRequired[int]
    combo_package_list: NotRequired[list[ProductCouponPackage]]


class ProductStockNormal(TypedDict):
    """ProductStockNormal 请求字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必填。
        discount_amount: 减免金额，单位为分。必填。
    """

    threshold: int
    discount_amount: int


class ProductStockDiscount(TypedDict):
    """ProductStockDiscount 请求字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必填。
        percent_off: 减免百分比，30 表示减免 30%，即七折。必填。
    """

    threshold: int
    percent_off: int


class ProductCouponSingle(TypedDict):
    """ProductCouponSingle 请求字段.

    Attributes:
        normal_coupon: 满减券的优惠规则。选填。
        discount_coupon: 折扣券的使用条件及折扣规则。选填。
    """

    normal_coupon: NotRequired[ProductStockNormal]
    discount_coupon: NotRequired[ProductStockDiscount]


class ProductCouponProgressive(TypedDict):
    """ProductCouponProgressive 请求字段.

    Attributes:
        count: 应与批次组的阶梯数相同，3 至 15 次。必填。
        interval_days: 按自然日计算，0 至 7 天。默认 0 表示不限制。选填。
    """

    count: int
    interval_days: NotRequired[int]


class ProductCouponDisplayUpdate(TypedDict):
    """ProductCouponDisplayUpdate 请求字段.

    Attributes:
        name: 商品券名称。必填，最多 25 个字符。
        image_url: 商品或素材图片地址。必填。
        background_url: 商品券背景图地址。必填。
        detail_image_url_list: 商品券详情页的图片地址列表。选填。
        original_price: 商品展示原价，单位为分。选填。
        combo_package_list: 可供用户选择的商品套餐列表。选填。
    """

    name: str
    image_url: str
    background_url: str
    detail_image_url_list: NotRequired[list[str]]
    original_price: NotRequired[int]
    combo_package_list: NotRequired[list[ProductCouponPackage]]


class ProductStockSendRule(TypedDict):
    """ProductStockSendRule 请求字段.

    Attributes:
        max_count: 总发放次数上限，最多一亿次。必填。
        max_count_per_day: 每日发放次数上限，最多一亿次。批次组仅首轮受限。选填。
        max_count_per_user: 每位用户可领次数，最多 100 次。必填。
    """

    max_count: int
    max_count_per_day: NotRequired[int]
    max_count_per_user: int


class ProductStockDayPeriod(TypedDict):
    """ProductStockDayPeriod 请求字段.

    Attributes:
        begin_time: 当日零点起算的秒数，须早于结束时刻。必填。
        end_time: 当日零点起算的秒数，最大为 86399。必填。
    """

    begin_time: int
    end_time: int


class ProductStockWeekly(TypedDict):
    """ProductStockWeekly 请求字段.

    Attributes:
        day_list: 可用的星期数，不可重复。必填。
        day_period_list: 最多三个当天有效时段，省略时全天有效。选填。
    """

    day_list: list[
        Literal[
            "MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"
        ]
    ]
    day_period_list: NotRequired[list[ProductStockDayPeriod]]


class ProductStockInterval(TypedDict):
    """ProductStockInterval 请求字段.

    Attributes:
        begin_time: 有效时段的起点。必填。
        end_time: 有效时段的终点。必填。
    """

    begin_time: str
    end_time: str


class ProductStockPeriod(TypedDict):
    """ProductStockPeriod 请求字段.

    Attributes:
        available_begin_time: 批次起始时间，RFC 3339。创建时最晚为当前时间后 90 天。必填。
        available_end_time: 批次截止时间，最长有效期 366 天。必填。
        available_days: 券生效后的可用天数，最多 365 天。选填。
        wait_days_after_receive: 领券后等待天数，最多 30 天，须同时提供可用天数。选填。
        weekly_available_period: 每周固定时段，可与按天有效期取交集。选填。
        irregular_available_period_list: 最多两个不重叠区间，不能叠加按天、按周或按秒规则。选填。
        available_seconds: 立即生效的秒数，整小时且最多 86400 秒，与其他细分规则互斥。选填。
    """

    available_begin_time: str
    available_end_time: str
    available_days: NotRequired[int]
    wait_days_after_receive: NotRequired[int]
    weekly_available_period: NotRequired[ProductStockWeekly]
    irregular_available_period_list: NotRequired[list[ProductStockInterval]]
    available_seconds: NotRequired[int]


class ProductStockExchange(TypedDict):
    """ProductStockExchange 请求字段.

    Attributes:
        threshold: 优惠门槛，金额以分为单位，允许 0。必填。
        exchange_price: 兑换金额，单位为分，可为 0。必填。
    """

    threshold: int
    exchange_price: int


class ProductStockSingleRule(TypedDict):
    """ProductStockSingleRule 请求字段.

    Attributes:
        coupon_available_period: 该批次商品券的可用时间范围。必填。
        normal_coupon: 满减规则，单券全场或品类优惠从商品券继承。选填。
        discount_coupon: 折扣规则，单券全场或品类优惠从商品券继承。选填。
        exchange_coupon: 兑换规则，仅部分商品适用。选填。
    """

    coupon_available_period: ProductStockPeriod
    normal_coupon: NotRequired[ProductStockNormal]
    discount_coupon: NotRequired[ProductStockDiscount]
    exchange_coupon: NotRequired[ProductStockExchange]


class ProductStockStoreDisplay(TypedDict):
    """ProductStockStoreDisplay 请求字段.

    Attributes:
        description: 可核销商品券的门店范围说明。必填，最多 1000 个字符。
        mini_program_appid: 目标小程序的 AppID。选填。
        mini_program_path: 目标小程序内的页面路径。选填。
    """

    description: str
    mini_program_appid: NotRequired[str]
    mini_program_path: NotRequired[str]


class ProductStockUsage(TypedDict):
    """ProductStockUsage 请求字段.

    Attributes:
        coupon_usage_method_list: 核销方式，投放计划暂不支持 OFFLINE。必填。
        mini_program_appid: 支持小程序核销时填写已绑定的小程序 AppID。选填。
        mini_program_path: 须与小程序 AppID 同传。选填。
        app_path: 打开应用后定位到的页面路径。选填。
        usage_description: 券核销规则说明，最多 1000 字。必填，最多 1000 个字符。
        coupon_available_store_info: 向用户展示的适用门店信息。选填。
        app_jump_type: APP 核销填写跳转方式，H5 填写 app_path，口令链接填写 passcode_link。选填。
        passcode_link: 通过口令跳转到用券页面的链接。选填。
    """

    coupon_usage_method_list: list[
        Literal["OFFLINE", "MINI_PROGRAM", "APP", "PAYMENT_CODE"]
    ]
    mini_program_appid: NotRequired[str]
    mini_program_path: NotRequired[str]
    app_path: NotRequired[str]
    usage_description: str
    coupon_available_store_info: NotRequired[ProductStockStoreDisplay]
    app_jump_type: NotRequired[Literal["H5", "PASSCODE_LINK", "USAGE_GUIDE"]]
    passcode_link: NotRequired[str]


class ProductStockMiniProgram(TypedDict):
    """ProductStockMiniProgram 请求字段.

    Attributes:
        appid: 目标小程序的 AppID。必填。
        path: 小程序内的目标页面路径。必填。
        entrance_wording: 跳转入口的显示文字。必填，最多 5 个字符。
        guidance_wording: 引导用户进入目标页面的提示语。必填，最多 6 个字符。
    """

    appid: str
    path: str
    entrance_wording: str
    guidance_wording: str


class ProductStockOfficialAccount(TypedDict):
    """ProductStockOfficialAccount 请求字段.

    Attributes:
        appid: 接收用户跳转的公众号 AppID。必填。
    """

    appid: str


class ProductStockDisplay(TypedDict):
    """ProductStockDisplay 请求字段.

    Attributes:
        code_display_mode: 隐藏、条形码或二维码。必填。
        background_color: 卡包背景色名称，默认 Color020。选填。
        entrance_mini_program: 券面上跳转小程序的入口设置。选填。
        entrance_official_account: 券面上跳转公众号的入口设置。选填。
    """

    code_display_mode: Literal["INVISIBLE", "BARCODE", "QRCODE"]
    background_color: NotRequired[str]
    entrance_mini_program: NotRequired[ProductStockMiniProgram]
    entrance_official_account: NotRequired[ProductStockOfficialAccount]


class ProductStockNotify(TypedDict):
    """ProductStockNotify 请求字段.

    Attributes:
        notify_appid: 品牌或服务商绑定的应用，用于计算事件通知中的用户 OpenID。必填。
    """

    notify_appid: str


class ProductStockConfig(TypedDict):
    """ProductStockConfig 请求字段.

    Attributes:
        remark: 品牌内部备注，最多 20 字。选填，最多 20 个字符。
        coupon_code_mode: API_ASSIGN 仅支持品牌方自行发券。必填。
        stock_send_rule: 批次的发放总量及限领规则。必填。
        single_usage_rule: 单次用券的条件和优惠规则。必填。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。必填。
        coupon_display_info: 券面内容和入口的展示设置。必填。
        notify_config: 优惠券相关通知设置。必填。
        store_scope: 特定门店模式须在创建后另行关联门店。必填。
    """

    remark: NotRequired[str]
    coupon_code_mode: Literal["WECHATPAY", "UPLOAD", "API_ASSIGN"]
    stock_send_rule: ProductStockSendRule
    single_usage_rule: ProductStockSingleRule
    usage_rule_display_info: ProductStockUsage
    coupon_display_info: ProductStockDisplay
    notify_config: ProductStockNotify
    store_scope: Literal["NONE", "ALL", "SPECIFIC"]


class ProductStockBundleRule(TypedDict):
    """ProductStockBundleRule 请求字段.

    Attributes:
        coupon_available_period: 该批次商品券的可用时间范围。必填。
        normal_coupon_list: 按轮次排列。除首轮外，减免金额不得逐轮降低。与 discount_coupon_list、exchange_coupon_list 必须且只能选一项。
        discount_coupon_list: 按轮次排列。除首轮外，减免百分比不得逐轮降低。与 normal_coupon_list、exchange_coupon_list 必须且只能选一项。
        exchange_coupon_list: 按轮次排列。除首轮外，兑换价不得逐轮升高。与 normal_coupon_list、discount_coupon_list 必须且只能选一项。
    """

    coupon_available_period: ProductStockPeriod
    normal_coupon_list: NotRequired[list[ProductStockNormal]]
    discount_coupon_list: NotRequired[list[ProductStockDiscount]]
    exchange_coupon_list: NotRequired[list[ProductStockExchange]]


class ProductStockBundleConfig(TypedDict):
    """ProductStockBundleConfig 请求字段.

    Attributes:
        remark: 品牌内部备注，最多 20 字。选填，最多 20 个字符。
        coupon_code_mode: 批次组仅支持微信支付生成或商户预上传。必填。
        stock_send_rule: 批次的发放总量及限领规则。必填。
        progressive_bundle_usage_rule: 多次优惠券各次使用的条件和优惠规则。必填。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。必填。
        coupon_display_info: 券面内容和入口的展示设置。必填。
        notify_config: 优惠券相关通知设置。必填。
        store_scope: 特定门店模式须在创建后另行关联门店。必填。
    """

    remark: NotRequired[str]
    coupon_code_mode: Literal["WECHATPAY", "UPLOAD"]
    stock_send_rule: ProductStockSendRule
    progressive_bundle_usage_rule: ProductStockBundleRule
    usage_rule_display_info: ProductStockUsage
    coupon_display_info: ProductStockDisplay
    notify_config: ProductStockNotify
    store_scope: Literal["NONE", "ALL", "SPECIFIC"]


class ProductCouponCreateParams(TypedDict):
    """ProductCouponCreateParams 请求字段.

    Attributes:
        out_request_no: 按品牌唯一，使用 6 至 40 位字母、数字、短横线或下划线。必填，最多 40 个字符。
        scope: ALL 全场、CATEGORY 品类、SINGLE 指定商品。仅指定商品可兑换。必填。
        type: 商品券的优惠类型，区分满减、折扣与换购。必填。
        usage_mode: 单券传 stock，多次优惠传 stock_bundle 与使用次数。必填。
        single_usage_info: 单券全场或品类优惠在此配置。指定商品的优惠改在批次中配置。选填。
        progressive_bundle_usage_info: 多次优惠券各次使用的安排。选填。
        display_info: 商品券的名称、图片与价格等展示信息。必填。
        out_product_no: 品牌方自定义的商品编号。选填，最多 40 个字符。
        stock: 单券批次及发放设置。选填。
        stock_bundle: 多次优惠券的批次组及发放设置。选填。
        brand_id: 微信支付分配的品牌标识。必填。
        available_product_no_list: 仅限单品或品类。最多 100 个商品编码，每项最多 20 位字母或数字。选填，每项最多 20 个字符。
        business_mode: 仅支持 FREE，不配置交易信息。选填。
    """

    out_request_no: str
    scope: Literal["ALL", "SINGLE", "CATEGORY"]
    type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    usage_mode: Literal["SINGLE", "PROGRESSIVE_BUNDLE"]
    single_usage_info: NotRequired[ProductCouponSingle]
    progressive_bundle_usage_info: NotRequired[ProductCouponProgressive]
    display_info: ProductCouponDisplay
    out_product_no: NotRequired[str]
    stock: NotRequired[ProductStockConfig]
    stock_bundle: NotRequired[ProductStockBundleConfig]
    brand_id: str
    available_product_no_list: NotRequired[list[str]]
    business_mode: NotRequired[Literal["FREE"]]


class ProductCouponGetParams(TypedDict):
    """ProductCouponGetParams 请求字段.

    Attributes:
        product_coupon_id: 商品券标识，用于区分不同券产品。必填，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必填。
    """

    product_coupon_id: str
    brand_id: str


class ProductCouponUpdateParams(TypedDict):
    """ProductCouponUpdateParams 请求字段.

    Attributes:
        product_coupon_id: 商品券标识，用于区分不同券产品。必填，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必填。
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必填，最多 40 个字符。
        display_info: 与非空商品编码列表至少提供一项。修改仅对新发的券生效。选填。
        available_product_no_list: 不填或空列表表示保留原编码。选填，每项最多 20 个字符。
    """

    product_coupon_id: str
    brand_id: str
    out_request_no: str
    display_info: NotRequired[ProductCouponDisplayUpdate]
    available_product_no_list: NotRequired[list[str]]


class ProductCouponDeactivateParams(TypedDict):
    """ProductCouponDeactivateParams 请求字段.

    Attributes:
        product_coupon_id: 商品券标识，用于区分不同券产品。必填，最多 40 个字符。
        brand_id: 微信支付分配的品牌标识。必填。
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必填，最多 40 个字符。
        deactivate_reason: 将券或批次设为失效的原因。必填，最多 150 个字符。
    """

    product_coupon_id: str
    brand_id: str
    out_request_no: str
    deactivate_reason: str


class ProductCouponCallbackGetParams(TypedDict):
    """ProductCouponCallbackGetParams 请求字段."""


class ProductCouponCallbackSetParams(TypedDict):
    """ProductCouponCallbackSetParams 请求字段.

    Attributes:
        notify_url: 服务商名下所有品牌共用。先配置接收地址，再创建商品券。必填，最多 256 个字符。
    """

    notify_url: str


class ProductCouponCutOut(TypedDict):
    """ProductCouponCutOut 请求字段.

    Attributes:
        image_url: 商品或素材图片地址。必填。
    """

    image_url: str


class ProductCouponCombine(TypedDict):
    """ProductCouponCombine 请求字段.

    Attributes:
        scope: 优惠适用的商品范围。必填。
        type: 商品券的优惠类型，区分满减、折扣与换购。必填。
        usage_mode: 优惠券的单次或多次使用方式。必填。
        normal_coupon: 满减券的优惠规则。与 discount_coupon、exchange_coupon 必须且只能选一项。
        discount_coupon: 折扣券的使用条件及折扣规则。与 normal_coupon、exchange_coupon 必须且只能选一项。
        exchange_coupon: 兑换券的使用条件及兑换价格。与 normal_coupon、discount_coupon 必须且只能选一项。
        background_color: 券面或活动页的背景色。选填，最多 7 个字符。
    """

    scope: Literal["ALL", "SINGLE", "CATEGORY"]
    type: Literal["NORMAL", "DISCOUNT", "EXCHANGE"]
    usage_mode: Literal["SINGLE"]
    normal_coupon: NotRequired[ProductStockNormal]
    discount_coupon: NotRequired[ProductStockDiscount]
    exchange_coupon: NotRequired[ProductStockExchange]
    background_color: NotRequired[str]


class ProductCouponImageTaskParams(TypedDict):
    """ProductCouponImageTaskParams 请求字段.

    Attributes:
        brand_id: 微信支付分配的品牌标识。必填。
        task_id: 服务商维度唯一，6 至 40 位数字、字母、下划线或短横线。必填，最多 40 个字符。
        image_generation_type: 头图生成方式，支持图片合成或抠图。必填。
    """

    brand_id: str
    task_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]


class ProductCouponImageCreateParams(TypedDict):
    """ProductCouponImageCreateParams 请求字段.

    Attributes:
        brand_id: 微信支付分配的品牌标识。必填。
        task_id: 图片生成任务标识。必填，最多 40 个字符。
        image_generation_type: 头图生成方式，支持图片合成或抠图。必填。
        combine_image: 合成商品券头图所需的素材及设置。与 cut_out 必须且只能选一项。
        cut_out: 抠图处理所需的原始素材。与 combine_image 必须且只能选一项。
    """

    brand_id: str
    task_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]
    combine_image: NotRequired[ProductCouponCombine]
    cut_out: NotRequired[ProductCouponCutOut]


class ProductStockStore(TypedDict):
    """ProductStockStore 请求字段.

    Attributes:
        store_id: 品牌门店 ID。必填。
    """

    store_id: str


class ProductStockCreateParams(TypedDict):
    """ProductStockCreateParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        stock: 单券批次及发放设置。必填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    out_request_no: str
    stock: ProductStockConfig
    brand_id: str


class ProductStockUpdateParams(TypedDict):
    """ProductStockUpdateParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        remark: 商户为商品券批次设置的备注。选填，最多 20 个字符。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。选填。
        coupon_display_info: 券面内容和入口的展示设置。选填。
        notify_config: 优惠券相关通知设置。选填。
        store_scope: 新门店范围。展示变更不影响已发放的券。选填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    out_request_no: str
    remark: NotRequired[str]
    usage_rule_display_info: NotRequired[ProductStockUsage]
    coupon_display_info: NotRequired[ProductStockDisplay]
    notify_config: NotRequired[ProductStockNotify]
    store_scope: NotRequired[Literal["NONE", "ALL", "SPECIFIC"]]
    brand_id: str


class ProductStockStoresParams(TypedDict):
    """ProductStockStoresParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        store_list: 仅 SPECIFIC 可调用，单次最多 200 个门店，服务端去重。必填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    store_list: list[ProductStockStore]
    brand_id: str


class ProductStockBudgetParams(TypedDict):
    """ProductStockBudgetParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        update_mode: 单次只改总预算或日预算，不能切换是否限制日预算。必填。
        current_max_count: 先查批次取得原总上限。选填。
        target_max_count: 新总上限，不能小于已发放总数。选填。
        current_max_count_per_day: 当前日上限。多次优惠读取首轮批次。选填。
        target_max_count_per_day: 新日上限，多次优惠仅首轮受限。选填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    out_request_no: str
    update_mode: Literal["MAX_COUNT", "MAX_COUNT_PER_DAY"]
    current_max_count: NotRequired[int]
    target_max_count: NotRequired[int]
    current_max_count_per_day: NotRequired[int]
    target_max_count_per_day: NotRequired[int]
    brand_id: str


class ProductStockBundleCreateParams(TypedDict):
    """ProductStockBundleCreateParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        stock_bundle: 多次优惠券的批次组及发放设置。必填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    out_request_no: str
    stock_bundle: ProductStockBundleConfig
    brand_id: str


class ProductStockBundleUpdateParams(TypedDict):
    """ProductStockBundleUpdateParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 多次优惠的批次组 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        remark: 商户为商品券批次设置的备注。选填，最多 20 个字符。
        usage_rule_display_info: 展示给用户的使用说明和跳转方式。选填。
        coupon_display_info: 券面内容和入口的展示设置。选填。
        notify_config: 优惠券相关通知设置。选填。
        store_scope: 新门店范围。展示变更不影响已发放的券。选填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_bundle_id: str
    out_request_no: str
    remark: NotRequired[str]
    usage_rule_display_info: NotRequired[ProductStockUsage]
    coupon_display_info: NotRequired[ProductStockDisplay]
    notify_config: NotRequired[ProductStockNotify]
    store_scope: NotRequired[Literal["NONE", "ALL", "SPECIFIC"]]
    brand_id: str


class ProductStockBundleStoresParams(TypedDict):
    """ProductStockBundleStoresParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 多次优惠的批次组 ID。必填，最多 40 个字符。
        store_list: 仅 SPECIFIC 可调用，单次最多 200 个门店，服务端去重。必填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_bundle_id: str
    store_list: list[ProductStockStore]
    brand_id: str


class ProductStockBundleBudgetParams(TypedDict):
    """ProductStockBundleBudgetParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 多次优惠的批次组 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        update_mode: 单次只改总预算或日预算，不能切换是否限制日预算。必填。
        current_max_count: 先查批次取得原总上限。选填。
        target_max_count: 新总上限，不能小于已发放总数。选填。
        current_max_count_per_day: 当前日上限。多次优惠读取首轮批次。选填。
        target_max_count_per_day: 新日上限，多次优惠仅首轮受限。选填。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_bundle_id: str
    out_request_no: str
    update_mode: Literal["MAX_COUNT", "MAX_COUNT_PER_DAY"]
    current_max_count: NotRequired[int]
    target_max_count: NotRequired[int]
    current_max_count_per_day: NotRequired[int]
    target_max_count_per_day: NotRequired[int]
    brand_id: str


class ProductStockListParams(TypedDict):
    """ProductStockListParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        state: 省略时查询全部状态。选填。
        page_size: 每页 1 至 50 个批次，默认 20。选填。
        page_token: 续查时原样传递上一页 next_page_token，首次不传。选填，最多 100 个字符。
        brand_id: 已授权品牌 ID。必填。
        stock_bundle_id: 多次优惠的批次组 ID。选填，最多 40 个字符。
    """

    product_coupon_id: str
    state: NotRequired[
        Literal["AUDITING", "SENDING", "PAUSED", "STOPPED", "DEACTIVATED"]
    ]
    page_size: NotRequired[int]
    page_token: NotRequired[str]
    brand_id: str
    stock_bundle_id: NotRequired[str]


class ProductStockGetParams(TypedDict):
    """ProductStockGetParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    brand_id: str


class ProductStockDeactivateParams(TypedDict):
    """ProductStockDeactivateParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        deactivate_reason: 最多 150 字。已领券的用户可以继续使用。必填，最多 150 个字符。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    out_request_no: str
    deactivate_reason: str
    brand_id: str


class ProductStockStoreListParams(TypedDict):
    """ProductStockStoreListParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        page_size: 每页 1 至 200 个门店，默认 20。选填。
        page_token: 续查时原样传递上一页 next_page_token，首次不传。选填，最多 100 个字符。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    page_size: NotRequired[int]
    page_token: NotRequired[str]
    brand_id: str


class ProductStockUploadCodesParams(TypedDict):
    """ProductStockUploadCodesParams 请求字段.

    Attributes:
        product_coupon_id: 微信支付分配的商品券 ID。必填，最多 40 个字符。
        stock_id: 批次 ID，多次优惠使用对应轮次的批次 ID。必填，最多 40 个字符。
        out_request_no: 品牌内唯一的请求单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        code_list: 预上传模式的券码列表，最多 200 个，每个最多 40 位字母、数字、短横线或下划线。必填，每项最多 40 个字符。
        brand_id: 已授权品牌 ID。必填。
    """

    product_coupon_id: str
    stock_id: str
    out_request_no: str
    code_list: list[str]
    brand_id: str


class ProductUserTags(TypedDict):
    """ProductUserTags 请求字段.

    Attributes:
        coupon_tag_list: 会员活动券可标记 MEMBER_ACTIVITY。选填。
    """

    coupon_tag_list: NotRequired[list[Literal["MEMBER_ACTIVITY"]]]


class ProductUserPayment(TypedDict):
    """ProductUserPayment 请求字段.

    Attributes:
        transaction_id: 微信支付单号，与商户订单号至少填一项，同时填写时指向同一支付单。transaction_id、out_trade_no 中至少填一项。
        out_trade_no: 核销对应的商户订单号。transaction_id、out_trade_no 中至少填一项，填写时还需提供 mchid。
        mchid: 关联订单的下单商户号，传商户侧订单号时必填。
        sub_mchid: 关联订单的子商户号，服务商模式传商户侧订单号时必填。
    """

    transaction_id: NotRequired[str]
    out_trade_no: NotRequired[str]
    mchid: NotRequired[str]
    sub_mchid: NotRequired[str]


class ProductUserScorePayment(TypedDict):
    """ProductUserScorePayment 请求字段.

    Attributes:
        order_id: 微信支付分服务单号，与商户服务订单号至少填一项。order_id、out_order_no 中至少填一项。
        out_order_no: 商户服务订单号，仅允许数字、大小写字母、下划线、短横线和竖线。order_id、out_order_no 中至少填一项，最多 32 个字符，填写时还需提供 mchid。
        mchid: 关联订单的下单商户号，传商户侧订单号时必填。
        sub_mchid: 关联订单的子商户号，服务商模式传商户侧订单号时必填。
    """

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    mchid: NotRequired[str]
    sub_mchid: NotRequired[str]


class ProductUserPreSendParams(TypedDict):
    """ProductUserPreSendParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        coupon_code: 仅 API_ASSIGN 分配方式必填。至多 40 位字母、数字、下划线或短横线。最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必填，最多 128 个字符。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。选填。
        brand_id: 已授权的品牌 ID。必填。
    """

    openid: str
    product_coupon_id: str
    stock_id: str
    coupon_code: NotRequired[str]
    appid: str
    send_request_no: str
    attach: NotRequired[str]
    brand_id: str


class ProductUserSendParams(TypedDict):
    """ProductUserSendParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        coupon_code: 仅 API_ASSIGN 分配方式必填。至多 40 位字母、数字、下划线或短横线。最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必填，最多 128 个字符。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。选填。
        brand_id: 已授权的品牌 ID。必填。
        coupon_tag_info: 用户商品券标签。选填。
    """

    openid: str
    product_coupon_id: str
    stock_id: str
    coupon_code: NotRequired[str]
    appid: str
    send_request_no: str
    attach: NotRequired[str]
    brand_id: str
    coupon_tag_info: NotRequired[ProductUserTags]


class ProductUserGetParams(TypedDict):
    """ProductUserGetParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str


class ProductUserConfirmParams(TypedDict):
    """ProductUserConfirmParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str


class ProductUserUseParams(TypedDict):
    """ProductUserUseParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        use_time: 核销时间，带时区的 RFC 3339 日期时间。必填。
        store_id: 当前营业且归属同品牌的核销门店。选填。
        associated_order_info: 核销关联的微信支付单。与 associated_pay_score_order_info 必须且只能选一项。
        associated_pay_score_order_info: 核销关联的微信支付分服务单。与 associated_order_info 必须且只能选一项。
        saved_amount: 券实际抵扣金额，单位为分，可为零。选填。
        use_product_no_list: 本次核销的商品编码，须在该券的可用范围内。选填，每项最多 20 个字符。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str
    use_time: str
    store_id: NotRequired[str]
    associated_order_info: NotRequired[ProductUserPayment]
    associated_pay_score_order_info: NotRequired[ProductUserScorePayment]
    saved_amount: NotRequired[int]
    use_product_no_list: NotRequired[list[str]]


class ProductUserListParams(TypedDict):
    """ProductUserListParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 按指定的商品券筛选，省略时查询品牌下所有商品券。选填，最多 40 个字符。
        stock_id: 按指定的商品券批次筛选。选填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        coupon_state: 券状态，CONFIRMING 表示待品牌方确认发放。选填。
        user_coupon_bundle_id: 用户领券产生的券组 ID。选填，最多 40 个字符。
        page_size: 每页 1 至 50 条，默认 20 条。选填。
        page_token: 首页省略，后续请求原样传入上一页的 next_page_token。选填，最多 100 个字符。
        brand_id: 已授权的品牌 ID。必填。
    """

    openid: str
    product_coupon_id: NotRequired[str]
    stock_id: NotRequired[str]
    appid: str
    coupon_state: NotRequired[
        Literal[
            "CONFIRMING",
            "PENDING",
            "EFFECTIVE",
            "USED",
            "EXPIRED",
            "DELETED",
            "DEACTIVATED",
        ]
    ]
    user_coupon_bundle_id: NotRequired[str]
    page_size: NotRequired[int]
    page_token: NotRequired[str]
    brand_id: str


class ProductUserDeactivateParams(TypedDict):
    """ProductUserDeactivateParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。必填。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str
    deactivate_reason: str


class ProductUserReturnParams(TypedDict):
    """ProductUserReturnParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str


class ProductUserBundleSendParams(TypedDict):
    """ProductUserBundleSendParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 商品券下的批次组 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        send_request_no: 品牌侧唯一发券请求单号，6 至 128 位字母、数字、下划线或短横线。必填，最多 128 个字符。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。选填。
        coupon_tag_info: 用户商品券标签。选填。
    """

    openid: str
    product_coupon_id: str
    stock_bundle_id: str
    appid: str
    brand_id: str
    send_request_no: str
    attach: NotRequired[str]
    coupon_tag_info: NotRequired[ProductUserTags]


class ProductUserBundlePreSendParams(TypedDict):
    """ProductUserBundlePreSendParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 商品券下的批次组 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        send_request_no: 品牌侧唯一预发券组单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        attach: 品牌附加信息，最多 150 个字符，不写入日志。选填。
    """

    openid: str
    product_coupon_id: str
    stock_bundle_id: str
    appid: str
    brand_id: str
    send_request_no: str
    attach: NotRequired[str]


class ProductUserBundleDeactivateParams(TypedDict):
    """ProductUserBundleDeactivateParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_bundle_id: 商品券下的批次组 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        user_coupon_bundle_id: 用户领券产生的券组 ID。必填，最多 40 个字符。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        deactivate_reason: 使用户券失效的原因，最多 150 个字符。必填。
    """

    openid: str
    product_coupon_id: str
    stock_bundle_id: str
    appid: str
    brand_id: str
    user_coupon_bundle_id: str
    out_request_no: str
    deactivate_reason: str


class PayGiftTime(TypedDict):
    """PayGiftTime 请求字段.

    Attributes:
        begin_time: 有效时段的起点。必填。
        end_time: 有效时段的终点。必填。
    """

    begin_time: str
    end_time: str


class PayGiftDayTime(TypedDict):
    """PayGiftDayTime 请求字段.

    Attributes:
        begin_day_time: 每天开始时间，按 HHmmss 填写，例如 110000。必填，最多 6 个字符。
        end_day_time: 活动每天可参与的结束时刻，格式为 HHMMSS。必填，最多 6 个字符。
    """

    begin_day_time: str
    end_day_time: str


class PayGiftPeriods(TypedDict):
    """PayGiftPeriods 请求字段.

    Attributes:
        available_time: 活动有效期内允许参与的时间段列表。选填。
        available_day_time: 指定日期内每天可用的时段列表。选填。
    """

    available_time: NotRequired[list[PayGiftTime]]
    available_day_time: NotRequired[list[PayGiftDayTime]]


class PayGiftBase(TypedDict):
    """PayGiftBase 请求字段.

    Attributes:
        activity_name: 支付有礼活动名称。必填，最多 10 个字符。
        activity_second_title: 活动展示副标题。必填，最多 9 个字符。
        merchant_logo_url: 营销图片上传接口返回的商户标识图片地址。必填，最多 128 个字符。
        background_color: 券面或活动页的背景色。选填。
        begin_time: 活动开始时间，活动有效期最多 90 天。必填。
        end_time: 有效时段的终点。必填。
        available_periods: 活动允许参与的日期及每日时段。选填。
        out_request_no: 创建凭据号，按签名商户号、日期 YYYYMMDD、唯一流水拼接。结果不明时保留原值查证。必填，最多 128 个字符。
        delivery_purpose: JUMP_MINI_APP 需同时提供小程序 AppID 与页面路径。必填。
        mini_programs_appid: 用券时跳转的小程序 AppID。选填。
        mini_programs_path: 用券时打开的小程序页面路径。选填，最多 128 个字符。
    """

    activity_name: str
    activity_second_title: str
    merchant_logo_url: str
    background_color: NotRequired[str]
    begin_time: str
    end_time: str
    available_periods: NotRequired[PayGiftPeriods]
    out_request_no: str
    delivery_purpose: Literal["OFF_LINE_PAY", "JUMP_MINI_APP"]
    mini_programs_appid: NotRequired[str]
    mini_programs_path: NotRequired[str]


class PayGiftAward(TypedDict):
    """PayGiftAward 请求字段.

    Attributes:
        stock_id: 优惠券的发放批次标识。必填，最多 20 个字符。
        original_image_url: 奖品展示原图地址。必填，最多 128 个字符。
        thumbnail_url: 奖品展示缩略图地址。选填，最多 128 个字符。
    """

    stock_id: str
    original_image_url: str
    thumbnail_url: NotRequired[str]


class PayGiftRule(TypedDict):
    """PayGiftRule 请求字段.

    Attributes:
        transaction_amount_minimum: 消费门槛，单位为人民币分。必填。
        send_content: 单张券须提供一项奖品。礼包须有 3 至 5 项奖品且每项都有缩略图。必填。
        award_type: 活动发放的奖励类型。必填。
        award_list: 活动关联的奖品列表。必填。
        merchant_option: 确定参与商户名单的方式。必填。
        merchant_id_list: 商家券仅支持手动指定发券商户号，须先核实同品牌关系。必填。
    """

    transaction_amount_minimum: int
    send_content: Literal["SINGLE_COUPON", "GIFT_PACKAGE"]
    award_type: Literal["BUSIFAVOR"]
    award_list: list[PayGiftAward]
    merchant_option: Literal["MANUAL_INPUT_MERCHANT"]
    merchant_id_list: list[str]


class PayGiftAdvanced(TypedDict):
    """PayGiftAdvanced 请求字段.

    Attributes:
        delivery_user_category: 仅投放给会员时还需提供商家会员 AppID。选填。
        merchant_member_appid: 识别商户会员身份所用的 AppID。选填。
        goods_tags: 可触发活动的订单优惠标记列表。选填，每项最多 15 个字符。
    """

    delivery_user_category: NotRequired[
        Literal["DELIVERY_ALL_PERSON", "DELIVERY_MEMBER_PERSON"]
    ]
    merchant_member_appid: NotRequired[str]
    goods_tags: NotRequired[list[str]]


class PayGiftCreateParams(TypedDict):
    """PayGiftCreateParams 请求字段.

    Attributes:
        activity_base_info: 活动名称、有效期等基本信息。必填。
        award_send_rule: 奖品及其发放条件。必填。
        advanced_setting: 活动的参与人群、商品等附加设置。选填。
    """

    activity_base_info: PayGiftBase
    award_send_rule: PayGiftRule
    advanced_setting: NotRequired[PayGiftAdvanced]


class PayGiftGetParams(TypedDict):
    """PayGiftGetParams 请求字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必填，最多 20 个字符。
    """

    activity_id: str


class PayGiftListParams(TypedDict):
    """PayGiftListParams 请求字段.

    Attributes:
        offset: 从零开始的页码。必填。
        limit: 每页 1 至 100 条。必填。
        activity_name: 支付有礼活动名称。选填，最多 10 个字符。
        activity_status: 活动当前的生命周期状态。选填。
        award_type: 活动发放的奖励类型。选填。
    """

    offset: int
    limit: int
    activity_name: NotRequired[str]
    activity_status: NotRequired[
        Literal[
            "ACT_STATUS_UNKNOWN",
            "CREATE_ACT_STATUS",
            "ONGOING_ACT_STATUS",
            "TERMINATE_ACT_STATUS",
            "STOP_ACT_STATUS",
            "OVER_TIME_ACT_STATUS",
            "CREATE_ACT_FAILED",
        ]
    ]
    award_type: NotRequired[Literal["BUSIFAVOR"]]


class PayGiftMembersParams(TypedDict):
    """PayGiftMembersParams 请求字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必填，最多 20 个字符。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页最多返回的记录数。选填。
    """

    activity_id: str
    offset: NotRequired[int]
    limit: NotRequired[int]


class PayGiftAddParams(TypedDict):
    """PayGiftAddParams 请求字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必填，最多 20 个字符。
        merchant_id_list: 参与活动的商户号列表。必填。
        add_request_no: 添加发券商户号的唯一业务单号。必填，最多 128 个字符。
    """

    activity_id: str
    merchant_id_list: list[str]
    add_request_no: str


class PayGiftRemoveParams(TypedDict):
    """PayGiftRemoveParams 请求字段.

    Attributes:
        activity_id: 微信支付生成的活动标识。必填，最多 20 个字符。
        merchant_id_list: 参与活动的商户号列表。必填。
        delete_request_no: 删除发券商户号的唯一业务单号。必填，最多 128 个字符。
    """

    activity_id: str
    merchant_id_list: list[str]
    delete_request_no: str


class FavorCouponListByAvailableMchidParams(TypedDict):
    """FavorCouponListByAvailableMchidParams 请求字段.

    Attributes:
        openid: 用户在调用客户端 appId 下的 OpenID。必填，最多 128 个字符。
        stock_id: 微信支付代金券批次号，最长 20 个字符。选填，最多 20 个字符。
        status: SENDED 只查可用券，USED 同时返回可用和已实扣的券。选填。
        business_type: MULTIUSE 表示消费金。选填。
        offset: 分页页码，从 0 开始。选填。
        limit: 每页条数。选填。
        available_mchid: 按可核销商户查询，仅返回可用券。不要传入批次、状态和分页条件。必填。
    """

    openid: str
    stock_id: NotRequired[str]
    status: NotRequired[Literal["SENDED", "USED"]]
    business_type: NotRequired[Literal["MULTIUSE"]]
    offset: NotRequired[int]
    limit: NotRequired[int]
    available_mchid: str


class FavorCouponListByCreatorMchidParams(TypedDict):
    """FavorCouponListByCreatorMchidParams 请求字段.

    Attributes:
        openid: 用户在调用客户端 appId 下的 OpenID。必填，最多 128 个字符。
        stock_id: 微信支付代金券批次号，最长 20 个字符。选填，最多 20 个字符。
        status: SENDED 只查可用券，USED 同时返回可用和已实扣的券。选填。
        business_type: MULTIUSE 表示消费金。选填。
        offset: 分页页码，从 0 开始。选填。
        limit: 每页条数。选填。
        creator_mchid: 按批次创建方查询，可筛选状态和批次。必填。
    """

    openid: str
    stock_id: NotRequired[str]
    status: NotRequired[Literal["SENDED", "USED"]]
    business_type: NotRequired[Literal["MULTIUSE"]]
    offset: NotRequired[int]
    limit: NotRequired[int]
    creator_mchid: str


class ProductCouponImageCreateByCombineImageParams(TypedDict):
    """ProductCouponImageCreateByCombineImageParams 请求字段.

    Attributes:
        brand_id: 微信支付分配的品牌标识。必填。
        task_id: 图片生成任务标识。必填，最多 40 个字符。
        image_generation_type: 头图生成方式，支持图片合成或抠图。必填。
        combine_image: 合成商品券头图所需的素材及设置。必填。
    """

    brand_id: str
    task_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]
    combine_image: ProductCouponCombine


class ProductCouponImageCreateByCutOutParams(TypedDict):
    """ProductCouponImageCreateByCutOutParams 请求字段.

    Attributes:
        brand_id: 微信支付分配的品牌标识。必填。
        task_id: 图片生成任务标识。必填，最多 40 个字符。
        image_generation_type: 头图生成方式，支持图片合成或抠图。必填。
        cut_out: 抠图处理所需的原始素材。必填。
    """

    brand_id: str
    task_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]
    cut_out: ProductCouponCutOut


class ProductUserUseByAssociatedOrderInfoParams(TypedDict):
    """ProductUserUseByAssociatedOrderInfoParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        use_time: 核销时间，带时区的 RFC 3339 日期时间。必填。
        store_id: 当前营业且归属同品牌的核销门店。选填。
        saved_amount: 券实际抵扣金额，单位为分，可为零。选填。
        use_product_no_list: 本次核销的商品编码，须在该券的可用范围内。选填，每项最多 20 个字符。
        associated_order_info: 核销关联的微信支付单。必填。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str
    use_time: str
    store_id: NotRequired[str]
    saved_amount: NotRequired[int]
    use_product_no_list: NotRequired[list[str]]
    associated_order_info: ProductUserPayment


class ProductUserUseByAssociatedPayScoreOrderInfoParams(TypedDict):
    """ProductUserUseByAssociatedPayScoreOrderInfoParams 请求字段.

    Attributes:
        openid: 当前用户在传入的 appid 下的 OpenID。必填。
        coupon_code: 用户商品券的唯一券码。必填，最多 40 个字符。
        product_coupon_id: 所属品牌的商品券 ID。必填，最多 40 个字符。
        stock_id: 商品券下的批次 ID，组内券也使用实际批次 ID。必填，最多 40 个字符。
        appid: 用户 OpenID 对应的已绑定应用。必填。
        brand_id: 已授权的品牌 ID。必填。
        out_request_no: 品牌侧唯一操作单号，6 至 40 位字母、数字、下划线或短横线。必填，最多 40 个字符。
        use_time: 核销时间，带时区的 RFC 3339 日期时间。必填。
        store_id: 当前营业且归属同品牌的核销门店。选填。
        saved_amount: 券实际抵扣金额，单位为分，可为零。选填。
        use_product_no_list: 本次核销的商品编码，须在该券的可用范围内。选填，每项最多 20 个字符。
        associated_pay_score_order_info: 核销关联的微信支付分服务单。必填。
    """

    openid: str
    coupon_code: str
    product_coupon_id: str
    stock_id: str
    appid: str
    brand_id: str
    out_request_no: str
    use_time: str
    store_id: NotRequired[str]
    saved_amount: NotRequired[int]
    use_product_no_list: NotRequired[list[str]]
    associated_pay_score_order_info: ProductUserScorePayment


for _model in (
    FavorStockUseRule,
    FavorPatternInfo,
    FavorFixedNormalCoupon,
    FavorLimitCard,
    FavorCouponUseRule,
    FavorStockCreateParams,
    FavorStockParams,
    FavorStockScopeParams,
    FavorStockListParams,
    FavorCouponListParams,
    FavorCouponSendParams,
    FavorCouponGetParams,
    FavorCallbackGetParams,
    FavorCallbackSetParams,
    MarketingImageParams,
    FavorFlowParams,
    MarketingPartner,
    MarketingStockAuthorization,
    MarketingPartnershipBuildParams,
    MarketingPartnershipListParams,
    BusiFavorDayRange,
    BusiFavorWeek,
    BusiFavorDateRange,
    BusiFavorAvailability,
    BusiFavorFixed,
    BusiFavorDiscount,
    BusiFavorExchange,
    BusiFavorUseRule,
    BusiFavorMiniProgram,
    BusiFavorEntrance,
    BusiFavorFinder,
    BusiFavorDisplay,
    BusiFavorSendRule,
    BusiFavorNotifyConfig,
    BusiFavorStockCreateParams,
    PartnerBusiFavorStockCreateParams,
    BusiFavorCouponListParams,
    BusiFavorCouponGetParams,
    MemberCardGuide,
    PartnerMemberCardGuide,
    MemberCardRightsParams,
    PartnerMemberCardRightsParams,
    DeliveryPlanCreateParams,
    DeliveryPlanListParams,
    DeliveryPlanChanges,
    DeliveryPlanUpdateParams,
    DeliveryPlanTerminateParams,
    DeliveryPlanCallbackParams,
    ProductCouponUploadParams,
    ProductCouponChoice,
    ProductCouponPackage,
    ProductCouponDisplay,
    ProductCouponSingle,
    ProductCouponProgressive,
    ProductCouponDisplayUpdate,
    ProductCouponCreateParams,
    ProductCouponGetParams,
    ProductCouponUpdateParams,
    ProductCouponDeactivateParams,
    ProductCouponCallbackGetParams,
    ProductCouponCallbackSetParams,
    ProductCouponCutOut,
    ProductCouponCombine,
    ProductCouponImageTaskParams,
    ProductCouponImageCreateParams,
    ProductStockDayPeriod,
    ProductStockWeekly,
    ProductStockInterval,
    ProductStockPeriod,
    ProductStockNormal,
    ProductStockDiscount,
    ProductStockExchange,
    ProductStockSingleRule,
    ProductStockSendRule,
    ProductStockStoreDisplay,
    ProductStockUsage,
    ProductStockMiniProgram,
    ProductStockOfficialAccount,
    ProductStockDisplay,
    ProductStockNotify,
    ProductStockStore,
    ProductStockBundleRule,
    ProductStockConfig,
    ProductStockCreateParams,
    ProductStockUpdateParams,
    ProductStockStoresParams,
    ProductStockBudgetParams,
    ProductStockBundleConfig,
    ProductStockBundleCreateParams,
    ProductStockBundleUpdateParams,
    ProductStockBundleStoresParams,
    ProductStockBundleBudgetParams,
    ProductStockListParams,
    ProductStockGetParams,
    ProductStockDeactivateParams,
    ProductStockStoreListParams,
    ProductStockUploadCodesParams,
    ProductUserTags,
    ProductUserPayment,
    ProductUserScorePayment,
    ProductUserPreSendParams,
    ProductUserSendParams,
    ProductUserGetParams,
    ProductUserConfirmParams,
    ProductUserUseParams,
    ProductUserListParams,
    ProductUserDeactivateParams,
    ProductUserReturnParams,
    ProductUserBundleSendParams,
    ProductUserBundlePreSendParams,
    ProductUserBundleDeactivateParams,
    PayGiftTime,
    PayGiftDayTime,
    PayGiftPeriods,
    PayGiftBase,
    PayGiftAward,
    PayGiftRule,
    PayGiftAdvanced,
    PayGiftCreateParams,
    PayGiftGetParams,
    PayGiftListParams,
    PayGiftMembersParams,
    PayGiftAddParams,
    PayGiftRemoveParams,
    FavorCouponListByAvailableMchidParams,
    FavorCouponListByCreatorMchidParams,
    ProductCouponImageCreateByCombineImageParams,
    ProductCouponImageCreateByCutOutParams,
    ProductUserUseByAssociatedOrderInfoParams,
    ProductUserUseByAssociatedPayScoreOrderInfoParams,
):
    _model.__module__ = f"{__package__}.requests"
