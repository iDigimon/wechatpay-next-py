"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class MobilePlusPresignToken(Response):
    """MobilePlusPresignToken 响应字段.

    Attributes:
        pre_sign_token: 预签约码，两小时内用于拉起微信官方签约小程序，不要记录到日志。必返，最多 64 个字符。
    """

    pre_sign_token: str


class MobilePlusPlateDetail(Response):
    """MobilePlusPlateDetail 响应字段.

    Attributes:
        plate_no: 车牌号，省份简称开头，后接大写字母和号码。必返，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必返。
        car_type: CAR 为客车，TRUCK 为货车。必返。
    """

    plate_no: str
    plate_color: Literal[
        "UNKNOWN", "BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"
    ]
    car_type: Literal["UNKNOWN", "CAR", "TRUCK"]


class MobilePlusContract(Response):
    """MobilePlusContract 响应字段.

    Attributes:
        contract_no: 微信侧协议号，对应签约通知的 contract_id。可省略，最多 32 个字符。
        appid: 直连或服务商应用 ID。可省略。
        openid: 须与原签约用户一致，按商户签约号查询也必填。必返，最多 128 个字符。
        plan_id: 审核通过的签约方案 ID。必返，最多 32 个字符。
        contract_state: 签约状态，已解约为终态。必返。
        create_time: 创建时间，RFC 3339 格式。可省略。
        out_contract_no: 预签约时提交的 out_contract_code。必返，最多 64 个字符。
        cancel_time: 解约时间，RFC 3339 格式。可省略。
        plate: 本次签约车牌，解约前不能重复签约。可省略。
        plate_bind_time: 车牌绑定时间，RFC 3339 格式。必返。
    """

    contract_no: Optional[str] = None
    appid: Optional[str] = None
    openid: str
    plan_id: str
    contract_state: Literal["UNKNOWN", "NOT_SIGNED", "SIGNED", "TERMINATED"]
    create_time: Optional[str] = None
    out_contract_no: str
    cancel_time: Optional[str] = None
    plate: Optional[MobilePlusPlateDetail] = None
    plate_bind_time: str


class PartnerMobilePlusContract(Response):
    """PartnerMobilePlusContract 响应字段.

    Attributes:
        contract_no: 微信侧协议号，对应签约通知的 contract_id。可省略，最多 32 个字符。
        appid: 直连或服务商应用 ID。可省略。
        openid: 须与原签约用户一致，按商户签约号查询也必填。必返，最多 128 个字符。
        plan_id: 审核通过的签约方案 ID。必返，最多 32 个字符。
        contract_state: 签约状态，已解约为终态。必返。
        create_time: 创建时间，RFC 3339 格式。可省略。
        out_contract_no: 预签约时提交的 out_contract_code。必返，最多 64 个字符。
        cancel_time: 解约时间，RFC 3339 格式。可省略。
        plate: 本次签约车牌，解约前不能重复签约。可省略。
        plate_bind_time: 车牌绑定时间，RFC 3339 格式。必返。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。可省略。
        sub_appid: 子商户已绑定的应用 ID。可省略。
        sub_openid: 子商户应用下的用户标识。可省略，最多 128 个字符。
    """

    contract_no: Optional[str] = None
    appid: Optional[str] = None
    openid: str
    plan_id: str
    contract_state: Literal["UNKNOWN", "NOT_SIGNED", "SIGNED", "TERMINATED"]
    create_time: Optional[str] = None
    out_contract_no: str
    cancel_time: Optional[str] = None
    plate: Optional[MobilePlusPlateDetail] = None
    plate_bind_time: str
    sub_mchid: Optional[str] = None
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None


class MobilePlusTermination(Response):
    """MobilePlusTermination 响应字段.

    Attributes:
        error_message: 有在途单时可能提示解约中，先查协议，切勿循环重试。可省略。
    """

    error_message: Optional[str] = None


class MobilePlusOrderAcceptance(Response):
    """MobilePlusOrderAcceptance 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。可省略。
    """

    appid: Optional[str] = None


class PartnerMobilePlusOrderAcceptance(Response):
    """PartnerMobilePlusOrderAcceptance 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。可省略。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。可省略。
        sub_appid: 子商户已绑定的应用 ID。可省略。
    """

    appid: Optional[str] = None
    sub_mchid: Optional[str] = None
    sub_appid: Optional[str] = None


class MobilePlusTripDetail(Response):
    """MobilePlusTripDetail 响应字段.

    Attributes:
        plate_number: 车牌号，不含分隔符。必返，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必返。
        start_time: 入场或入站时间，RFC 3339 格式。必返。
        end_time: 出场或出站时间，不早于入场或入站时间。必返。
        car_type: CAR 为客车，TRUCK 为货车。必返。
        entrance: 高速入口站名。必返，最多 96 个字符。
        exit: 高速出口站名。必返，最多 96 个字符。
        carrying_capacity: 车辆核载人数。可省略。
        carrying_range: 核载人数区间，格式为数字-数字。可省略，最多 32 个字符。
        channel_type: 高速手机+通道，申请扣费时必须传 MOBILE_PLUS。可省略。
    """

    plate_number: str
    plate_color: Literal[
        "UNKNOWN", "BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"
    ]
    start_time: str
    end_time: str
    car_type: Literal["UNKNOWN", "CAR", "TRUCK"]
    entrance: str
    exit: str
    carrying_capacity: Optional[int] = None
    carrying_range: Optional[str] = None
    channel_type: Optional[Literal["UNKNOWN", "MOBILE_PLUS"]] = None


