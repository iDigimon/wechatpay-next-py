"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class MobilePlusSignPlate(TypedDict):
    """MobilePlusSignPlate 请求字段.

    Attributes:
        plate_no: 车牌号，省份简称开头，后接大写字母和号码。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        car_type: CAR 为客车，TRUCK 为货车。必填。
    """

    plate_no: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    car_type: Literal["CAR", "TRUCK"]


class MobilePlusPresignParams(TypedDict):
    """MobilePlusPresignParams 请求字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
        plan_id: 审核通过的签约方案 ID。必填，最多 32 个字符。
        out_contract_code: 商户签约号，最长 64 位，限字母、数字、下划线及短横线。解约后也不能复用。必填，最多 64 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        sign_scene: 当前仅开放小程序签约。选填。
        plate: 本次签约车牌，解约前不能重复签约。必填。
    """

    openid: str
    plan_id: str
    out_contract_code: str
    notify_url: str
    sign_scene: NotRequired[Literal["MINIPROGRAM"]]
    plate: MobilePlusSignPlate


class PartnerMobilePlusPresignParams(TypedDict):
    """PartnerMobilePlusPresignParams 请求字段.

    Attributes:
        plan_id: 审核通过的签约方案 ID。必填，最多 32 个字符。
        out_contract_code: 商户签约号，最长 64 位，限字母、数字、下划线及短横线。解约后也不能复用。必填，最多 64 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        sign_scene: 当前仅开放小程序签约。选填。
        plate: 本次签约车牌，解约前不能重复签约。必填。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
        sub_appid: 子商户已绑定的应用 ID。选填。
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。与 sub_openid 必须且只能选一项，最多 128 个字符。
        sub_openid: 使用子商户用户标识时须同时提供 sub_appid。与 openid 必须且只能选一项，最多 128 个字符。
    """

    plan_id: str
    out_contract_code: str
    notify_url: str
    sign_scene: NotRequired[Literal["MINIPROGRAM"]]
    plate: MobilePlusSignPlate
    sub_mchid: str
    sub_appid: NotRequired[str]
    openid: NotRequired[str]
    sub_openid: NotRequired[str]


class MobilePlusContractGetParams(TypedDict):
    """MobilePlusContractGetParams 请求字段.

    Attributes:
        openid: 须与原签约用户一致，按商户签约号查询也必填。最多 128 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必填，最多 32 个字符。
    """

    openid: str
    contract_no: str


class MobilePlusContractGetByOutContractNoParams(TypedDict):
    """MobilePlusContractGetByOutContractNoParams 请求字段.

    Attributes:
        openid: 须与原签约用户一致，按商户签约号查询也必填。最多 128 个字符。
        plan_id: 审核通过的签约方案 ID。必填，最多 32 个字符。
        out_contract_no: 预签约时提交的 out_contract_code。必填，最多 64 个字符。
    """

    openid: str
    plan_id: str
    out_contract_no: str


class MobilePlusTerminateParams(TypedDict):
    """MobilePlusTerminateParams 请求字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必填，最多 32 个字符。
        terminate_scene: 商户主动解约。选填。
    """

    openid: str
    contract_no: str
    terminate_scene: NotRequired[Literal["MERCHANT_TERMINATE"]]


class PartnerMobilePlusTerminateParams(TypedDict):
    """PartnerMobilePlusTerminateParams 请求字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必填，最多 32 个字符。
        terminate_scene: 商户主动解约。选填。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
    """

    openid: str
    contract_no: str
    terminate_scene: NotRequired[Literal["MERCHANT_TERMINATE"]]
    sub_mchid: str


