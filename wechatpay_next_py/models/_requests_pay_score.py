"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class PayScoreOrderPayment(TypedDict):
    """PayScoreOrderPayment 请求字段.

    Attributes:
        name: 支付分订单的后付费项目名称。必填，最多 20 个字符。
        amount: 项目合计金额，单位为分。无需再乘以 count。选填。
        description: 支付分后付费项目的计费说明。选填，最多 30 个字符。
        count: 支付分订单中该后付费项目的数量。选填。
    """

    name: str
    amount: NotRequired[int]
    description: NotRequired[str]
    count: NotRequired[int]


class PayScoreOrderDiscount(TypedDict):
    """PayScoreOrderDiscount 请求字段.

    Attributes:
        name: 支付分订单的优惠项目名称。必填，最多 20 个字符。
        description: 支付分订单的优惠项目说明。必填，最多 30 个字符。
        count: 该优惠项目的数量。选填。
    """

    name: str
    description: str
    count: NotRequired[int]


class PayScoreOrderTimeRange(TypedDict):
    """PayScoreOrderTimeRange 请求字段.

    Attributes:
        start_time: yyyyMMdd 或 yyyyMMddHHmmss。创单可用 OnAccept 表示确认时开始。必填，最多 14 个字符。
        end_time: 按天可与开始日相同，按秒必须更晚。OnAccept 配合精确到秒的结束时间。最多 14 个字符。
        start_time_remark: 对服务开始时间的补充说明。选填，最多 20 个字符。
        end_time_remark: 对服务结束时间的补充说明。选填，最多 20 个字符。
    """

    start_time: str
    end_time: NotRequired[str]
    start_time_remark: NotRequired[str]
    end_time_remark: NotRequired[str]


class PayScoreOrderLocation(TypedDict):
    """PayScoreOrderLocation 请求字段.

    Attributes:
        start_location: 服务开始地点。选填，最多 20 个字符。
        end_location: 服务结束地点。选填，最多 20 个字符。
    """

    start_location: NotRequired[str]
    end_location: NotRequired[str]


class PayScoreOrderRisk(TypedDict):
    """PayScoreOrderRisk 请求字段.

    Attributes:
        name: 先享用 ESTIMATE_ORDER_COST。先免按场景使用押金、预付款或保证金。必填。
        amount: 风险金额，单位为分，不得超过服务 ID 上限。必填。
        description: 支付分服务风险金额的用途说明。选填，最多 30 个字符。
    """

    name: Literal["DEPOSIT", "ADVANCE", "CASH_DEPOSIT", "ESTIMATE_ORDER_COST"]
    amount: int
    description: NotRequired[str]


class PayScoreOrderDevice(TypedDict):
    """PayScoreOrderDevice 请求字段.

    Attributes:
        start_device_id: 开始服务的设备标识。选填，最多 50 个字符。
        end_device_id: 结束服务的设备标识。选填，最多 50 个字符。
        materiel_no: 服务关联的物料编号。选填，最多 100 个字符。
    """

    start_device_id: NotRequired[str]
    end_device_id: NotRequired[str]
    materiel_no: NotRequired[str]


