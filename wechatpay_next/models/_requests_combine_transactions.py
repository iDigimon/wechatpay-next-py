"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import NotRequired, TypedDict

from ._requests_shared import (
    CombineAmount,
    EcommerceSettleInfo,
    H5Info,
    Payer,
    SettleInfo,
)


class CombineScene(TypedDict):
    """CombineScene 请求字段.

    Attributes:
        device_id: 商户侧终端设备标识。选填，最多 16 个字符。
        payer_client_ip: 付款人使用设备的客户端 IP 地址。必填。
    """

    device_id: NotRequired[str]
    payer_client_ip: str


class CombineH5Scene(TypedDict):
    """CombineH5Scene 请求字段.

    Attributes:
        device_id: 商户侧终端设备标识。必填，最多 32 个字符。
        payer_client_ip: 付款人使用设备的客户端 IP 地址。必填。
        h5_info: H5 支付的场景信息，需同时提供客户端 IP。选填。
    """

    device_id: str
    payer_client_ip: str
    h5_info: NotRequired[H5Info]


class CombineSubOrder(TypedDict):
    """CombineSubOrder 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。必填，最多 128 个字符。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        settle_info: 订单结算及分账设置。选填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        mchid: 商品单参与商户号，须绑定合单发起方的 AppID。必填。
    """

    out_trade_no: str
    description: str
    attach: str
    amount: CombineAmount
    settle_info: NotRequired[SettleInfo]
    goods_tag: NotRequired[str]
    mchid: str


class PartnerCombineSubOrder(TypedDict):
    """PartnerCombineSubOrder 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。必填，最多 128 个字符。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        settle_info: 订单结算及分账设置。选填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        sub_mchid: 商品单的特约商户号。SDK 将服务商号注入商品单 mchid。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
    """

    out_trade_no: str
    description: str
    attach: str
    amount: CombineAmount
    settle_info: NotRequired[SettleInfo]
    goods_tag: NotRequired[str]
    sub_mchid: str
    sub_appid: NotRequired[str]


class PartnerCombinePayer(TypedDict):
    """PartnerCombinePayer 请求字段.

    Attributes:
        openid: 付款人在下单 AppID 下的 OpenID。与 sub_openid 必须且只能选一项，最多 128 个字符。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。与 openid 必须且只能选一项，最多 128 个字符。
    """

    openid: NotRequired[str]
    sub_openid: NotRequired[str]


class CombineTransactionGetParams(TypedDict):
    """CombineTransactionGetParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
    """

    combine_out_trade_no: str


class CombineCloseOrder(TypedDict):
    """CombineCloseOrder 请求字段.

    Attributes:
        mchid: 原商品单所属的商户号。必填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    mchid: str
    out_trade_no: str


class PartnerCombineCloseOrder(TypedDict):
    """PartnerCombineCloseOrder 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    sub_mchid: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class CombineTransactionCloseParams(TypedDict):
    """CombineTransactionCloseParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
    """

    combine_out_trade_no: str
    sub_orders: list[CombineCloseOrder]


class PartnerCombineTransactionCloseParams(TypedDict):
    """PartnerCombineTransactionCloseParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
    """

    combine_out_trade_no: str
    sub_orders: list[PartnerCombineCloseOrder]


class CombineNativePrepayParams(TypedDict):
    """CombineNativePrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
    """

    combine_out_trade_no: str
    sub_orders: list[CombineSubOrder]
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]


class CombineAppPrepayParams(TypedDict):
    """CombineAppPrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
    """

    combine_out_trade_no: str
    sub_orders: list[CombineSubOrder]
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]


class CombineH5PrepayParams(TypedDict):
    """CombineH5PrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
    """

    combine_out_trade_no: str
    sub_orders: list[CombineSubOrder]
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineH5Scene]


class CombineJsapiPrepayParams(TypedDict):
    """CombineJsapiPrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        combine_payer_info: 合单付款人的用户标识信息。必填。
    """

    combine_out_trade_no: str
    sub_orders: list[CombineSubOrder]
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    combine_payer_info: Payer


class PartnerCombineNativePrepayParams(TypedDict):
    """PartnerCombineNativePrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
    """

    combine_out_trade_no: str
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    sub_orders: list[PartnerCombineSubOrder]


class PartnerCombineAppPrepayParams(TypedDict):
    """PartnerCombineAppPrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
    """

    combine_out_trade_no: str
    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    sub_orders: list[PartnerCombineSubOrder]


class PartnerCombineH5PrepayParams(TypedDict):
    """PartnerCombineH5PrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        scene_info: 交易发生时的场景信息。选填。
    """

    combine_out_trade_no: str
    notify_url: str
    time_expire: NotRequired[str]
    sub_orders: list[PartnerCombineSubOrder]
    scene_info: NotRequired[CombineH5Scene]


