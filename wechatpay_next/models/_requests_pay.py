"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ._requests_shared import EcommerceSettleInfo, H5Info, Payer, SettleInfo


class OrderAmount(TypedDict):
    """OrderAmount 请求字段.

    Attributes:
        total: 订单总金额，单位为分，应与商户订单记录一致。必填。
        currency: 金额币种，境内人民币使用 CNY。选填。
    """

    total: int
    currency: NotRequired[Literal["CNY"]]


class Goods(TypedDict):
    """Goods 请求字段.

    Attributes:
        merchant_goods_id: 商户系统中的商品编码。必填。
        wechatpay_goods_id: 微信支付分配的商品编码。选填，最多 32 个字符。
        goods_name: 商品或服务名称。选填，最多 256 个字符。
        quantity: 商品数量，以件为单位。必填。
        unit_price: 商品单价，单位为分。必填。
    """

    merchant_goods_id: str
    wechatpay_goods_id: NotRequired[str]
    goods_name: NotRequired[str]
    quantity: int
    unit_price: int


class OrderDetail(TypedDict):
    """OrderDetail 请求字段.

    Attributes:
        cost_price: 整张小票的原价，单位为分，可用于标识拆单前金额。选填。
        invoice_id: 商户购物小票编号。选填，最多 32 个字符。
        goods_detail: 本次交易涉及的单品明细列表。选填。
    """

    cost_price: NotRequired[int]
    invoice_id: NotRequired[str]
    goods_detail: NotRequired[list[Goods]]


class StoreInfo(TypedDict):
    """StoreInfo 请求字段.

    Attributes:
        id: 商户系统中的门店编号。必填，最多 32 个字符。
        name: 交易发生的门店名称。选填，最多 256 个字符。
        area_code: 门店所在行政区划编码。选填，最多 32 个字符。
        address: 登记地址或营业地址。选填，最多 512 个字符。
    """

    id: str
    name: NotRequired[str]
    area_code: NotRequired[str]
    address: NotRequired[str]


class SceneInfo(TypedDict):
    """SceneInfo 请求字段.

    Attributes:
        payer_client_ip: 付款人使用设备的客户端 IP 地址。必填。
        device_id: 商户侧终端设备标识。选填，最多 32 个字符。
        store_info: 交易发生的门店信息。选填。
    """

    payer_client_ip: str
    device_id: NotRequired[str]
    store_info: NotRequired[StoreInfo]


class NativePrepayParams(TypedDict):
    """NativePrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]


class JsapiPrepayParams(TypedDict):
    """JsapiPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
        payer: 付款人在对应 AppID 下的用户标识信息。必填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]
    payer: Payer


class TransactionGetParams(TypedDict):
    """TransactionGetParams 请求字段.

    Attributes:
        out_trade_no: 下单时提交的商户订单号。与 transaction_id 必须且只能选一项。
        transaction_id: 微信支付生成的原支付订单号，以字符串传递。与 out_trade_no 必须且只能选一项。
    """

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]


class TransactionCloseParams(TypedDict):
    """TransactionCloseParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    out_trade_no: str


class PartnerNativePrepayParams(TypedDict):
    """PartnerNativePrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户订单号，同一服务商号下跨子商户唯一。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]


class H5SceneInfo(TypedDict):
    """H5SceneInfo 请求字段.

    Attributes:
        payer_client_ip: 付款人终端的实际 IPv4 或 IPv6 地址。必填。
        device_id: 商户侧终端设备标识。选填，最多 32 个字符。
        store_info: 交易发生的门店信息。选填。
        h5_info: H5 支付的场景信息，需同时提供客户端 IP。必填。
    """

    payer_client_ip: str
    device_id: NotRequired[str]
    store_info: NotRequired[StoreInfo]
    h5_info: H5Info


class AppPrepayParams(TypedDict):
    """AppPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]


class H5PrepayParams(TypedDict):
    """H5PrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        settle_info: 订单结算及分账设置。选填。
        scene_info: 交易发生时的场景信息。必填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    settle_info: NotRequired[SettleInfo]
    scene_info: H5SceneInfo


class PartnerAppPrepayParams(TypedDict):
    """PartnerAppPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户订单号，同一服务商号下跨子商户唯一。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 子商户应用的 AppID。用该应用调起 APP 时同时提供 sub_mchid。选填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]


class PartnerH5PrepayParams(TypedDict):
    """PartnerH5PrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户订单号，同一服务商号下跨子商户唯一。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        settle_info: 订单结算及分账设置。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 使用子商户应用下单时提供该应用的 AppID。选填。
        scene_info: 交易发生时的场景信息。必填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    settle_info: NotRequired[SettleInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]
    scene_info: H5SceneInfo


class PartnerPayer(TypedDict):
    """PartnerPayer 请求字段.

    Attributes:
        sp_openid: 付款人在服务商 AppID 下的 OpenID。与 sub_openid 必须且只能选一项，最多 128 个字符。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。与 sp_openid 必须且只能选一项，最多 128 个字符。
    """

    sp_openid: NotRequired[str]
    sub_openid: NotRequired[str]