class MobilePlusTrip(TypedDict):
    """MobilePlusTrip 请求字段.

    Attributes:
        plate_number: 车牌号，不含分隔符。必填，最多 32 个字符。
        plate_color: 车牌颜色，黄绿色为 LIMEGREEN。必填。
        start_time: 入场或入站时间，RFC 3339 格式。使用 25 至 32 位带时区的时间戳。必填。
        end_time: 出场或出站时间，不早于入场或入站时间。使用 25 至 32 位带时区的时间戳。必填。
        channel_type: 高速手机+通道，申请扣费时必须传 MOBILE_PLUS。必填。
        car_type: CAR 为客车，TRUCK 为货车。必填。
        entrance: 高速入口站名。必填，最多 96 个字符。
        exit: 高速出口站名。必填，最多 96 个字符。
        carrying_capacity: 车辆核载人数。选填。
        carrying_range: 核载人数区间，格式为数字-数字。选填，最多 32 个字符。
    """

    plate_number: str
    plate_color: Literal["BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN"]
    start_time: str
    end_time: str
    channel_type: Literal["MOBILE_PLUS"]
    car_type: Literal["CAR", "TRUCK"]
    entrance: str
    exit: str
    carrying_capacity: NotRequired[int]
    carrying_range: NotRequired[str]


class MobilePlusScene(TypedDict):
    """MobilePlusScene 请求字段.

    Attributes:
        mobile_plus_info: 须与已签约的车牌及通行记录一致。必填。
    """

    mobile_plus_info: MobilePlusTrip


class MobilePlusOrderCreateParams(TypedDict):
    """MobilePlusOrderCreateParams 请求字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
        body: 通行费描述。必填，最多 127 个字符。
        detail: 通行费明细。选填，最多 8192 个字符。
        attach: 商户附加数据，请勿携带敏感信息。选填，最多 128 个字符。
        out_trade_no: 同一商户号下唯一，最长 32 位。不得包含尖括号和引号。必填，最多 32 个字符。
        total_fee: 代扣金额，整数分，须大于零。必填。
        currency: 币种，默认人民币 CNY。选填，最多 3 个字符。
        goods_tag: 优惠标记。选填，最多 32 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必填，最多 64 个字符。
        scene_info: 高速通行场景。必填。
        client_ip: 终端 IPv4 或 IPv6 地址。选填。
        device_id: 终端设备 ID。选填，最多 32 个字符。
        outer_id: 商户内部的用户标识。选填，最多 32 个字符。
        version: 接口版本，默认 1.0。选填，最多 32 个字符。
    """

    openid: str
    body: str
    detail: NotRequired[str]
    attach: NotRequired[str]
    out_trade_no: str
    total_fee: int
    currency: NotRequired[str]
    goods_tag: NotRequired[str]
    notify_url: str
    contract_no: str
    scene_info: MobilePlusScene
    client_ip: NotRequired[str]
    device_id: NotRequired[str]
    outer_id: NotRequired[str]
    version: NotRequired[str]


class PartnerMobilePlusOrderCreateParams(TypedDict):
    """PartnerMobilePlusOrderCreateParams 请求字段.

    Attributes:
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
        body: 通行费描述。必填，最多 127 个字符。
        detail: 通行费明细。选填，最多 8192 个字符。
        attach: 商户附加数据，请勿携带敏感信息。选填，最多 128 个字符。
        out_trade_no: 同一商户号下唯一，最长 32 位。不得包含尖括号和引号。必填，最多 32 个字符。
        total_fee: 代扣金额，整数分，须大于零。必填。
        currency: 币种，默认人民币 CNY。选填，最多 3 个字符。
        goods_tag: 优惠标记。选填，最多 32 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        contract_no: 微信侧协议号，对应签约通知的 contract_id。必填，最多 64 个字符。
        scene_info: 高速通行场景。必填。
        client_ip: 终端 IPv4 或 IPv6 地址。选填。
        device_id: 终端设备 ID。选填，最多 32 个字符。
        outer_id: 商户内部的用户标识。选填，最多 32 个字符。
        version: 接口版本，默认 1.0。选填，最多 32 个字符。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
        sub_appid: 子商户已绑定的应用 ID。选填。
    """

    openid: str
    body: str
    detail: NotRequired[str]
    attach: NotRequired[str]
    out_trade_no: str
    total_fee: int
    currency: NotRequired[str]
    goods_tag: NotRequired[str]
    notify_url: str
    contract_no: str
    scene_info: MobilePlusScene
    client_ip: NotRequired[str]
    device_id: NotRequired[str]
    outer_id: NotRequired[str]
    version: NotRequired[str]
    sub_mchid: str
    sub_appid: NotRequired[str]


