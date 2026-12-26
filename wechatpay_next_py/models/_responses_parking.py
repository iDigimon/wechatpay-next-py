"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class ParkingReminderInfoInterval(Response):
    """ParkingReminderInfoInterval 响应字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。可省略。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。可省略，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。可省略，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。可省略。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。可省略。
        first_duration: 首个收费时段的分钟数。可省略。
        first_amount: 首段停车费，单位为分。可省略。
        interval_duration: 每个计费间隔的分钟数。可省略。
        interval_amount: 每个计费间隔收取的金额，单位为分。可省略。
        interval_max_amount: 间隔时段的收费上限，单位为分。可省略。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。可省略。
        free_period_charging_mode: 免费时段在收费周期内的使用方式。可省略。
        free_period_calculation_mode: 免费时段与计费起点的计算方式。可省略。
        is_green_vehicle_free_parking: 新能源车辆是否免收停车费。可省略。
        first_duration_mode: 首段收费在各时段的适用方式。可省略。
    """

    day_type: Optional[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    vehicle_type: Optional[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ] = None
    plate_type: Optional[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ] = None
    first_duration: Optional[int] = None
    first_amount: Optional[int] = None
    interval_duration: Optional[int] = None
    interval_amount: Optional[int] = None
    interval_max_amount: Optional[int] = None
    max_fee_per_day: Optional[int] = None
    free_period_charging_mode: Optional[
        Literal[
            "FREE_PERIOD_CHARGING_UNKNOWN",
            "FREE_PERIOD_CHARGING_ONCE_PER_ENTRY",
            "FREE_PERIOD_CHARGING_ONCE_PER_24_HOURS",
            "FREE_PERIOD_CHARGING_ONCE_PER_CALENDAR_DAY",
            "FREE_PERIOD_CHARGING_CUMULATIVE_QUOTA_CALCULATION",
        ]
    ] = None
    free_period_calculation_mode: Optional[
        Literal[
            "FREE_PERIOD_CAL_UNKNOWN",
            "FREE_PERIOD_CAL_CONCURRENT_START",
            "FREE_PERIOD_CAL_SEQUENTIAL_START",
        ]
    ] = None
    is_green_vehicle_free_parking: Optional[bool] = None
    first_duration_mode: Optional[
        Literal[
            "FIRST_DURATION_MODE_UNKNOWN",
            "FIRST_DURATION_MODE_ONLY_FIRST_DURATION",
            "FIRST_DURATION_MODE_EVERY_FIRST_DURATION",
        ]
    ] = None


class ParkingReminderInfoSegment(Response):
    """ParkingReminderInfoSegment 响应字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。可省略。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。可省略，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。可省略，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。可省略。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。可省略。
        charge_mode: 当前时长区间按次或按间隔计费的方式。可省略。
        duration_from: 当前区间的起始停车时长，单位为分钟。可省略。
        duration_to: 当前区间的截止停车时长，单位为分钟，0 表示无上限。可省略。
        fixed_amount: 按次收取的固定金额，单位为分。可省略。
        interval_min: 分段计费规则中每个收费间隔的分钟数。可省略。
        interval_amount: 每个计费间隔收取的金额，单位为分。可省略。
        interval_max_amount: 间隔时段的收费上限，单位为分。可省略。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。可省略。
    """

    day_type: Optional[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    vehicle_type: Optional[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ] = None
    plate_type: Optional[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ] = None
    charge_mode: Optional[Literal["UNKNOWN", "INTERVAL", "ONE_TIME"]] = None
    duration_from: Optional[int] = None
    duration_to: Optional[int] = None
    fixed_amount: Optional[int] = None
    interval_min: Optional[int] = None
    interval_amount: Optional[int] = None
    interval_max_amount: Optional[int] = None
    max_fee_per_day: Optional[int] = None


class ParkingReminderInfoPerEntry(Response):
    """ParkingReminderInfoPerEntry 响应字段.

    Attributes:
        day_type: 适用计费规则的日期类别，如工作日或节假日。可省略。
        start_time: 当天计费时段的开始时刻，格式为 HH:MM。可省略，最多 5 个字符。
        end_time: 当天计费时段的结束时刻，格式为 HH:MM。可省略，最多 5 个字符。
        vehicle_type: 计费适用的车辆类型。可省略。
        plate_type: 车辆在停车场的收费类别，如临时车或月租车。可省略。
        amount: 每次停车收取的金额，单位为分。可省略。
        max_fee_per_day: 每个计费日的停车费上限，单位为分。可省略。
    """

    day_type: Optional[
        Literal[
            "DAY_TYPE_UNKNOWN",
            "DAY_TYPE_WEEKDAY",
            "DAY_TYPE_HOLIDAY",
            "DAY_TYPE_ALL_DAY",
        ]
    ] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    vehicle_type: Optional[
        Literal[
            "VEHICLE_TYPE_UNKNOWN",
            "VEHICLE_TYPE_SMALL",
            "VEHICLE_TYPE_LARGE",
            "VEHICLE_TYPE_EXTRA_LARGE",
            "VEHICLE_TYPE_ALL_TYPE",
        ]
    ] = None
    plate_type: Optional[
        Literal[
            "PLATE_TYPE_UNKNOWN",
            "PLATE_TYPE_TEMPORARY",
            "PLATE_TYPE_MONTHLY",
            "PLATE_TYPE_FREE",
            "PLATE_TYPE_PREPAID",
            "PLATE_TYPE_OTHERS",
        ]
    ] = None
    amount: Optional[int] = None
    max_fee_per_day: Optional[int] = None


class ParkingReminderInfoChargingRule(Response):
    """ParkingReminderInfoChargingRule 响应字段.

    Attributes:
        fee_limit_type: 停车费按单次或累计封顶的方式。可省略。
        daily_limit_type: 按自然日或滚动 24 小时计算收费周期的方式。可省略。
        time_rounding_type: 未满一个计费单位时的取整方式。可省略。
        free_entry_duration: 入场后的免费停车分钟数。可省略。
        free_exit_duration: 缴费后可免费离场的分钟数。可省略。
        fixed_interval_rule: 固定时间间隔的收费规则列表。可省略。
        duration_segment_rule: 按停车时长分段收费的规则列表。可省略。
        pre_entry_rule: 停车场按次收费规则列表。可省略。
        holiday_mode: 认定节假日及调休日期的方式。可省略。
        aggregate_limit_mode: 计算累计收费上限的方式。可省略。
        first_charge_time_mode: 首次收费的起算时点规则。可省略。
        rule_type: 停车场采用的计费规则类型。必返。
    """

    fee_limit_type: Optional[
        Literal["FEE_LIMIT_UNKNOWN", "FEE_LIMIT_AGGREGATE", "FEE_LIMIT_SINGLE"]
    ] = None
    daily_limit_type: Optional[
        Literal[
            "DAILY_LIMIT_UNKNOWN", "DAILY_LIMIT_ROLLING_24H", "DAILY_LIMIT_CALENDAR_DAY"
        ]
    ] = None
    time_rounding_type: Optional[
        Literal["TIME_ROUND_UNKNOWN", "TIME_ROUND_DOWN", "TIME_ROUND_UP"]
    ] = None
    free_entry_duration: Optional[int] = None
    free_exit_duration: Optional[int] = None
    fixed_interval_rule: Optional[list[ParkingReminderInfoInterval]] = None
    duration_segment_rule: Optional[list[ParkingReminderInfoSegment]] = None
    pre_entry_rule: Optional[list[ParkingReminderInfoPerEntry]] = None
    holiday_mode: Optional[
        Literal[
            "HOLIDAY_MODE_UNKNOWN",
            "HOLIDAY_MODE_LEGAL_MODY",
            "HOLIDAY_MODE_CALENDAR_MODY",
            "HOLIDAY_MODE_FINANCIAL_MODY",
        ]
    ] = None
    aggregate_limit_mode: Optional[
        Literal[
            "AGGREGATE_LIMIT_MODE_UNKNOWN",
            "AGGREGATE_LIMIT_MODE_NORMAL",
            "AGGREGATE_LIMIT_MODE_MIN",
        ]
    ] = None
    first_charge_time_mode: Optional[
        Literal[
            "FIRST_CHARGE_TIME_MODE_UNKNOWN",
            "FIRST_CHARGE_TIME_MODE_ENTER",
            "FIRST_CHARGE_TIME_MODE_AFTER_FREE",
        ]
    ] = None
    rule_type: Literal[
        "CHARGING_RULE_UNKNOWN",
        "CHARGING_RULE_FIXED_INTERVAL",
        "CHARGING_RULE_SEGMENT",
        "CHARGING_RULE_PER_ENTRY",
    ]


class ParkingReminderInfoLot(Response):
    """ParkingReminderInfoLot 响应字段.

    Attributes:
        parking_lot_name: 停车场对外展示的名称。必返，最多 128 个字符。
        out_parking_lot_id: 商户为停车场分配的唯一编号。必返，最多 64 个字符。
        parking_lot_address: 停车场所在详细地址。必返，最多 256 个字符。
        longitude: 地理位置的经度。必返，最多 16 个字符。
        latitude: 地理位置的纬度。必返，最多 16 个字符。
        parking_lot_type: 停车场所属的场所类别。必返。
        phone_number: 供用户联系的服务电话。必返，最多 20 个字符。
        parking_sign_url: 停车场收费告示牌图片地址。可省略，最多 512 个字符。
        notification_text_list: 停车优惠提示文案列表。可省略，每项最多 128 个字符。
        payment_mini_prog_appid: 商户停车缴费小程序的 AppID。可省略，最多 32 个字符。
        payment_path: 商家支付小程序页面路径。必返，最多 256 个字符。
        parking_order_mini_prog_appid: 商户停车订单小程序的 AppID。可省略，最多 32 个字符。
        parking_order_path: 小程序内查看停车订单的页面路径。可省略，最多 256 个字符。
        charging_rule: 停车场收费时段、计费方式和封顶规则。可省略。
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
    parking_sign_url: Optional[str] = None
    notification_text_list: Optional[list[str]] = None
    payment_mini_prog_appid: Optional[str] = None
    payment_path: str
    parking_order_mini_prog_appid: Optional[str] = None
    parking_order_path: Optional[str] = None
    charging_rule: Optional[ParkingReminderInfoChargingRule] = None


class ParkingReminderReviewField(Response):
    """ParkingReminderReviewField 响应字段.

    Attributes:
        field: 审核意见对应的申请字段。必返，最多 128 个字符。
        comment: 针对该申请字段的审核意见。必返，最多 512 个字符。
    """

    field: str
    comment: str


class ParkingReminderReview(Response):
    """ParkingReminderReview 响应字段.

    Attributes:
        fields: 各申请字段的审核意见。可省略。
        recommendation: 审核方给出的修改建议。必返，最多 512 个字符。
    """

    fields: Optional[list[ParkingReminderReviewField]] = None
    recommendation: str


class ParkingReminderApplication(Response):
    """ParkingReminderApplication 响应字段.

    Attributes:
        parking_lot_audit_no: 停车场进件审核单号。可省略，最多 64 个字符。
        audit_status: 停车场进件审核状态。可省略。
        submit_time: 提交停车场进件申请的 Unix 时间戳，单位为秒。可省略。
        parking_lot: 申请接入的停车场资料。可省略。
        audit_comment: 停车场进件审核意见。可省略。
    """

    parking_lot_audit_no: Optional[str] = None
    audit_status: Optional[
        Literal[
            "AUDIT_STATUS_UNKNOWN",
            "AUDIT_STATUS_PENDING",
            "AUDIT_STATUS_WITHDRAWN",
            "AUDIT_STATUS_APPROVED",
            "AUDIT_STATUS_REJECTED",
        ]
    ] = None
    submit_time: Optional[int] = None
    parking_lot: Optional[ParkingReminderInfoLot] = None
    audit_comment: Optional[ParkingReminderReview] = None


class ParkingReminderCreated(Response):
    """ParkingReminderCreated 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        parking_lot_audit_no: 停车场进件审核单号。必返，最多 64 个字符。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    parking_lot_audit_no: str


class ParkingReminderDetail(Response):
    """ParkingReminderDetail 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        wx_parking_lot_id: 微信支付分配的停车场标识。可省略，最多 64 个字符。
        application: 停车场进件申请详情。必返。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    wx_parking_lot_id: Optional[str] = None
    application: ParkingReminderApplication


class ParkingReminderPage(Response):
    """ParkingReminderPage 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        application_list: 停车场进件申请列表。可省略。
        wx_parking_lot_id: 微信支付分配的停车场标识。可省略，最多 64 个字符。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    application_list: Optional[list[ParkingReminderApplication]] = None
    wx_parking_lot_id: Optional[str] = None


class ParkingReminderAccepted(Response):
    """ParkingReminderAccepted 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
    """

    code: Optional[str] = None
    message: Optional[str] = None


class ParkingReminderEntered(Response):
    """ParkingReminderEntered 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        serial_number: 微信支付生成的停车单号。必返，最多 64 个字符。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    serial_number: str


class ParkingReminderLotDetail(Response):
    """ParkingReminderLotDetail 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        payment_mini_prog_appid: 商户停车缴费小程序的 AppID。可省略，最多 32 个字符。
        payment_mini_prog_path: 停车缴费小程序页面路径。可省略，最多 256 个字符。
        parking_order_mini_prog_appid: 商户停车订单小程序的 AppID。可省略，最多 32 个字符。
        parking_order_mini_prog_path: 查看停车订单的小程序页面路径。可省略，最多 256 个字符。
        reason: 停车场缴费提醒未开通或已下线的原因。可省略，最多 256 个字符。
        wx_parking_lot_id: 微信支付分配的停车场标识。必返，最多 64 个字符。
        out_parking_lot_id: 商户为停车场分配的唯一编号。必返，最多 64 个字符。
        parking_lot_name: 停车场对外展示的名称。必返，最多 128 个字符。
        parking_lot_address: 停车场所在详细地址。必返，最多 256 个字符。
        enabled_state: 停车场缴费提醒功能的启用状态。必返。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    payment_mini_prog_appid: Optional[str] = None
    payment_mini_prog_path: Optional[str] = None
    parking_order_mini_prog_appid: Optional[str] = None
    parking_order_mini_prog_path: Optional[str] = None
    reason: Optional[str] = None
    wx_parking_lot_id: str
    out_parking_lot_id: str
    parking_lot_name: str
    parking_lot_address: str
    enabled_state: Literal[
        "ENABLED_STATE_UNKNOWN",
        "ENABLED_STATE_NOT_ENABLED",
        "ENABLED_STATE_ENABLED",
        "ENABLED_STATE_OFFLINE",
    ]


class ParkingReminderFee(Response):
    """ParkingReminderFee 响应字段.

    Attributes:
        code: 处理结果代码。可省略，最多 32 个字符。
        message: 处理结果说明。可省略，最多 256 个字符。
        pay_state: 款项当前的支付状态。可省略。
        allowed_exit_timestamp: 缴费后允许免费离场的时长，单位为秒。可省略。
        next_raise_price: 下一次跳价后的停车费，单位为分。可省略。
        next_raise_timestamp: 下一次跳价的 Unix 时间戳，单位为秒。可省略。
        payable_amount: 当前应付停车费，单位为分。可省略。
        paid_amount: 已支付的金额，单位为分。可省略。
        total_amount: 本次停车总费用，单位为分。必返。
        parking_timestamp: 本次已停车时长，单位为秒。必返。
        parking_state: 车辆在本次停车中的入场、离场或关单状态。必返。
    """

    code: Optional[str] = None
    message: Optional[str] = None
    pay_state: Optional[
        Literal["PAY_STATUS_UNKNOWN", "PAY_STATUS_UNPAID", "PAY_STATUS_PAID"]
    ] = None
    allowed_exit_timestamp: Optional[int] = None
    next_raise_price: Optional[int] = None
    next_raise_timestamp: Optional[int] = None
    payable_amount: Optional[int] = None
    paid_amount: Optional[int] = None
    total_amount: int
    parking_timestamp: int
    parking_state: Literal[
        "PARKING_STATE_UNKNOWN",
        "PARKING_STATE_ENTERED",
        "PARKING_STATE_EXIT_GATE",
        "PARKING_STATE_EXITED",
        "PARKING_STATE_UNEXPECTED_CLOSE",
    ]


for _model in (
    ParkingReminderInfoInterval,
    ParkingReminderInfoSegment,
    ParkingReminderInfoPerEntry,
    ParkingReminderInfoChargingRule,
    ParkingReminderInfoLot,
    ParkingReminderReviewField,
    ParkingReminderReview,
    ParkingReminderApplication,
    ParkingReminderCreated,
    ParkingReminderDetail,
    ParkingReminderPage,
    ParkingReminderAccepted,
    ParkingReminderEntered,
    ParkingReminderLotDetail,
    ParkingReminderFee,
):
    _model.__module__ = f"{__package__}.responses"
