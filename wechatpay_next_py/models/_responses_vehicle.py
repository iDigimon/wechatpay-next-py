"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class ParkingEntry(Response):
    """ParkingEntry 响应字段.

    Attributes:
        id: 微信分配的停车入场 ID，离场扣费时作为 parking_id。必返，最多 32 个字符。
        out_parking_no: 同一商户下唯一的入场编号，重试时须沿用原编号和完整原参数。必返，最多 64 个字符。
        plate_number: 车牌号，不含分隔符。必返，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必返。
        start_time: 入场或入站时间，RFC 3339 格式。必返。
        parking_name: 停车场名称。必返，最多 128 个字符。
        free_duration: 免费停车时长，秒。必返。
        state: 本次入场的车牌服务状态。必返。
        block_reason: 停车服务不可用的原因，仅在 BLOCKED 时使用。可省略。
    """

    id: str
    out_parking_no: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    parking_name: str
    free_duration: int
    state: Literal["NORMAL", "BLOCKED"]
    block_reason: Optional[
        Literal["PAUSE", "OVERDUE", "OUT_SERVICE", "EVALUATION_FAILED"]
    ] = None


class ParkingService(Response):
    """ParkingService 响应字段.

    Attributes:
        plate_number: 车牌号，不含分隔符。必返，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必返。
        service_open_time: 停车服务开通时间。可省略。
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必返，最多 32 个字符。
        service_state: OUT_SERVICE 时可引导开通，返回后须再次查询确认。必返。
    """

    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    service_open_time: Optional[str] = None
    openid: str
    service_state: Literal["NORMAL", "PAUSE", "OUT_SERVICE"]


class ParkingInfo(Response):
    """ParkingInfo 响应字段.

    Attributes:
        parking_id: 本次入场返回的微信入场 ID，不能使用 out_parking_no。必返，最多 32 个字符。
        plate_number: 车牌号，不含分隔符。必返，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必返。
        start_time: 入场或入站时间，RFC 3339 格式。必返。
        end_time: 出场或出站时间，不早于入场或入站时间。必返。
        parking_name: 停车场名称。必返，最多 32 个字符。
        charging_duration: 计费时长，秒。必返。
        device_id: 终端设备 ID。必返，最多 32 个字符。
    """

    parking_id: str
    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    end_time: str
    parking_name: str
    charging_duration: int
    device_id: str


class ParkingPayer(Response):
    """ParkingPayer 响应字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必返，最多 32 个字符。
    """

    openid: str


class PartnerParkingPayer(Response):
    """PartnerParkingPayer 响应字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必返，最多 32 个字符。
        sub_openid: 子商户应用下的用户标识。可省略，最多 32 个字符。
    """

    openid: str
    sub_openid: Optional[str] = None


class ParkingAmount(Response):
    """ParkingAmount 响应字段.

    Attributes:
        total: 订单总金额，正整数分。必返。
        currency: 停车仅支持人民币 CNY。可省略。
        payer_total: 用户实付金额，单位为分。可省略。
        discount_total: 折扣金额，单位为分。可省略。
    """

    total: int
    currency: Optional[Literal["CNY"]] = None
    payer_total: Optional[int] = None
    discount_total: Optional[int] = None


class ParkingAcceptanceAmount(Response):
    """ParkingAcceptanceAmount 响应字段.

    Attributes:
        total: 订单总金额，正整数分。必返。
        payer_total: 用户实付金额，单位为分。可省略。
        discount_total: 折扣金额，单位为分。可省略。
        currency: 停车仅支持人民币 CNY。必返。
    """

    total: int
    payer_total: Optional[int] = None
    discount_total: Optional[int] = None
    currency: Literal["CNY"]


class ParkingPromotion(Response):
    """ParkingPromotion 响应字段.

    Attributes:
        coupon_id: 优惠券 ID。必返，最多 32 个字符。
        name: 优惠名称。可省略，最多 128 个字符。
        scope: 全场或单品优惠。可省略。
        type: 充值或免充值代金券。可省略。
        stock_id: 活动批次 ID。可省略，最多 32 个字符。
        amount: 本张优惠券抵扣的停车费，单位为分。必返。
        wechatpay_contribute: 微信出资，单位为分。可省略。
        merchant_contribute: 商户出资，单位为分。可省略。
        other_contribute: 其他出资，单位为分。可省略。
        currency: 停车仅支持人民币 CNY。可省略。
    """

    coupon_id: str
    name: Optional[str] = None
    scope: Optional[Literal["GLOBAL", "SINGLE"]] = None
    type: Optional[Literal["CASH", "NOCASH"]] = None
    stock_id: Optional[str] = None
    amount: int
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None


