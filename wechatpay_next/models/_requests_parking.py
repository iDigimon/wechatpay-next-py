"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class ParkingReminderInterval(TypedDict):
    """ParkingReminderInterval 请求字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。选填。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。选填，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。选填，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。选填。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。选填。
        first_duration: 首个收费时段的分钟数。选填。
        first_amount: 首段停车费，单位为分。选填。
        interval_duration: 每个计费间隔的分钟数。选填。
        interval_amount: 每个计费间隔收取的金额，单位为分。选填。
        interval_max_amount: 间隔时段的收费上限，单位为分。选填。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。选填。
        free_period_charging_mode: 免费时段在收费周期内的使用方式。选填。
        free_period_calculation_mode: 免费时段与计费起点的计算方式。选填。
        is_green_vehicle_free_parking: 新能源车辆是否免收停车费。选填。
        first_duration_mode: 首段收费在各时段的适用方式。选填。
    """

    day_type: NotRequired[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    vehicle_type: NotRequired[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ]
    plate_type: NotRequired[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ]
    first_duration: NotRequired[int]
    first_amount: NotRequired[int]
    interval_duration: NotRequired[int]
    interval_amount: NotRequired[int]
    interval_max_amount: NotRequired[int]
    max_fee_per_day: NotRequired[int]
    free_period_charging_mode: NotRequired[
        Literal[
            "FREE_PERIOD_CHARGING_UNKNOWN",
            "FREE_PERIOD_CHARGING_ONCE_PER_ENTRY",
            "FREE_PERIOD_CHARGING_ONCE_PER_24_HOURS",
            "FREE_PERIOD_CHARGING_ONCE_PER_CALENDAR_DAY",
            "FREE_PERIOD_CHARGING_CUMULATIVE_QUOTA_CALCULATION",
        ]
    ]
    free_period_calculation_mode: NotRequired[
        Literal[
            "FREE_PERIOD_CAL_UNKNOWN",
            "FREE_PERIOD_CAL_CONCURRENT_START",
            "FREE_PERIOD_CAL_SEQUENTIAL_START",
        ]
    ]
    is_green_vehicle_free_parking: NotRequired[bool]
    first_duration_mode: NotRequired[
        Literal[
            "FIRST_DURATION_MODE_UNKNOWN",
            "FIRST_DURATION_MODE_ONLY_FIRST_DURATION",
            "FIRST_DURATION_MODE_EVERY_FIRST_DURATION",
        ]
    ]


class ParkingReminderSegment(TypedDict):
    """ParkingReminderSegment 请求字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。选填。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。选填，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。选填，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。选填。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。选填。
        charge_mode: 当前时长区间按次或按间隔计费的方式。选填。
        duration_from: 当前区间的起始停车时长，单位为分钟。选填。
        duration_to: 当前区间的截止停车时长，单位为分钟，0 表示无上限。选填。
        fixed_amount: 按次收取的固定金额，单位为分。选填。
        interval_min: 分段计费规则中每个收费间隔的分钟数。选填。
        interval_amount: 每个计费间隔收取的金额，单位为分。选填。
        interval_max_amount: 间隔时段的收费上限，单位为分。选填。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。选填。
    """

    day_type: NotRequired[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    vehicle_type: NotRequired[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ]
    plate_type: NotRequired[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ]
    charge_mode: NotRequired[Literal["UNKNOWN", "INTERVAL", "ONE_TIME"]]
    duration_from: NotRequired[int]
    duration_to: NotRequired[int]
    fixed_amount: NotRequired[int]
    interval_min: NotRequired[int]
    interval_amount: NotRequired[int]
    interval_max_amount: NotRequired[int]
    max_fee_per_day: NotRequired[int]


class ParkingReminderPerEntry(TypedDict):
    """ParkingReminderPerEntry 请求字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。选填。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。选填，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。选填，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。选填。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。选填。
        amount: 每次停车收取的金额，单位为分。选填。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。选填。
    """

    day_type: NotRequired[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    vehicle_type: NotRequired[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ]
    plate_type: NotRequired[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ]
    amount: NotRequired[int]
    max_fee_per_day: NotRequired[int]


class ParkingReminderChargingRule(TypedDict):
    """ParkingReminderChargingRule 请求字段.

    Attributes:
        fee_limit_type: 停车费按单次或累计封顶的方式。选填。
        daily_limit_type: 按自然日或滚动 24 小时计算收费周期的方式。选填。
        time_rounding_type: 未满一个计费单位时的取整方式。选填。
        free_entry_duration: 入场后的免费停车分钟数。选填。
        free_exit_duration: 缴费后可免费离场的分钟数。选填。
        fixed_interval_rule: 固定时间间隔的收费规则列表。选填。
        duration_segment_rule: 按停车时长分段收费的规则列表。选填。
        pre_entry_rule: 按次计费。参数名遵循接口中的 pre_entry_rule。选填。
        holiday_mode: 认定节假日及调休日期的方式。选填。
        aggregate_limit_mode: 计算累计收费上限的方式。选填。
        first_charge_time_mode: 首次收费的起算时点规则。选填。
        rule_type: 停车场采用的计费规则类型。必填。
    """

    fee_limit_type: NotRequired[
        Literal["FEE_LIMIT_UNKNOWN", "FEE_LIMIT_AGGREGATE", "FEE_LIMIT_SINGLE"]
    ]
    daily_limit_type: NotRequired[
        Literal[
            "DAILY_LIMIT_UNKNOWN", "DAILY_LIMIT_ROLLING_24H", "DAILY_LIMIT_CALENDAR_DAY"
        ]
    ]
    time_rounding_type: NotRequired[
        Literal["TIME_ROUND_UNKNOWN", "TIME_ROUND_DOWN", "TIME_ROUND_UP"]
    ]
    free_entry_duration: NotRequired[int]
    free_exit_duration: NotRequired[int]
    fixed_interval_rule: NotRequired[list[ParkingReminderInterval]]
    duration_segment_rule: NotRequired[list[ParkingReminderSegment]]
    pre_entry_rule: NotRequired[list[ParkingReminderPerEntry]]
    holiday_mode: NotRequired[
        Literal[
            "HOLIDAY_MODE_UNKNOWN",
            "HOLIDAY_MODE_LEGAL_MODY",
            "HOLIDAY_MODE_CALENDAR_MODY",
            "HOLIDAY_MODE_FINANCIAL_MODY",
        ]
    ]
    aggregate_limit_mode: NotRequired[
        Literal[
            "AGGREGATE_LIMIT_MODE_UNKNOWN",
            "AGGREGATE_LIMIT_MODE_NORMAL",
            "AGGREGATE_LIMIT_MODE_MIN",
        ]
    ]
    first_charge_time_mode: NotRequired[
        Literal[
            "FIRST_CHARGE_TIME_MODE_UNKNOWN",
            "FIRST_CHARGE_TIME_MODE_ENTER",
            "FIRST_CHARGE_TIME_MODE_AFTER_FREE",
        ]
    ]
    rule_type: Literal[
        "CHARGING_RULE_UNKNOWN",
        "CHARGING_RULE_FIXED_INTERVAL",
        "CHARGING_RULE_SEGMENT",
        "CHARGING_RULE_PER_ENTRY",
    ]


class ParkingReminderLot(TypedDict):
    """ParkingReminderLot 请求字段.

    Attributes:
        parking_lot_name: 停车场对外展示的名称。必填，最多 128 个字符。
        out_parking_lot_id: 商户侧唯一停车场编号，仅支持字母、数字、下划线和连字符。必填，最多 64 个字符。
        parking_lot_address: 停车场所在详细地址。必填，最多 256 个字符。
        longitude: 地理位置的经度。必填，最多 16 个字符。
        latitude: 地理位置的纬度。必填，最多 16 个字符。
        parking_lot_type: 停车场所属的场所类别。必填。
        phone_number: 供用户联系的服务电话。必填，最多 20 个字符。
        parking_sign_url: 停车场收费告示牌图片地址。选填，最多 512 个字符。
        notification_text_list: 停车优惠提示文案列表。选填，每项最多 128 个字符。
        payment_mini_prog_appid: 商户停车缴费小程序的 AppID。选填，最多 32 个字符。
        payment_path: 商家支付小程序路径。必填，最多 256 个字符。
        parking_order_mini_prog_appid: 商户停车订单小程序的 AppID。选填，最多 32 个字符。
        parking_order_path: 小程序内查看停车订单的页面路径。选填，最多 256 个字符。
        charging_rule: 停车场收费时段、计费方式和封顶规则。选填。
    """

    parking_lot_name: str
    out_parking_lot_id: str
    parking_lot_address: str
    longitude: str
    latitude: str
    parking_lot_type: Literal[
        "PARKING_LOT_TYPE_UNKNOWN",
        "PARKING_LOT_TYPE_BUSINESS_DISTRICT",
        "PARKING_LOT_TYPE_OFFICE_BUILDING",
        "PARKING_LOT_TYPE_TRANSPORTATION_HUB",
        "PARKING_LOT_TYPE_RESIDENTIAL_AREA",
        "PARKING_LOT_TYPE_PARK_AREA",
        "PARKING_LOT_TYPE_OTHER_PUBLIC_FACILITY",
    ]
    phone_number: str
    parking_sign_url: NotRequired[str]
    notification_text_list: NotRequired[list[str]]
    payment_mini_prog_appid: NotRequired[str]
    payment_path: str
    parking_order_mini_prog_appid: NotRequired[str]
    parking_order_path: NotRequired[str]
    charging_rule: NotRequired[ParkingReminderChargingRule]


class ParkingReminderFeeItem(TypedDict):
    """ParkingReminderFeeItem 请求字段.

    Attributes:
        fee_type: 本项停车缴费的费用类别。必填。
        amount: 此项停车费用的金额，单位为分。必填。
    """

    fee_type: Literal[
        "EXT_PARKING_PAYMENT_FEE_TYPE_UNKNOWN",
        "EXT_PARKING_PAYMENT_FEE_TYPE_MONTHLY",
        "EXT_PARKING_PAYMENT_FEE_TYPE_QUARTERLY",
        "EXT_PARKING_PAYMENT_FEE_TYPE_MEMBER",
    ]
    amount: int


class ParkingReminderCreateParams(TypedDict):
    """ParkingReminderCreateParams 请求字段.

    Attributes:
        parking_lot: 申请接入的停车场资料。必填。
    """

    parking_lot: ParkingReminderLot


class ParkingReminderGetParams(TypedDict):
    """ParkingReminderGetParams 请求字段.

    Attributes:
        parking_lot_audit_no: 停车场进件审核单号。必填，最多 64 个字符。
        out_parking_lot_id: 商户为停车场分配的唯一编号。必填，最多 64 个字符。
    """

    parking_lot_audit_no: str
    out_parking_lot_id: str


class ParkingReminderListParams(TypedDict):
    """ParkingReminderListParams 请求字段.

    Attributes:
        out_parking_lot_id: 商户为停车场分配的唯一编号。必填，最多 64 个字符。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页最多返回的记录数。选填。
    """

    out_parking_lot_id: str
    offset: NotRequired[int]
    limit: NotRequired[int]


class ParkingReminderWithdrawParams(TypedDict):
    """ParkingReminderWithdrawParams 请求字段.

    Attributes:
        parking_lot_audit_no: 停车场进件审核单号。必填，最多 64 个字符。
        out_parking_lot_id: 商户为停车场分配的唯一编号。必填，最多 64 个字符。
    """

    parking_lot_audit_no: str
    out_parking_lot_id: str


class ParkingReminderEntryParams(TypedDict):
    """ParkingReminderEntryParams 请求字段.

    Attributes:
        out_serial_number: 商户停车单号，同一次停车的入场、缴费和离场使用同一编号。必填，最多 64 个字符。
        parking_id: 微信支付分配的停车场标识。必填，最多 64 个字符。
        plate_number: 停车车辆的车牌号码。必填，最多 16 个字符。
        enter_timestamp: 车辆入场时间，秒级 Unix 时间戳。必填。
        plate_color: 车牌颜色类别。必填。
        car_type: 车辆在该停车场的身份类别，如临时车或月租车。必填。
        vehicle_type: 计费适用的车辆类型。必填。
        entrance_number: 车辆入场通道编号。选填，最多 128 个字符。
        entrance_name: 车辆入场通道名称。选填，最多 64 个字符。
        discount_template_id: 本次停车可用的优惠信息模板编号列表。选填。
    """

    out_serial_number: str
    parking_id: str
    plate_number: str
    enter_timestamp: int
    plate_color: Literal[
        "PLATE_COLOR_UNKNOWN",
        "PLATE_COLOR_BLUE",
        "PLATE_COLOR_YELLOW",
        "PLATE_COLOR_BLACK",
        "PLATE_COLOR_WHITE",
        "PLATE_COLOR_GREEN",
        "PLATE_COLOR_YELLOW_GREEN",
        "PLATE_COLOR_AGRICULTURAL_YELLOW",
        "PLATE_COLOR_OTHER",
    ]
    car_type: Literal[
        "PLATE_TYPE_UNKNOWN",
        "PLATE_TYPE_TEMPORARY",
        "PLATE_TYPE_MONTHLY",
        "PLATE_TYPE_FREE",
        "PLATE_TYPE_PREPAID",
        "PLATE_TYPE_OTHERS",
    ]
    vehicle_type: Literal[
        "VEHICLE_TYPE_UNKNOWN",
        "VEHICLE_TYPE_SMALL",
        "VEHICLE_TYPE_LARGE",
        "VEHICLE_TYPE_EXTRA_LARGE",
    ]
    entrance_number: NotRequired[str]
    entrance_name: NotRequired[str]
    discount_template_id: NotRequired[list[int]]


class ParkingReminderExitParams(TypedDict):
    """ParkingReminderExitParams 请求字段.

    Attributes:
        out_serial_number: 商户停车单号，同一次停车的入场、缴费和离场使用同一编号。必填，最多 64 个字符。
        exit_timestamp: 车辆离场时间，秒级 Unix 时间戳。必填。
        plate_number: 停车车辆的车牌号码。必填，最多 16 个字符。
        plate_color: 车牌颜色类别。必填。
        parking_id: 微信支付分配的停车场标识。必填，最多 64 个字符。
        pay_state: 款项当前的支付状态。选填。
        pay_type: 停车费的支付方式。选填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。选填，最多 64 个字符。
        total_amount: 本次停车总费用，单位为分。选填。
        paid_amount: 已支付的金额，单位为分。选填。
        openid: 通过微信支付停车费的付款人 OpenID。选填，最多 128 个字符。
        pay_channel: 用户完成缴费的渠道。选填。
        pay_time: 缴费完成时间，秒级 Unix 时间戳。选填。
        token: 微信支付随缴费入口下发的防伪凭证，原样回传且勿记录。选填，最多 256 个字符。
        wx_trade_no: 微信支付分配的交易单号。选填，最多 64 个字符。
    """

    out_serial_number: str
    exit_timestamp: int
    plate_number: str
    plate_color: Literal[
        "PLATE_COLOR_UNKNOWN",
        "PLATE_COLOR_BLUE",
        "PLATE_COLOR_YELLOW",
        "PLATE_COLOR_BLACK",
        "PLATE_COLOR_WHITE",
        "PLATE_COLOR_GREEN",
        "PLATE_COLOR_YELLOW_GREEN",
        "PLATE_COLOR_AGRICULTURAL_YELLOW",
        "PLATE_COLOR_OTHER",
    ]
    parking_id: str
    pay_state: NotRequired[
        Literal["PAY_STATUS_UNKNOWN", "PAY_STATUS_UNPAID", "PAY_STATUS_PAID"]
    ]
    pay_type: NotRequired[Literal["PAY_TYPE_WXPAY"]]
    out_trade_no: NotRequired[str]
    total_amount: NotRequired[int]
    paid_amount: NotRequired[int]
    openid: NotRequired[str]
    pay_channel: NotRequired[
        Literal[
            "PAY_CHANNEL_UNKNOWN",
            "PAY_CHANNEL_WECHAT_PAY_NOTIF",
            "PAY_CHANNEL_SCAN_QRCODE",
            "PAY_CHANNEL_OFFICIAL_ACCOUNT",
            "PAY_CHANNEL_MCH_MINI_PROG",
            "PAY_CHANNEL_OTHERS",
        ]
    ]
    pay_time: NotRequired[int]
    token: NotRequired[str]
    wx_trade_no: NotRequired[str]


class ParkingReminderPaymentParams(TypedDict):
    """ParkingReminderPaymentParams 请求字段.

    Attributes:
        out_serial_number: 商户停车单号，同一次停车的入场、缴费和离场使用同一编号。必填，最多 64 个字符。
        plate_number: 停车车辆的车牌号码。必填，最多 16 个字符。
        parking_id: 微信支付分配的停车场标识。必填，最多 64 个字符。
        parking_state: 车辆在本次停车中的入场、离场或关单状态。必填。
        pay_type: 停车费的支付方式。必填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。选填。
        total_amount: 本次停车总费用，单位为分。必填。
        paid_amount: 已支付的金额，单位为分。必填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。选填，最多 64 个字符。
        pay_channel: 用户完成缴费的渠道。选填。
        pay_time: 缴费完成时间，秒级 Unix 时间戳。选填。
        token: 微信支付随缴费入口下发的防伪凭证，原样回传且勿记录。选填，最多 256 个字符。
        wx_trade_no: 微信支付分配的交易单号。选填，最多 64 个字符。
        openid: 通过微信支付停车费的付款人 OpenID。必填，最多 128 个字符。
    """

    out_serial_number: str
    plate_number: str
    parking_id: str
    parking_state: Literal[
        "PARKING_STATUS_UNKNOWN", "PARKING_STATUS_PARKING", "PARKING_STATUS_NOT_PARKING"
    ]
    pay_type: Literal["PAY_TYPE_WXPAY"]
    sub_mchid: NotRequired[str]
    total_amount: int
    paid_amount: int
    out_trade_no: NotRequired[str]
    pay_channel: NotRequired[
        Literal[
            "PAY_CHANNEL_UNKNOWN",
            "PAY_CHANNEL_WECHAT_PAY_NOTIF",
            "PAY_CHANNEL_SCAN_QRCODE",
            "PAY_CHANNEL_OFFICIAL_ACCOUNT",
            "PAY_CHANNEL_MCH_MINI_PROG",
            "PAY_CHANNEL_OTHERS",
        ]
    ]
    pay_time: NotRequired[int]
    token: NotRequired[str]
    wx_trade_no: NotRequired[str]
    openid: str


class ParkingReminderExtPaymentParams(TypedDict):
    """ParkingReminderExtPaymentParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填，最多 64 个字符。
        fee_items: 本次缴费包含的费用明细。必填。
        pay_time: 缴费完成时间，秒级 Unix 时间戳。必填。
        wx_parking_lot_id: 微信支付分配的停车场标识。选填，最多 64 个字符。
        wx_trade_no: 微信支付分配的交易单号。选填，最多 64 个字符。
    """

    out_trade_no: str
    fee_items: list[ParkingReminderFeeItem]
    pay_time: int
    wx_parking_lot_id: NotRequired[str]
    wx_trade_no: NotRequired[str]


class ParkingReminderLotGetParams(TypedDict):
    """ParkingReminderLotGetParams 请求字段.

    Attributes:
        out_parking_lot_id: 商户为停车场分配的唯一编号。选填，最多 64 个字符。
        wx_parking_lot_id: 微信支付分配的停车场标识。选填，最多 64 个字符。
    """

    out_parking_lot_id: NotRequired[str]
    wx_parking_lot_id: NotRequired[str]


class ParkingReminderFeeParams(TypedDict):
    """ParkingReminderFeeParams 请求字段.

    Attributes:
        out_serial_number: 商户停车单号，同一次停车的入场、缴费和离场使用同一编号。必填，最多 64 个字符。
        plate_number: 停车车辆的车牌号码。选填，最多 16 个字符。
        out_parking_id: 主动查费使用进件时的商户停车场 ID，字段名保留历史写法。选填，最多 64 个字符。
    """

    out_serial_number: str
    plate_number: NotRequired[str]
    out_parking_id: NotRequired[str]


for _model in (
    ParkingReminderInterval,
    ParkingReminderSegment,
    ParkingReminderPerEntry,
    ParkingReminderChargingRule,
    ParkingReminderLot,
    ParkingReminderFeeItem,
    ParkingReminderCreateParams,
    ParkingReminderGetParams,
    ParkingReminderListParams,
    ParkingReminderWithdrawParams,
    ParkingReminderEntryParams,
    ParkingReminderExitParams,
    ParkingReminderPaymentParams,
    ParkingReminderExtPaymentParams,
    ParkingReminderLotGetParams,
    ParkingReminderFeeParams,
):
    _model.__module__ = f"{__package__}.requests"