class PartnerJsapiPrepayParams(TypedDict):
    """PartnerJsapiPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        out_trade_no: 商户订单号，同一服务商号下跨子商户唯一。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        settle_info: 订单结算及分账设置。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        payer: 付款人在对应 AppID 下的用户标识信息。必填。
    """

    description: str
    out_trade_no: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    settle_info: NotRequired[SettleInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]
    payer: PartnerPayer


class PartnerTransactionGetParams(TypedDict):
    """PartnerTransactionGetParams 请求字段.

    Attributes:
        out_trade_no: 下单时提交的商户订单号。与 transaction_id 必须且只能选一项。
        transaction_id: 微信支付生成的原支付订单号，以字符串传递。与 out_trade_no 必须且只能选一项。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_mchid: str


class PartnerTransactionCloseParams(TypedDict):
    """PartnerTransactionCloseParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    out_trade_no: str
    sub_mchid: str


class EcommerceNativePrepayParams(TypedDict):
    """EcommerceNativePrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        sub_mchid: 本次交易的二级商户号。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        out_trade_no: 商户订单号，1 至 32 位，仅限英文字母、数字和 _-*。必填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]
    out_trade_no: str
    settle_info: NotRequired[EcommerceSettleInfo]


class EcommerceJsapiPrepayParams(TypedDict):
    """EcommerceJsapiPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        sub_mchid: 本次交易的二级商户号。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        payer: 付款人在对应 AppID 下的用户标识信息。必填。
        out_trade_no: 商户订单号，1 至 32 位，仅限英文字母、数字和 _-*。必填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]
    payer: PartnerPayer
    out_trade_no: str
    settle_info: NotRequired[EcommerceSettleInfo]


class EcommerceH5PrepayParams(TypedDict):
    """EcommerceH5PrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        sub_mchid: 本次交易的二级商户号。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        scene_info: 交易发生时的场景信息。必填。
        out_trade_no: 商户订单号，1 至 32 位，仅限英文字母、数字和 _-*。必填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    sub_mchid: str
    sub_appid: NotRequired[str]
    scene_info: H5SceneInfo
    out_trade_no: str
    settle_info: NotRequired[EcommerceSettleInfo]


class EcommerceAppPrepayParams(TypedDict):
    """EcommerceAppPrepayParams 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。选填，最多 128 个字符。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        support_fapiao: 是否在支付成功消息和支付详情中展示开票入口。选填。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        detail: 订单商品明细，含小票信息和单品列表。选填，JSON 编码后最多 6144 字节。
        scene_info: 交易发生时的场景信息。选填。
        sub_mchid: 本次交易的二级商户号。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        out_trade_no: 商户订单号，1 至 32 位，仅限英文字母、数字和 _-*。必填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    time_expire: NotRequired[str]
    attach: NotRequired[str]
    notify_url: str
    goods_tag: NotRequired[str]
    support_fapiao: NotRequired[bool]
    amount: OrderAmount
    detail: NotRequired[OrderDetail]
    scene_info: NotRequired[SceneInfo]
    sub_mchid: str
    sub_appid: NotRequired[str]
    out_trade_no: str
    settle_info: NotRequired[EcommerceSettleInfo]


class TransactionGetByOutTradeNoParams(TypedDict):
    """TransactionGetByOutTradeNoParams 请求字段.

    Attributes:
        out_trade_no: 下单时提交的商户订单号。必填。
    """

    out_trade_no: str


class TransactionGetByTransactionIdParams(TypedDict):
    """TransactionGetByTransactionIdParams 请求字段.

    Attributes:
        transaction_id: 微信支付生成的原支付订单号，以字符串传递。必填。
    """

    transaction_id: str


class PartnerTransactionGetByOutTradeNoParams(TypedDict):
    """PartnerTransactionGetByOutTradeNoParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        out_trade_no: 下单时提交的商户订单号。必填。
    """

    sub_mchid: str
    out_trade_no: str


class PartnerTransactionGetByTransactionIdParams(TypedDict):
    """PartnerTransactionGetByTransactionIdParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        transaction_id: 微信支付生成的原支付订单号，以字符串传递。必填。
    """

    sub_mchid: str
    transaction_id: str


for _model in (
    OrderAmount,
    Goods,
    OrderDetail,
    StoreInfo,
    SceneInfo,
    NativePrepayParams,
    JsapiPrepayParams,
    TransactionGetParams,
    TransactionCloseParams,
    PartnerNativePrepayParams,
    H5SceneInfo,
    AppPrepayParams,
    H5PrepayParams,
    PartnerAppPrepayParams,
    PartnerH5PrepayParams,
    PartnerPayer,
    PartnerJsapiPrepayParams,
    PartnerTransactionGetParams,
    PartnerTransactionCloseParams,
    EcommerceNativePrepayParams,
    EcommerceJsapiPrepayParams,
    EcommerceH5PrepayParams,
    EcommerceAppPrepayParams,
    TransactionGetByOutTradeNoParams,
    TransactionGetByTransactionIdParams,
    PartnerTransactionGetByOutTradeNoParams,
    PartnerTransactionGetByTransactionIdParams,
):
    _model.__module__ = f"{__package__}.requests"
