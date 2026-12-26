"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class PayScoreOrderPaymentInfo(Response):
    """PayScoreOrderPaymentInfo 响应字段.

    Attributes:
        name: 支付分订单的后付费项目名称。可省略，最多 20 个字符。
        amount: 项目合计金额，单位为分。无需再乘以 count。可省略。
        description: 支付分后付费项目的计费说明。可省略，最多 30 个字符。
        count: 支付分订单中该后付费项目的数量。可省略。
    """

    name: Optional[str] = None
    amount: Optional[int] = None
    description: Optional[str] = None
    count: Optional[int] = None


class PayScoreOrderDiscountInfo(Response):
    """PayScoreOrderDiscountInfo 响应字段.

    Attributes:
        name: 支付分订单的优惠项目名称。可省略，最多 20 个字符。
        description: 支付分订单的优惠项目说明。可省略，最多 30 个字符。
        amount: 该优惠项目的减免总额，单位为分。可省略。
        count: 该优惠项目的数量。可省略。
    """

    name: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[int] = None
    count: Optional[int] = None


class PayScoreOrderRiskInfo(Response):
    """PayScoreOrderRiskInfo 响应字段.

    Attributes:
        name: 先享用 ESTIMATE_ORDER_COST。先免按场景使用押金、预付款或保证金。必返。
        amount: 风险金额，单位为分，不得超过服务 ID 上限。必返。
        description: 支付分服务风险金额的用途说明。可省略，最多 30 个字符。
    """

    name: Literal["DEPOSIT", "ADVANCE", "CASH_DEPOSIT", "ESTIMATE_ORDER_COST"]
    amount: int
    description: Optional[str] = None


class PayScoreOrderTimeRangeInfo(Response):
    """PayScoreOrderTimeRangeInfo 响应字段.

    Attributes:
        start_time: yyyyMMdd 或 yyyyMMddHHmmss。创单可用 OnAccept 表示确认时开始。可省略，最多 14 个字符。
        end_time: 按天可与开始日相同，按秒必须更晚。OnAccept 配合精确到秒的结束时间。可省略，最多 14 个字符。
        start_time_remark: 对服务开始时间的补充说明。可省略，最多 20 个字符。
        end_time_remark: 对服务结束时间的补充说明。可省略，最多 20 个字符。
    """

    start_time: Optional[str] = None
    end_time: Optional[str] = None
    start_time_remark: Optional[str] = None
    end_time_remark: Optional[str] = None


class PayScoreOrderLocationInfo(Response):
    """PayScoreOrderLocationInfo 响应字段.

    Attributes:
        start_location: 服务开始地点。可省略，最多 20 个字符。
        end_location: 服务结束地点。可省略，最多 20 个字符。
    """

    start_location: Optional[str] = None
    end_location: Optional[str] = None


class PayScoreOrderCreated(Response):
    """PayScoreOrderCreated 响应字段.

    Attributes:
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。可省略，最多 256 个字符。
        order_id: 微信侧的支付分服务订单号。必返，最多 64 个字符。
        package: 调起支付分确认页所需的原始凭证，勿写入日志。必返，最多 300 个字符。
    """

    appid: str
    mchid: str
    out_order_no: str
    service_id: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: Optional[str] = None
    order_id: str
    package: str


class PayScoreOrderGoodsInfo(Response):
    """PayScoreOrderGoodsInfo 响应字段.

    Attributes:
        goods_id: 优惠关联的商品编号。必返，最多 32 个字符。
        quantity: 商品数量，以件为单位。可省略。
        unit_price: 商品单价，单位为分。可省略。
        discount_amount: 该商品或券对应的优惠金额，单位为分。可省略。
        goods_remark: 优惠商品的补充说明。可省略，最多 128 个字符。
    """

    goods_id: str
    quantity: Optional[int] = None
    unit_price: Optional[int] = None
    discount_amount: Optional[int] = None
    goods_remark: Optional[str] = None