class PayScoreOrderCreateParams(TypedDict):
    """PayScoreOrderCreateParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必填。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。选填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        time_range: 东八区服务时段，同一时段使用相同时间精度。必填。
        location: 服务起止地点信息。选填。
        risk_fund: 支付分服务订单的风险金额及类型。必填。
        attach: 商户数据包，创单前自行 URL 编码。选填，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。必填，最多 255 个字符。
        need_user_confirm: 固定为 true，可省略。选填。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    out_order_no: str
    service_id: str
    service_introduction: str
    post_payments: NotRequired[list[PayScoreOrderPayment]]
    post_discounts: NotRequired[list[PayScoreOrderDiscount]]
    time_range: PayScoreOrderTimeRange
    location: NotRequired[PayScoreOrderLocation]
    risk_fund: PayScoreOrderRisk
    attach: NotRequired[str]
    notify_url: str
    need_user_confirm: NotRequired[Literal[True]]
    device: NotRequired[PayScoreOrderDevice]


class PayScoreOrderGetParams(TypedDict):
    """PayScoreOrderGetParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。与 query_id 必须且只能选一项。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        query_id: 支付分确认页返回的查单 ID，侧滑或点左上角返回时可能缺失。与 out_order_no 必须且只能选一项，最多 512 个字符。
    """

    out_order_no: NotRequired[str]
    service_id: str
    query_id: NotRequired[str]


class PayScoreOrderCancelParams(TypedDict):
    """PayScoreOrderCancelParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        reason: 取消支付分订单的原因，将展示在用户收到的通知中。必填，最多 50 个字符。
    """

    out_order_no: str
    service_id: NotRequired[str]
    reason: str


class PayScoreOrderFinalDiscount(TypedDict):
    """PayScoreOrderFinalDiscount 请求字段.

    Attributes:
        name: 支付分订单的优惠项目名称。必填，最多 20 个字符。
        description: 支付分订单的优惠项目说明。必填，最多 30 个字符。
        amount: 完结订单时该优惠项目的减免总额，单位为分。选填。
        count: 该优惠项目的数量。选填。
    """

    name: str
    description: str
    amount: NotRequired[int]
    count: NotRequired[int]


class PayScoreOrderActualTimeRange(TypedDict):
    """PayScoreOrderActualTimeRange 请求字段.

    Attributes:
        start_time: yyyyMMdd 或 yyyyMMddHHmmss。完结时填写实际开始时间。选填，最多 14 个字符。
        end_time: 按天可与开始日相同，按秒必须更晚。OnAccept 配合精确到秒的结束时间。最多 14 个字符。
        start_time_remark: 对服务开始时间的补充说明。选填，最多 20 个字符。
        end_time_remark: 对服务结束时间的补充说明。选填，最多 20 个字符。
    """

    start_time: NotRequired[str]
    end_time: NotRequired[str]
    start_time_remark: NotRequired[str]
    end_time_remark: NotRequired[str]


class PayScoreOrderEndLocation(TypedDict):
    """PayScoreOrderEndLocation 请求字段.

    Attributes:
        end_location: 服务结束地点。选填，最多 20 个字符。
    """

    end_location: NotRequired[str]


class PayScoreOrderCompleteParams(TypedDict):
    """PayScoreOrderCompleteParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。必填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。必填。
        time_range: 东八区服务时段，同一时段使用相同时间精度。选填。
        location: 服务起止地点信息。选填。
        profit_sharing: 需要分账时传 true，收款后资金将冻结。选填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    out_order_no: str
    service_id: str
    post_payments: list[PayScoreOrderPayment]
    post_discounts: NotRequired[list[PayScoreOrderFinalDiscount]]
    total_amount: int
    time_range: NotRequired[PayScoreOrderActualTimeRange]
    location: NotRequired[PayScoreOrderEndLocation]
    profit_sharing: NotRequired[bool]
    goods_tag: NotRequired[str]
    device: NotRequired[PayScoreOrderDevice]


class PayScoreOrderAdjustmentDiscount(TypedDict):
    """PayScoreOrderAdjustmentDiscount 请求字段.

    Attributes:
        name: 支付分订单的优惠项目名称。选填，最多 20 个字符。
        description: 支付分订单的优惠项目说明。选填，最多 30 个字符。
        amount: 修改订单后该优惠项目的减免总额，单位为分。选填。
        count: 该优惠项目的数量。选填。
    """

    name: NotRequired[str]
    description: NotRequired[str]
    amount: NotRequired[int]
    count: NotRequired[int]