class MobilePlusSceneDetail(Response):
    """MobilePlusSceneDetail 响应字段.

    Attributes:
        mobile_plus_info: 须与已签约的车牌及通行记录一致。必返。
    """

    mobile_plus_info: MobilePlusTripDetail


class MobilePlusPayer(Response):
    """MobilePlusPayer 响应字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必返，最多 128 个字符。
    """

    openid: str


class MobilePlusAmount(Response):
    """MobilePlusAmount 响应字段.

    Attributes:
        total: 订单总金额，正整数分。必返。
        currency: 币种，默认人民币 CNY。可省略，最多 3 个字符。
    """

    total: int
    currency: Optional[str] = None


class MobilePlusOrder(Response):
    """MobilePlusOrder 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。可省略。
        mchid: 签名商户号。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必返，最多 64 个字符。
        body: 通行费描述。可省略，最多 127 个字符。
        detail: 通行费明细。可省略，最多 8192 个字符。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_type: 代扣交易。必返。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_desc: 交易状态说明。可省略，最多 256 个字符。
        bank_type: 付款银行。可省略，最多 32 个字符。
        success_time: 支付完成时间。可省略。
        payer: 实际付款用户。可省略。
        amount: 交易金额，单位为分。必返。
        device_id: 终端设备 ID。可省略，最多 32 个字符。
        outer_id: 商户内部的用户标识。可省略，最多 32 个字符。
        scene_info: 高速通行场景。必返。
    """

    appid: Optional[str] = None
    mchid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    contract_no: str
    body: Optional[str] = None
    detail: Optional[str] = None
    attach: Optional[str] = None
    trade_type: Literal["PAP"]
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND", "CLOSED"]
    trade_state_desc: Optional[str] = None
    bank_type: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[MobilePlusPayer] = None
    amount: MobilePlusAmount
    device_id: Optional[str] = None
    outer_id: Optional[str] = None
    scene_info: MobilePlusSceneDetail


class PartnerMobilePlusOrder(Response):
    """PartnerMobilePlusOrder 响应字段.

    Attributes:
        appid: 直连或服务商应用 ID。可省略。
        mchid: 签名商户号。必返。
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必返，最多 32 个字符。
        transaction_id: 微信支付订单号，入账前须核对原单和金额。可省略，最多 32 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必返，最多 64 个字符。
        body: 通行费描述。可省略，最多 127 个字符。
        detail: 通行费明细。可省略，最多 8192 个字符。
        attach: 商户附加数据，请勿携带敏感信息。可省略，最多 128 个字符。
        trade_type: 代扣交易。必返。
        trade_state: ACCEPTED 仅表示受理，支付结果以通知或查单核实。必返。
        trade_state_desc: 交易状态说明。可省略，最多 256 个字符。
        bank_type: 付款银行。可省略，最多 32 个字符。
        success_time: 支付完成时间。可省略。
        payer: 实际付款用户。可省略。
        amount: 交易金额，单位为分。必返。
        device_id: 终端设备 ID。可省略，最多 32 个字符。
        outer_id: 商户内部的用户标识。可省略，最多 32 个字符。
        scene_info: 高速通行场景。必返。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。可省略。
        sub_appid: 子商户已绑定的应用 ID。可省略。
    """

    appid: Optional[str] = None
    mchid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    contract_no: str
    body: Optional[str] = None
    detail: Optional[str] = None
    attach: Optional[str] = None
    trade_type: Literal["PAP"]
    trade_state: Literal["SUCCESS", "ACCEPTED", "PAY_FAIL", "REFUND", "CLOSED"]
    trade_state_desc: Optional[str] = None
    bank_type: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[MobilePlusPayer] = None
    amount: MobilePlusAmount
    device_id: Optional[str] = None
    outer_id: Optional[str] = None
    scene_info: MobilePlusSceneDetail
    sub_mchid: Optional[str] = None
    sub_appid: Optional[str] = None


for _model in (
    MobilePlusPresignToken,
    MobilePlusPlateDetail,
    MobilePlusContract,
    PartnerMobilePlusContract,
    MobilePlusTermination,
    MobilePlusOrderAcceptance,
    PartnerMobilePlusOrderAcceptance,
    MobilePlusTripDetail,
    MobilePlusSceneDetail,
    MobilePlusPayer,
    MobilePlusAmount,
    MobilePlusOrder,
    PartnerMobilePlusOrder,
):
    _model.__module__ = f"{__package__}.responses"