class PayScoreOrderPromotionInfo(Response):
    """PayScoreOrderPromotionInfo 响应字段.

    Attributes:
        coupon_id: 本次交易使用的优惠券标识。必返，最多 32 个字符。
        name: 订单使用的优惠券名称。可省略，最多 64 个字符。
        scope: 优惠适用的商品范围。可省略。
        type: 代金券的资金类型，区分预充值与免充值。可省略。
        amount: 本次收款使用的代金券优惠金额，单位为分。必返。
        stock_id: 优惠券的发放批次标识。可省略，最多 32 个字符。
        wechatpay_contribute: 微信支付承担的优惠金额，单位为分。可省略。
        merchant_contribute: 商户承担的优惠金额，单位为分。可省略。
        other_contribute: 其他出资方承担的优惠金额，单位为分。可省略。
        currency: 金额币种，境内人民币使用 CNY。可省略。
        goods_detail: 享受本次优惠的单品及各自抵扣金额。可省略。
    """

    coupon_id: str
    name: Optional[str] = None
    scope: Optional[Literal["GLOBAL", "SINGLE"]] = None
    type: Optional[Literal["CASH", "NOCASH"]] = None
    amount: int
    stock_id: Optional[str] = None
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    goods_detail: Optional[list[PayScoreOrderGoodsInfo]] = None