class PayScoreOrderModifyParams(TypedDict):
    """PayScoreOrderModifyParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。必填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。必填。
        reason: 修改支付分订单金额的原因。必填，最多 50 个字符。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    out_order_no: str
    service_id: str
    post_payments: list[PayScoreOrderPayment]
    post_discounts: NotRequired[list[PayScoreOrderAdjustmentDiscount]]
    total_amount: int
    reason: str
    device: NotRequired[PayScoreOrderDevice]


class PayScoreOrderSyncDetail(TypedDict):
    """PayScoreOrderSyncDetail 请求字段.

    Attributes:
        paid_time: 其他渠道实际收款时间，yyyyMMdd 或 yyyyMMddHHmmss。须晚于完结且不得超过调用时刻后 60 秒。必填，最多 64 个字符。
    """

    paid_time: str


class PayScoreOrderSyncParams(TypedDict):
    """PayScoreOrderSyncParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        type: 用户已通过其他渠道付款时同步。必填。
        detail: 商户通过其他渠道收款后同步给微信支付的收款详情。必填。
    """

    out_order_no: str
    service_id: str
    type: Literal["Order_Paid"]
    detail: PayScoreOrderSyncDetail


class PayScoreOrderPartnerPayment(TypedDict):
    """PayScoreOrderPartnerPayment 请求字段.

    Attributes:
        name: 支付分订单的后付费项目名称。选填，最多 20 个字符。
        amount: 项目合计金额，单位为分。无需再乘以 count。选填。
        description: 支付分后付费项目的计费说明。选填，最多 30 个字符。
        count: 支付分订单中该后付费项目的数量。选填。
    """

    name: NotRequired[str]
    amount: NotRequired[int]
    description: NotRequired[str]
    count: NotRequired[int]


class PayScoreOrderPartnerTimeRange(TypedDict):
    """PayScoreOrderPartnerTimeRange 请求字段.

    Attributes:
        start_time: yyyyMMdd 或 yyyyMMddHHmmss。创单可用 OnAccept 表示确认时开始。选填，最多 14 个字符。
        end_time: 按天可与开始日相同，按秒必须更晚。OnAccept 配合精确到秒的结束时间。最多 14 个字符。
        start_time_remark: 对服务开始时间的补充说明。选填，最多 20 个字符。
        end_time_remark: 对服务结束时间的补充说明。选填，最多 20 个字符。
    """

    start_time: NotRequired[str]
    end_time: NotRequired[str]
    start_time_remark: NotRequired[str]
    end_time_remark: NotRequired[str]


class PartnerPayScoreOrderCreateParams(TypedDict):
    """PartnerPayScoreOrderCreateParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        sub_appid: 服务商代特约商户创单时绑定的应用 ID。选填。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必填。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。选填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        risk_fund: 支付分服务订单的风险金额及类型。必填。
        time_range: 东八区服务时段，同一时段使用相同时间精度。必填。
        location: 服务起止地点信息。选填。
        need_user_confirm: 固定为 true，可省略。选填。
        notify_url: 接收确认订单与支付成功通知的地址。必填，最多 256 个字符。
        attach: 商户数据包，创单前自行 URL 编码。选填，最多 256 个字符。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    service_id: str
    sub_mchid: str
    sub_appid: NotRequired[str]
    out_order_no: str
    service_introduction: str
    post_payments: NotRequired[list[PayScoreOrderPartnerPayment]]
    post_discounts: NotRequired[list[PayScoreOrderAdjustmentDiscount]]
    risk_fund: PayScoreOrderRisk
    time_range: PayScoreOrderPartnerTimeRange
    location: NotRequired[PayScoreOrderLocation]
    need_user_confirm: NotRequired[Literal[True]]
    notify_url: str
    attach: NotRequired[str]
    device: NotRequired[PayScoreOrderDevice]


class PartnerPayScoreOrderGetParams(TypedDict):
    """PartnerPayScoreOrderGetParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。与 query_id 必须且只能选一项。
        query_id: 支付分确认页返回的查单 ID，侧滑或点左上角返回时可能缺失。与 out_order_no 必须且只能选一项，最多 512 个字符。
    """

    service_id: NotRequired[str]
    sub_mchid: str
    out_order_no: NotRequired[str]
    query_id: NotRequired[str]


class PartnerPayScoreOrderCancelParams(TypedDict):
    """PartnerPayScoreOrderCancelParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        reason: 取消支付分订单的原因，将展示在用户收到的通知中。必填，最多 50 个字符。
    """

    out_order_no: str
    service_id: NotRequired[str]
    sub_mchid: str
    reason: str


