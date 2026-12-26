"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class ParkingEntryCreateParams(TypedDict):
    """ParkingEntryCreateParams 请求字段.

    Attributes:
        out_parking_no: 同一商户下唯一的入场编号，重试时须沿用原编号和完整原参数。必填，最多 64 个字符。
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        start_time: 入场或入站时间，RFC 3339 格式。必填。
        parking_name: 停车场名称。必填，最多 128 个字符。
        free_duration: 免费停车时长，秒。必填。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
    """

    out_parking_no: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    parking_name: str
    free_duration: int
    notify_url: str


class PartnerParkingEntryCreateParams(TypedDict):
    """PartnerParkingEntryCreateParams 请求字段.

    Attributes:
        out_parking_no: 同一商户下唯一的入场编号，重试时须沿用原编号和完整原参数。必填，最多 64 个字符。
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        start_time: 入场或入站时间，RFC 3339 格式。必填。
        parking_name: 停车场名称。必填，最多 128 个字符。
        free_duration: 免费停车时长，秒。必填。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
    """

    out_parking_no: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    parking_name: str
    free_duration: int
    notify_url: str
    sub_mchid: str


class ParkingServiceFindParams(TypedDict):
    """ParkingServiceFindParams 请求字段.

    Attributes:
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 32 个字符。
    """

    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    openid: str


class PartnerParkingServiceFindParams(TypedDict):
    """PartnerParkingServiceFindParams 请求字段.

    Attributes:
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 32 个字符。
    """

    sub_mchid: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    openid: str


class ParkingOrderGetParams(TypedDict):
    """ParkingOrderGetParams 请求字段.

    Attributes:
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必填，最多 32 个字符。
    """

    out_trade_no: str


class PartnerParkingOrderGetParams(TypedDict):
    """PartnerParkingOrderGetParams 请求字段.

    Attributes:
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必填，最多 32 个字符。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
    """

    out_trade_no: str
    sub_mchid: str


class ParkingChargeAmount(TypedDict):
    """ParkingChargeAmount 请求字段.

    Attributes:
        total: 订单总金额，正整数分。必填。
        currency: 停车仅支持人民币 CNY。选填。
    """

    total: int
    currency: NotRequired[Literal["CNY"]]


class ParkingChargeInfo(TypedDict):
    """ParkingChargeInfo 请求字段.

    Attributes:
        parking_id: 本次入场返回的微信入场 ID，不能使用 out_parking_no。必填，最多 32 个字符。
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        start_time: 入场或入站时间，RFC 3339 格式。必填。
        end_time: 出场或出站时间，不早于入场或入站时间。必填。
        parking_name: 停车场名称。必填，最多 32 个字符。
        charging_duration: 计费时长，秒。必填。
        device_id: 终端设备 ID。必填，最多 32 个字符。
    """

    parking_id: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    end_time: str
    parking_name: str
    charging_duration: int
    device_id: str


class ParkingOrderCreateParams(TypedDict):
    """ParkingOrderCreateParams 请求字段.

    Attributes:
        description: 账单中的停车服务描述。必填，最多 128 个字符。
        attach: 商户附加数据，请勿携带敏感信息。选填，最多 128 个字符。
        out_trade_no: 同一商户号下唯一，最长 32 位。限字母、数字、下划线、短横线和星号。必填，最多 32 个字符。
        trade_scene: 停车扣费固定为 PARKING。必填。
        goods_tag: 优惠标记。选填，最多 32 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        profit_sharing: Y 需要分账，N 不分账，默认不分账。选填。
        amount: 交易金额，单位为分。必填。
        parking_info: 扣费申请须提交本次停车入场及离场信息。必填。
    """

    description: str
    attach: NotRequired[str]
    out_trade_no: str
    trade_scene: Literal["PARKING"]
    goods_tag: NotRequired[str]
    notify_url: str
    profit_sharing: NotRequired[Literal["Y", "N"]]
    amount: ParkingChargeAmount
    parking_info: ParkingChargeInfo


class PartnerParkingOrderCreateParams(TypedDict):
    """PartnerParkingOrderCreateParams 请求字段.

    Attributes:
        description: 账单中的停车服务描述。必填，最多 128 个字符。
        attach: 商户附加数据，请勿携带敏感信息。选填，最多 128 个字符。
        out_trade_no: 同一商户号下唯一，最长 32 位。限字母、数字、下划线、短横线和星号。必填，最多 32 个字符。
        trade_scene: 停车扣费固定为 PARKING。必填。
        goods_tag: 优惠标记。选填，最多 32 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        profit_sharing: Y 需要分账，N 不分账，默认不分账。选填。
        amount: 交易金额，单位为分。必填。
        parking_info: 扣费申请须提交本次停车入场及离场信息。必填。
        sub_appid: 子商户已绑定的应用 ID。选填。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
    """

    description: str
    attach: NotRequired[str]
    out_trade_no: str
    trade_scene: Literal["PARKING"]
    goods_tag: NotRequired[str]
    notify_url: str
    profit_sharing: NotRequired[Literal["Y", "N"]]
    amount: ParkingChargeAmount
    parking_info: ParkingChargeInfo
    sub_appid: NotRequired[str]
    sub_mchid: str


for _model in (
    ParkingEntryCreateParams,
    PartnerParkingEntryCreateParams,
    ParkingServiceFindParams,
    PartnerParkingServiceFindParams,
    ParkingOrderGetParams,
    PartnerParkingOrderGetParams,
    ParkingChargeAmount,
    ParkingChargeInfo,
    ParkingOrderCreateParams,
    PartnerParkingOrderCreateParams,
):
    _model.__module__ = f"{__package__}.requests"