class PartnerCombineJsapiPrepayParams(TypedDict):
    """PartnerCombineJsapiPrepayParams 请求字段.

    Attributes:
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必填。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        combine_payer_info: openid 和 sub_openid 二选一。使用 sub_openid 时恰好一笔商品单须指定 sub_appid。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 255 个字符。
    """

    combine_out_trade_no: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    sub_orders: list[PartnerCombineSubOrder]
    combine_payer_info: PartnerCombinePayer
    notify_url: NotRequired[str]


class EcommerceCombineSubOrder(TypedDict):
    """EcommerceCombineSubOrder 请求字段.

    Attributes:
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。必填，最多 128 个字符。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        sub_mchid: 平台二级商户号。商品单的 mchid 由平台配置注入。必填。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。
        out_trade_no: 商品单商户订单号，2 至 32 位，仅限英文字母、数字和 _-|*。必填。
        settle_info: 订单结算及分账设置。选填。
    """

    description: str
    attach: str
    amount: CombineAmount
    goods_tag: NotRequired[str]
    sub_mchid: str
    sub_appid: NotRequired[str]
    out_trade_no: str
    settle_info: NotRequired[EcommerceSettleInfo]


class EcommerceCombineNativePrepayParams(TypedDict):
    """EcommerceCombineNativePrepayParams 请求字段.

    Attributes:
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        combine_out_trade_no: 合单总订单号，2 至 32 位，仅限英文字母、数字和 _-|*。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
    """

    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    combine_out_trade_no: str
    sub_orders: list[EcommerceCombineSubOrder]


class EcommerceCombineJsapiPrepayParams(TypedDict):
    """EcommerceCombineJsapiPrepayParams 请求字段.

    Attributes:
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        combine_payer_info: 合单付款人的用户标识信息。必填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 255 个字符。
        combine_out_trade_no: 合单总订单号，2 至 32 位，仅限英文字母、数字和 _-|*。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        time_start: 支付生效时间（RFC 3339），须早于 time_expire。选填。
    """

    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    combine_payer_info: PartnerCombinePayer
    notify_url: NotRequired[str]
    combine_out_trade_no: str
    sub_orders: list[EcommerceCombineSubOrder]
    time_start: NotRequired[str]


class EcommerceCombineH5PrepayParams(TypedDict):
    """EcommerceCombineH5PrepayParams 请求字段.

    Attributes:
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        combine_out_trade_no: 合单总订单号，2 至 32 位，仅限英文字母、数字和 _-|*。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        time_start: 支付生效时间（RFC 3339），须早于 time_expire。选填。
    """

    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineH5Scene]
    combine_out_trade_no: str
    sub_orders: list[EcommerceCombineSubOrder]
    time_start: NotRequired[str]


class EcommerceCombineAppPrepayParams(TypedDict):
    """EcommerceCombineAppPrepayParams 请求字段.

    Attributes:
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。必填，最多 255 个字符。
        time_expire: 支付截止时间，包含秒与时区，如 2030-10-10T12:45:00+08:00。选填。
        scene_info: 交易发生时的场景信息。选填。
        combine_out_trade_no: APP 合单总订单号，1 至 32 位，仅限英文字母、数字和 _-*。必填。
        sub_orders: 下单时普通商户提供 2 至 10 笔商品单，服务商提供 1 至 50 笔。关单须提交全部原商品单。必填。
        time_start: 支付生效时间（RFC 3339），须早于 time_expire。选填。
    """

    notify_url: str
    time_expire: NotRequired[str]
    scene_info: NotRequired[CombineScene]
    combine_out_trade_no: str
    sub_orders: list[EcommerceCombineSubOrder]
    time_start: NotRequired[str]


for _model in (
    CombineScene,
    CombineH5Scene,
    CombineSubOrder,
    PartnerCombineSubOrder,
    PartnerCombinePayer,
    CombineTransactionGetParams,
    CombineCloseOrder,
    PartnerCombineCloseOrder,
    CombineTransactionCloseParams,
    PartnerCombineTransactionCloseParams,
    CombineNativePrepayParams,
    CombineAppPrepayParams,
    CombineH5PrepayParams,
    CombineJsapiPrepayParams,
    PartnerCombineNativePrepayParams,
    PartnerCombineAppPrepayParams,
    PartnerCombineH5PrepayParams,
    PartnerCombineJsapiPrepayParams,
    EcommerceCombineSubOrder,
    EcommerceCombineNativePrepayParams,
    EcommerceCombineJsapiPrepayParams,
    EcommerceCombineH5PrepayParams,
    EcommerceCombineAppPrepayParams,
):
    _model.__module__ = f"{__package__}.requests"