class PartnerPayScoreOrderCompleteParams(TypedDict):
    """PartnerPayScoreOrderCompleteParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。必填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。必填。
        time_range: 东八区服务时段，同一时段使用相同时间精度。选填。
        location: 服务起止地点信息。选填。
        profit_sharing: 需要分账时传 true，收款后资金将冻结。选填。
        complete_time: 服务商完结服务时间，ISO 8601 格式，不得早于结束时间或晚于当前时间。选填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    out_order_no: str
    service_id: str
    sub_mchid: str
    post_payments: list[PayScoreOrderPartnerPayment]
    post_discounts: NotRequired[list[PayScoreOrderAdjustmentDiscount]]
    total_amount: int
    time_range: NotRequired[PayScoreOrderPartnerTimeRange]
    location: NotRequired[PayScoreOrderLocation]
    profit_sharing: NotRequired[bool]
    complete_time: NotRequired[str]
    goods_tag: NotRequired[str]
    device: NotRequired[PayScoreOrderDevice]


class PartnerPayScoreOrderModifyParams(TypedDict):
    """PartnerPayScoreOrderModifyParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。必填。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。选填。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。必填。
        reason: 修改支付分订单金额的原因。必填，最多 50 个字符。
        device: 无人自助设备等行业须按约定传入设备标识。选填。
    """

    out_order_no: str
    service_id: NotRequired[str]
    sub_mchid: str
    post_payments: list[PayScoreOrderPartnerPayment]
    post_discounts: NotRequired[list[PayScoreOrderAdjustmentDiscount]]
    total_amount: int
    reason: str
    device: NotRequired[PayScoreOrderDevice]


class PartnerPayScoreOrderSyncParams(TypedDict):
    """PartnerPayScoreOrderSyncParams 请求字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        type: 用户已通过其他渠道付款时同步。必填。
        detail: 商户通过其他渠道收款后同步给微信支付的收款详情。必填。
    """

    out_order_no: str
    service_id: str
    sub_mchid: str
    type: Literal["Order_Paid"]
    detail: PayScoreOrderSyncDetail


class PayScoreOrderGetByOutOrderNoParams(TypedDict):
    """PayScoreOrderGetByOutOrderNoParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
    """

    service_id: str
    out_order_no: str


class PayScoreOrderGetByQueryIdParams(TypedDict):
    """PayScoreOrderGetByQueryIdParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。必填，最多 32 个字符。
        query_id: 支付分确认页返回的查单 ID，侧滑或点左上角返回时可能缺失。必填，最多 512 个字符。
    """

    service_id: str
    query_id: str


class PartnerPayScoreOrderGetByOutOrderNoParams(TypedDict):
    """PartnerPayScoreOrderGetByOutOrderNoParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必填。
    """

    service_id: NotRequired[str]
    sub_mchid: str
    out_order_no: str


class PartnerPayScoreOrderGetByQueryIdParams(TypedDict):
    """PartnerPayScoreOrderGetByQueryIdParams 请求字段.

    Attributes:
        service_id: 微信支付分服务 ID，32 位数字。选填，最多 32 个字符。
        sub_mchid: 实际提供服务的特约商户号。必填。
        query_id: 支付分确认页返回的查单 ID，侧滑或点左上角返回时可能缺失。必填，最多 512 个字符。
    """

    service_id: NotRequired[str]
    sub_mchid: str
    query_id: str


for _model in (
    PayScoreOrderPayment,
    PayScoreOrderDiscount,
    PayScoreOrderTimeRange,
    PayScoreOrderLocation,
    PayScoreOrderRisk,
    PayScoreOrderDevice,
    PayScoreOrderCreateParams,
    PayScoreOrderGetParams,
    PayScoreOrderCancelParams,
    PayScoreOrderFinalDiscount,
    PayScoreOrderActualTimeRange,
    PayScoreOrderEndLocation,
    PayScoreOrderCompleteParams,
    PayScoreOrderAdjustmentDiscount,
    PayScoreOrderModifyParams,
    PayScoreOrderSyncDetail,
    PayScoreOrderSyncParams,
    PayScoreOrderPartnerPayment,
    PayScoreOrderPartnerTimeRange,
    PartnerPayScoreOrderCreateParams,
    PartnerPayScoreOrderGetParams,
    PartnerPayScoreOrderCancelParams,
    PartnerPayScoreOrderCompleteParams,
    PartnerPayScoreOrderModifyParams,
    PartnerPayScoreOrderSyncParams,
    PayScoreOrderGetByOutOrderNoParams,
    PayScoreOrderGetByQueryIdParams,
    PartnerPayScoreOrderGetByOutOrderNoParams,
    PartnerPayScoreOrderGetByQueryIdParams,
):
    _model.__module__ = f"{__package__}.requests"