class ParkingOrder(Response):
    """ParkingOrder 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。必返。
        sp_mchid: 停车接口使用此字段表示直连商户号或服务商号。必返。
        description: 账单中的停车服务描述。必返，最多 128 个字符。
        create_time: 创建时间，RFC 3339 格式。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_description: 交易状态说明。可省略，最多 256 个字符。
        success_time: 支付完成时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 16 个字符。
        user_repaid: 仅当 trade_state 为 SUCCESS 且 bank_type 为 BPA 时判断，Y 已还，N 未还。可省略。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_scene: 停车扣费固定为 PARKING。必返。
        parking_info: 扣费申请须提交本次停车入场及离场信息。可省略。
        payer: 实际付款用户。必返。
        amount: 交易金额，单位为分。必返。
        promotion_detail: 优惠明细。可省略。
    """

    appid: str
    sp_mchid: str
    description: str
    create_time: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    attach: Optional[str] = None
    trade_scene: Literal["PARKING"]
    parking_info: Optional[ParkingInfo] = None
    payer: ParkingPayer
    amount: ParkingAmount
    promotion_detail: Optional[list[ParkingPromotion]] = None


class PartnerParkingOrder(Response):
    """PartnerParkingOrder 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。必返。
        sp_mchid: 停车接口使用此字段表示直连商户号或服务商号。必返。
        description: 账单中的停车服务描述。必返，最多 128 个字符。
        create_time: 创建时间，RFC 3339 格式。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_description: 交易状态说明。可省略，最多 256 个字符。
        success_time: 支付完成时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 16 个字符。
        user_repaid: 仅当 trade_state 为 SUCCESS 且 bank_type 为 BPA 时判断，Y 已还，N 未还。可省略。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_scene: 停车扣费固定为 PARKING。必返。
        parking_info: 扣费申请须提交本次停车入场及离场信息。可省略。
        amount: 交易金额，单位为分。必返。
        promotion_detail: 优惠明细。可省略。
        sub_appid: 子商户已绑定的应用 ID。可省略。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必返。
        payer: 实际付款用户。必返。
    """

    appid: str
    sp_mchid: str
    description: str
    create_time: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    attach: Optional[str] = None
    trade_scene: Literal["PARKING"]
    parking_info: Optional[ParkingInfo] = None
    amount: ParkingAmount
    promotion_detail: Optional[list[ParkingPromotion]] = None
    sub_appid: Optional[str] = None
    sub_mchid: str
    payer: PartnerParkingPayer


class ParkingOrderAcceptance(Response):
    """ParkingOrderAcceptance 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。必返。
        sp_mchid: 停车接口使用此字段表示直连商户号或服务商号。必返。
        description: 账单中的停车服务描述。必返，最多 128 个字符。
        create_time: 创建时间，RFC 3339 格式。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_description: 交易状态说明。可省略，最多 256 个字符。
        success_time: 支付完成时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 16 个字符。
        user_repaid: 仅当 trade_state 为 SUCCESS 且 bank_type 为 BPA 时判断，Y 已还，N 未还。可省略。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_scene: 停车扣费固定为 PARKING。必返。
        parking_info: 扣费申请须提交本次停车入场及离场信息。可省略。
        payer: 实际付款用户。必返。
        promotion_detail: 优惠明细。可省略。
        amount: 交易金额，单位为分。必返。
    """

    appid: str
    sp_mchid: str
    description: str
    create_time: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    attach: Optional[str] = None
    trade_scene: Literal["PARKING"]
    parking_info: Optional[ParkingInfo] = None
    payer: ParkingPayer
    promotion_detail: Optional[list[ParkingPromotion]] = None
    amount: ParkingAcceptanceAmount


class PartnerParkingOrderAcceptance(Response):
    """PartnerParkingOrderAcceptance 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。必返。
        sp_mchid: 停车接口使用此字段表示直连商户号或服务商号。必返。
        description: 账单中的停车服务描述。必返，最多 128 个字符。
        create_time: 创建时间，RFC 3339 格式。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_description: 交易状态说明。可省略，最多 256 个字符。
        success_time: 支付完成时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 16 个字符。
        user_repaid: 仅当 trade_state 为 SUCCESS 且 bank_type 为 BPA 时判断，Y 已还，N 未还。可省略。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_scene: 停车扣费固定为 PARKING。必返。
        parking_info: 扣费申请须提交本次停车入场及离场信息。可省略。
        promotion_detail: 优惠明细。可省略。
        sub_appid: 子商户已绑定的应用 ID。可省略。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必返。
        payer: 实际付款用户。必返。
        amount: 交易金额，单位为分。必返。
    """

    appid: str
    sp_mchid: str
    description: str
    create_time: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    attach: Optional[str] = None
    trade_scene: Literal["PARKING"]
    parking_info: Optional[ParkingInfo] = None
    promotion_detail: Optional[list[ParkingPromotion]] = None
    sub_appid: Optional[str] = None
    sub_mchid: str
    payer: PartnerParkingPayer
    amount: ParkingAcceptanceAmount


for _model in (
    ParkingEntry,
    ParkingService,
    ParkingInfo,
    ParkingPayer,
    PartnerParkingPayer,
    ParkingAmount,
    ParkingAcceptanceAmount,
    ParkingPromotion,
    ParkingOrder,
    PartnerParkingOrder,
    ParkingOrderAcceptance,
    PartnerParkingOrderAcceptance,
):
    _model.__module__ = f"{__package__}.responses"