class PayScoreOrderPaymentDetailInfo(Response):
    """PayScoreOrderPaymentDetailInfo 响应字段.

    Attributes:
        seq: 支付分订单收款序号，从 1 开始递增。可省略。
        amount: 该笔收款的金额，单位为分。可省略。
        paid_type: NEWTON 为支付分扣款，MCH 为其他渠道已收款。可省略。
        paid_time: 支付分订单收款成功时间，格式为 yyyyMMddHHmmss。可省略，最多 32 个字符。
        transaction_id: 微信支付扣款交易号，支付分退款使用此值。可省略，最多 64 个字符。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    seq: Optional[int] = None
    amount: Optional[int] = None
    paid_type: Optional[Literal["NEWTON", "MCH"]] = None
    paid_time: Optional[str] = None
    transaction_id: Optional[str] = None
    promotion_detail: Optional[list[PayScoreOrderPromotionInfo]] = None


class PayScoreOrderCollectionInfo(Response):
    """PayScoreOrderCollectionInfo 响应字段.

    Attributes:
        state: 支付分订单收款状态，区分待付款和已付款。必返。
        total_amount: 支付分订单应收总额，单位为分。可省略。
        paying_amount: 用户尚待支付的金额，单位为分。可省略。
        paid_amount: 已支付的金额，单位为分。可省略。
        details: 支付分订单的收款明细列表。可省略。
    """

    state: Literal["USER_PAYING", "USER_PAID"]
    total_amount: Optional[int] = None
    paying_amount: Optional[int] = None
    paid_amount: Optional[int] = None
    details: Optional[list[PayScoreOrderPaymentDetailInfo]] = None


class PayScoreOrderDetail(Response):
    """PayScoreOrderDetail 响应字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。可省略。
        need_collection: 订单是否需要收款。可省略。
        collection: 完结后返回收款信息，零元订单不返回。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。必返，最多 256 个字符。
        openid: 使用支付分服务的用户在商户或服务商 AppID 下的 OpenID。可省略，最多 128 个字符。
        order_id: 微信侧的支付分服务订单号。可省略，最多 64 个字符。
    """

    out_order_no: str
    service_id: str
    appid: str
    mchid: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    total_amount: Optional[int] = None
    need_collection: Optional[bool] = None
    collection: Optional[PayScoreOrderCollectionInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: str
    openid: Optional[str] = None
    order_id: Optional[str] = None


class PayScoreOrderCanceled(Response):
    """PayScoreOrderCanceled 响应字段.

    Attributes:
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        order_id: 微信侧的支付分服务订单号。必返，最多 128 个字符。
    """

    appid: str
    mchid: str
    out_order_no: str
    service_id: str
    order_id: str


class PayScoreOrderEndLocationInfo(Response):
    """PayScoreOrderEndLocationInfo 响应字段.

    Attributes:
        end_location: 服务结束地点。可省略，最多 20 个字符。
    """

    end_location: Optional[str] = None


class PayScoreOrderCompleted(Response):
    """PayScoreOrderCompleted 响应字段.

    Attributes:
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。必返。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        order_id: 微信侧的支付分服务订单号。可省略，最多 64 个字符。
        need_collection: 订单是否需要收款。可省略。
    """

    appid: str
    mchid: str
    out_order_no: str
    service_id: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    total_amount: int
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderEndLocationInfo] = None
    order_id: Optional[str] = None
    need_collection: Optional[bool] = None


class PayScoreOrderModifiedPaymentInfo(Response):
    """PayScoreOrderModifiedPaymentInfo 响应字段.

    Attributes:
        name: 支付分订单的后付费项目名称。必返，最多 20 个字符。
        amount: 项目合计金额，单位为分。无需再乘以 count。可省略。
        description: 支付分后付费项目的计费说明。可省略，最多 30 个字符。
        count: 支付分订单中该后付费项目的数量。可省略。
    """

    name: str
    amount: Optional[int] = None
    description: Optional[str] = None
    count: Optional[int] = None


class PayScoreOrderModified(Response):
    """PayScoreOrderModified 响应字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。必返。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。可省略。
        need_collection: 订单是否需要收款。可省略。
        collection: 完结后返回收款信息，零元订单不返回。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。可省略，最多 256 个字符。
        order_id: 微信侧的支付分服务订单号。可省略，最多 64 个字符。
    """

    out_order_no: str
    service_id: str
    appid: str
    mchid: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: list[PayScoreOrderModifiedPaymentInfo]
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    total_amount: Optional[int] = None
    need_collection: Optional[bool] = None
    collection: Optional[PayScoreOrderCollectionInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: Optional[str] = None
    order_id: Optional[str] = None


class PayScoreOrderSyncedDiscountInfo(Response):
    """PayScoreOrderSyncedDiscountInfo 响应字段.

    Attributes:
        name: 支付分订单的优惠项目名称。可省略，最多 20 个字符。
        description: 支付分订单的优惠项目说明。可省略，最多 30 个字符。
        amount: 该优惠项目的减免总额，单位为分。可省略。
    """

    name: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[int] = None


class PayScoreOrderSyncedPaymentDetailInfo(Response):
    """PayScoreOrderSyncedPaymentDetailInfo 响应字段.

    Attributes:
        amount: 该笔收款的金额，单位为分。可省略。
        paid_type: NEWTON 为支付分扣款，MCH 为其他渠道已收款。可省略。
        paid_time: 支付分订单收款成功时间，格式为 yyyyMMddHHmmss。可省略，最多 32 个字符。
        transaction_id: 微信支付扣款交易号，支付分退款使用此值。可省略，最多 64 个字符。
    """

    amount: Optional[int] = None
    paid_type: Optional[Literal["NEWTON", "MCH"]] = None
    paid_time: Optional[str] = None
    transaction_id: Optional[str] = None


class PayScoreOrderSyncedCollectionInfo(Response):
    """PayScoreOrderSyncedCollectionInfo 响应字段.

    Attributes:
        state: 支付分订单收款状态，区分待付款和已付款。必返。
        total_amount: 支付分订单应收总额，单位为分。可省略。
        paying_amount: 用户尚待支付的金额，单位为分。可省略。
        paid_amount: 已支付的金额，单位为分。可省略。
        details: 支付分订单的收款明细列表。可省略。
    """

    state: Literal["USER_PAYING", "USER_PAID"]
    total_amount: Optional[int] = None
    paying_amount: Optional[int] = None
    paid_amount: Optional[int] = None
    details: Optional[list[PayScoreOrderSyncedPaymentDetailInfo]] = None


class PayScoreOrderSynced(Response):
    """PayScoreOrderSynced 响应字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。可省略。
        need_collection: 订单是否需要收款。可省略。
        collection: 完结后返回收款信息，零元订单不返回。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。可省略，最多 256 个字符。
        openid: 使用支付分服务的用户在商户或服务商 AppID 下的 OpenID。必返，最多 128 个字符。
        order_id: 微信侧的支付分服务订单号。必返，最多 64 个字符。
    """

    out_order_no: str
    service_id: str
    appid: str
    mchid: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderSyncedDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    total_amount: Optional[int] = None
    need_collection: Optional[bool] = None
    collection: Optional[PayScoreOrderSyncedCollectionInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: Optional[str] = None
    openid: str
    order_id: str


class PartnerPayScoreOrderCreated(Response):
    """PartnerPayScoreOrderCreated 响应字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        sub_appid: 服务商代特约商户创单时绑定的应用 ID。可省略。
        sub_mchid: 实际提供服务的特约商户号。必返。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。可省略，最多 256 个字符。
        order_id: 微信侧的支付分服务订单号。可省略，最多 64 个字符。
        package: 调起支付分确认页所需的原始凭证，勿写入日志。可省略，最多 300 个字符。
    """

    out_order_no: str
    service_id: str
    appid: str
    mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: str
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: Optional[str] = None
    order_id: Optional[str] = None
    package: Optional[str] = None


class PartnerPayScoreOrderDetail(Response):
    """PartnerPayScoreOrderDetail 响应字段.

    Attributes:
        out_order_no: 商户服务订单号，不能用作退款的 out_trade_no。必返。
        service_id: 微信支付分服务 ID，32 位数字。必返，最多 32 个字符。
        appid: 创单使用的应用 ID。必返。
        mchid: 直连商户或服务商的签名商户号。必返。
        sub_appid: 服务商代特约商户创单时绑定的应用 ID。可省略。
        sub_mchid: 实际提供服务的特约商户号。可省略。
        service_introduction: 向用户展示的服务信息，最多 20 个字符。必返。
        state: 需结合 state_description 和 collection.state 判断。必返。
        state_description: 当前状态的说明或所处的处理环节。可省略。
        post_payments: 后付费明细，最多 100 项。项目名称及是否填写金额按行业说明确定。可省略。
        post_discounts: 商户优惠，至多 30 项，优惠名称不能重复。可省略。
        risk_fund: 支付分服务订单的风险金额及类型。可省略。
        total_amount: 收款总额，单位为分。先免不得超过创单风险金额，先享不得超过服务 ID 风险金额。可省略。
        need_collection: 订单是否需要收款。可省略。
        collection: 完结后返回收款信息，零元订单不返回。可省略。
        time_range: 东八区服务时段，同一时段使用相同时间精度。可省略。
        location: 服务起止地点信息。可省略。
        attach: 商户数据包，创单前自行 URL 编码。可省略，最多 256 个字符。
        notify_url: 接收确认订单与支付成功通知的地址。可省略，最多 256 个字符。
        openid: 使用支付分服务的用户在商户或服务商 AppID 下的 OpenID。可省略，最多 128 个字符。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略，最多 128 个字符。
        order_id: 微信侧的支付分服务订单号。可省略，最多 64 个字符。
    """

    out_order_no: str
    service_id: str
    appid: str
    mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: Optional[str] = None
    service_introduction: str
    state: Literal["CREATED", "DOING", "DONE", "REVOKED", "EXPIRED"]
    state_description: Optional[Literal["USER_CONFIRM", "MCH_COMPLETE"]] = None
    post_payments: Optional[list[PayScoreOrderPaymentInfo]] = None
    post_discounts: Optional[list[PayScoreOrderDiscountInfo]] = None
    risk_fund: Optional[PayScoreOrderRiskInfo] = None
    total_amount: Optional[int] = None
    need_collection: Optional[bool] = None
    collection: Optional[PayScoreOrderCollectionInfo] = None
    time_range: Optional[PayScoreOrderTimeRangeInfo] = None
    location: Optional[PayScoreOrderLocationInfo] = None
    attach: Optional[str] = None
    notify_url: Optional[str] = None
    openid: Optional[str] = None
    sub_openid: Optional[str] = None
    order_id: Optional[str] = None


for _model in (
    PayScoreOrderPaymentInfo,
    PayScoreOrderDiscountInfo,
    PayScoreOrderRiskInfo,
    PayScoreOrderTimeRangeInfo,
    PayScoreOrderLocationInfo,
    PayScoreOrderCreated,
    PayScoreOrderGoodsInfo,
    PayScoreOrderPromotionInfo,
    PayScoreOrderPaymentDetailInfo,
    PayScoreOrderCollectionInfo,
    PayScoreOrderDetail,
    PayScoreOrderCanceled,
    PayScoreOrderEndLocationInfo,
    PayScoreOrderCompleted,
    PayScoreOrderModifiedPaymentInfo,
    PayScoreOrderModified,
    PayScoreOrderSyncedDiscountInfo,
    PayScoreOrderSyncedPaymentDetailInfo,
    PayScoreOrderSyncedCollectionInfo,
    PayScoreOrderSynced,
    PartnerPayScoreOrderCreated,
    PartnerPayScoreOrderDetail,
):
    _model.__module__ = f"{__package__}.responses"
