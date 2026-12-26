"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class BusinessCircleNotifyPointsParams(TypedDict):
    """BusinessCircleNotifyPointsParams 请求字段.

    Attributes:
        transaction_id: 微信支付订单号。普通积分取自已验签的商圈支付通知，统收积分取自商圈统收商户号下的已支付订单。必填，最多 64 个字符。
        appid: 顾客授权积分时使用的小程序 AppID。微信支付积分必填，统收积分如指定此值还须传 openid。最多 128 个字符。
        openid: 顾客在对应 AppID 下的 OpenID。选填，最多 64 个字符。
        earn_points: 是否获得积分。未获得时须说明原因。必填。
        increased_points: 此笔交易新增的积分值，未获得积分时传 0。必填。
        points_update_time: 商圈系统更新会员积分的时间，使用 RFC 3339 格式。必填。
        no_points_remarks: 未获得积分的原因，earn_points 为 false 时必填。最多 128 个字符。
        total_points: 当前顾客积分总额。选填。
        shop_name: 交易所在门店名称，统收积分必填。最多 128 个字符。
        point_type: 默认 WECHATPAY_POINTS。统收订单用 UNIFIED_MCH_POINTS，须同时填写 shop_name。选填。
        shop_number: 门店在商圈系统中的编号。选填，最多 128 个字符。
    """

    transaction_id: str
    appid: NotRequired[str]
    openid: NotRequired[str]
    earn_points: bool
    increased_points: int
    points_update_time: str
    no_points_remarks: NotRequired[str]
    total_points: NotRequired[int]
    shop_name: NotRequired[str]
    point_type: NotRequired[Literal["WECHATPAY_POINTS", "UNIFIED_MCH_POINTS"]]
    shop_number: NotRequired[str]


class BusinessCircleGetAuthorizationParams(TypedDict):
    """BusinessCircleGetAuthorizationParams 请求字段.

    Attributes:
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 64 个字符。
        appid: 顾客授权积分时使用的小程序 AppID。必填，最多 128 个字符。
    """

    openid: str
    appid: str


class BusinessCircleGetPointsStatusParams(TypedDict):
    """BusinessCircleGetPointsStatusParams 请求字段.

    Attributes:
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 128 个字符。
        brandid: 已绑定下单 AppID 的商圈品牌 ID。必填。
        appid: 已经绑定该品牌的下单 AppID。必填，最多 128 个字符。
    """

    openid: str
    brandid: int
    appid: str


class BusinessCircleSyncParkingParams(TypedDict):
    """BusinessCircleSyncParkingParams 请求字段.

    Attributes:
        brandid: 已绑定下单 AppID 的商圈品牌 ID。必填。
        appid: 已经绑定该品牌的下单 AppID。必填。
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 64 个字符。
        plate_number: 车牌首字为省份简称，其余为汉字、数字或大写字母。请勿记录原值。必填，最多 32 个字符。
        state: IN 表示入场，OUT 表示离场。必填。
        time: 在场状态更新时间，使用 RFC 3339 格式，不能晚于当前时间。必填。
    """

    brandid: int
    appid: str
    openid: str
    plate_number: str
    state: Literal["IN", "OUT"]
    time: str


class PartnerBusinessCircleNotifyPointsParams(TypedDict):
    """PartnerBusinessCircleNotifyPointsParams 请求字段.

    Attributes:
        transaction_id: 微信支付订单号。普通积分取自已验签的商圈支付通知，统收积分取自商圈统收商户号下的已支付订单。必填，最多 64 个字符。
        appid: 顾客授权积分时使用的小程序 AppID。微信支付积分必填，统收积分如指定此值还须传 openid。最多 128 个字符。
        openid: 顾客在对应 AppID 下的 OpenID。选填，最多 64 个字符。
        earn_points: 是否获得积分。未获得时须说明原因。必填。
        increased_points: 此笔交易新增的积分值，未获得积分时传 0。必填。
        points_update_time: 商圈系统更新会员积分的时间，使用 RFC 3339 格式。必填。
        no_points_remarks: 未获得积分的原因，earn_points 为 false 时必填。最多 128 个字符。
        total_points: 当前顾客积分总额。选填。
        shop_name: 交易所在门店名称，统收积分必填。最多 128 个字符。
        point_type: 默认 WECHATPAY_POINTS。统收订单用 UNIFIED_MCH_POINTS，须同时填写 shop_name。选填。
        shop_number: 门店在商圈系统中的编号。选填，最多 128 个字符。
        sub_mchid: 服务商代办的商圈商户号。待积分查询和停车状态同步需使用品牌主商户号。必填。
    """

    transaction_id: str
    appid: NotRequired[str]
    openid: NotRequired[str]
    earn_points: bool
    increased_points: int
    points_update_time: str
    no_points_remarks: NotRequired[str]
    total_points: NotRequired[int]
    shop_name: NotRequired[str]
    point_type: NotRequired[Literal["WECHATPAY_POINTS", "UNIFIED_MCH_POINTS"]]
    shop_number: NotRequired[str]
    sub_mchid: str


class PartnerBusinessCircleGetAuthorizationParams(TypedDict):
    """PartnerBusinessCircleGetAuthorizationParams 请求字段.

    Attributes:
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 64 个字符。
        appid: 顾客授权积分时使用的小程序 AppID。必填，最多 128 个字符。
        sub_mchid: 服务商代办的商圈商户号。待积分查询和停车状态同步需使用品牌主商户号。必填。
    """

    openid: str
    appid: str
    sub_mchid: str


class PartnerBusinessCircleGetPointsStatusParams(TypedDict):
    """PartnerBusinessCircleGetPointsStatusParams 请求字段.

    Attributes:
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 128 个字符。
        brandid: 已绑定下单 AppID 的商圈品牌 ID。必填。
        appid: 已经绑定该品牌的下单 AppID。必填，最多 128 个字符。
        sub_mchid: 服务商代办的商圈商户号。待积分查询和停车状态同步需使用品牌主商户号。必填。
    """

    openid: str
    brandid: int
    appid: str
    sub_mchid: str


class PartnerBusinessCircleSyncParkingParams(TypedDict):
    """PartnerBusinessCircleSyncParkingParams 请求字段.

    Attributes:
        brandid: 已绑定下单 AppID 的商圈品牌 ID。必填。
        appid: 已经绑定该品牌的下单 AppID。必填。
        openid: 顾客在对应 AppID 下的 OpenID。必填，最多 64 个字符。
        plate_number: 车牌首字为省份简称，其余为汉字、数字或大写字母。请勿记录原值。必填，最多 32 个字符。
        state: IN 表示入场，OUT 表示离场。必填。
        time: 在场状态更新时间，使用 RFC 3339 格式，不能晚于当前时间。必填。
        sub_mchid: 服务商代办的商圈商户号。待积分查询和停车状态同步需使用品牌主商户号。必填。
    """

    brandid: int
    appid: str
    openid: str
    plate_number: str
    state: Literal["IN", "OUT"]
    time: str
    sub_mchid: str


for _model in (
    BusinessCircleNotifyPointsParams,
    BusinessCircleGetAuthorizationParams,
    BusinessCircleGetPointsStatusParams,
    BusinessCircleSyncParkingParams,
    PartnerBusinessCircleNotifyPointsParams,
    PartnerBusinessCircleGetAuthorizationParams,
    PartnerBusinessCircleGetPointsStatusParams,
    PartnerBusinessCircleSyncParkingParams,
):
    _model.__module__ = f"{__package__}.requests"