class MobilePlusOrderGetParams(TypedDict):
    """MobilePlusOrderGetParams 请求字段.

    Attributes:
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必填，最多 32 个字符。
    """

    out_trade_no: str


class PartnerMobilePlusOrderGetParams(TypedDict):
    """PartnerMobilePlusOrderGetParams 请求字段.

    Attributes:
        out_trade_no: 原商户订单号。发生超时应先用原单号查证。必填，最多 32 个字符。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
    """

    out_trade_no: str
    sub_mchid: str


class PartnerMobilePlusPresignByOpenidParams(TypedDict):
    """PartnerMobilePlusPresignByOpenidParams 请求字段.

    Attributes:
        plan_id: 审核通过的签约方案 ID。必填，最多 32 个字符。
        out_contract_code: 商户签约号，最长 64 位，限字母、数字、下划线及短横线。解约后也不能复用。必填，最多 64 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        sign_scene: 当前仅开放小程序签约。选填。
        plate: 本次签约车牌，解约前不能重复签约。必填。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
        sub_appid: 子商户已绑定的应用 ID。选填。
        openid: 用户在对应应用下的 OpenID，请从已核实的服务端会话读取。必填，最多 128 个字符。
    """

    plan_id: str
    out_contract_code: str
    notify_url: str
    sign_scene: NotRequired[Literal["MINIPROGRAM"]]
    plate: MobilePlusSignPlate
    sub_mchid: str
    sub_appid: NotRequired[str]
    openid: str


class PartnerMobilePlusPresignBySubOpenidParams(TypedDict):
    """PartnerMobilePlusPresignBySubOpenidParams 请求字段.

    Attributes:
        plan_id: 审核通过的签约方案 ID。必填，最多 32 个字符。
        out_contract_code: 商户签约号，最长 64 位，限字母、数字、下划线及短横线。解约后也不能复用。必填，最多 64 个字符。
        notify_url: 接收该业务通知的公网 HTTPS 地址，不含查询串。必填，最多 256 个字符。
        sign_scene: 当前仅开放小程序签约。选填。
        plate: 本次签约车牌，解约前不能重复签约。必填。
        sub_mchid: 已授权的子商户号，须与原签约或停车记录一致。必填。
        sub_appid: 子商户已绑定的应用 ID。选填。
        sub_openid: 使用子商户用户标识时须同时提供 sub_appid。必填，最多 128 个字符。
    """

    plan_id: str
    out_contract_code: str
    notify_url: str
    sign_scene: NotRequired[Literal["MINIPROGRAM"]]
    plate: MobilePlusSignPlate
    sub_mchid: str
    sub_appid: NotRequired[str]
    sub_openid: str


for _model in (
    MobilePlusSignPlate,
    MobilePlusPresignParams,
    PartnerMobilePlusPresignParams,
    MobilePlusContractGetParams,
    MobilePlusContractGetByOutContractNoParams,
    MobilePlusTerminateParams,
    PartnerMobilePlusTerminateParams,
    MobilePlusTrip,
    MobilePlusScene,
    MobilePlusOrderCreateParams,
    PartnerMobilePlusOrderCreateParams,
    MobilePlusOrderGetParams,
    PartnerMobilePlusOrderGetParams,
    PartnerMobilePlusPresignByOpenidParams,
    PartnerMobilePlusPresignBySubOpenidParams,
):
    _model.__module__ = f"{__package__}.requests"
