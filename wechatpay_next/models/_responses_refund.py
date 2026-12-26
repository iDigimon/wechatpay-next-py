"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from pydantic import Field

from . import Response


class RefundAccount(Response):
    """RefundAccount 响应字段.

    Attributes:
        account: 承担退款金额的商户资金账户类型。必返。
        amount: 该账户的退款出资金额，单位为分。必返。
    """

    account: str
    amount: int


class RefundAmount(Response):
    """RefundAmount 响应字段.

    Attributes:
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必返。
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必返。
        payer_total: 用户实际支付的现金金额，单位为分，优惠抵扣后可为零。必返。
        payer_refund: 退给用户的现金金额，单位为分，不含退回的优惠券金额。必返。
        from_: 各出资账户及其承担的金额明细。可省略。
        settlement_total: 订单应结金额，单位为分，已扣除免充值代金券抵扣额。必返。
        settlement_refund: 本次应结退款金额，单位为分，已扣除免充值代金券退款额。必返。
        discount_refund: 本次退回的优惠金额，单位为分。必返。
        currency: 金额币种，境内人民币使用 CNY。必返。
        refund_fee: 本次退款对应退还的手续费，单位为分。可省略。
    """

    total: int
    refund: int
    payer_total: int
    payer_refund: int
    from_: Optional[list[RefundAccount]] = Field(None, alias="from")
    settlement_total: int
    settlement_refund: int
    discount_refund: int
    currency: Literal["CNY"]
    refund_fee: Optional[int] = None


class RefundPromotionGoods(Response):
    """RefundPromotionGoods 响应字段.

    Attributes:
        merchant_goods_id: 商户系统中的商品编码。必返。
        wechatpay_goods_id: 微信支付分配的商品编码。可省略。
        goods_name: 商品或服务名称。可省略。
        unit_price: 商品单价，单位为分。必返。
        refund_amount: 该商品对应的退款金额，单位为分。必返。
        refund_quantity: 本次退款涉及的商品件数。必返。
    """

    merchant_goods_id: str
    wechatpay_goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    unit_price: int
    refund_amount: int
    refund_quantity: int


class RefundPromotion(Response):
    """RefundPromotion 响应字段.

    Attributes:
        promotion_id: 参与退款的优惠标识。必返。
        scope: 优惠适用的商品范围。必返。
        type: 代金券的资金类型，区分预充值与免充值。必返。
        amount: 优惠券面额，单位为分。必返。
        refund_amount: 本次退款中退回的优惠券金额，单位为分。必返。
        goods_detail: 本次退还优惠涉及的单品明细。可省略。
    """

    promotion_id: str
    scope: str
    type: str
    amount: int
    refund_amount: int
    goods_detail: Optional[list[RefundPromotionGoods]] = None


class Refund(Response):
    """Refund 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        channel: 退款使用的资金退回渠道。必返。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
        create_time: 微信支付创建退款单的时间，退款成功时间见 success_time。必返。
        status: 退款单当前状态，PROCESSING 表示仍在处理中，SUCCESS 表示退款成功。必返。
        funds_account: 退款出资的资金账户类型。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    refund_id: str
    out_refund_no: str
    transaction_id: str
    out_trade_no: str
    channel: str
    user_received_account: str
    success_time: Optional[str] = None
    create_time: str
    status: str
    funds_account: str
    amount: RefundAmount
    promotion_detail: Optional[list[RefundPromotion]] = None


class TrafficRefund(Response):
    """TrafficRefund 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        channel: 退款使用的资金退回渠道。必返。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返。
        status: 退款单当前状态，PROCESSING 表示仍在处理中，SUCCESS 表示退款成功。必返。
        funds_account: 退款出资的资金账户类型。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        create_time: 微信支付创建退款单的时间，退款成功时间见 success_time。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
    """

    refund_id: str
    out_refund_no: str
    transaction_id: str
    out_trade_no: str
    channel: str
    user_received_account: str
    status: str
    funds_account: str
    amount: RefundAmount
    promotion_detail: Optional[list[RefundPromotion]] = None
    create_time: str
    success_time: Optional[str] = None


class PayScoreRefund(Response):
    """PayScoreRefund 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        channel: 退款使用的资金退回渠道。必返。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返。
        status: 退款单当前状态，PROCESSING 表示仍在处理中，SUCCESS 表示退款成功。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        create_time: 微信支付创建退款单的时间，退款成功时间见 success_time。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
        funds_account: 直连支付分退款可能不返回出资账户。可省略。
    """

    refund_id: str
    out_refund_no: str
    transaction_id: str
    out_trade_no: str
    channel: str
    user_received_account: str
    status: str
    amount: RefundAmount
    promotion_detail: Optional[list[RefundPromotion]] = None
    create_time: str
    success_time: Optional[str] = None
    funds_account: Optional[str] = None


class PartnerPayScoreRefund(Response):
    """PartnerPayScoreRefund 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        channel: 退款使用的资金退回渠道。必返。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返。
        status: 退款单当前状态，PROCESSING 表示仍在处理中，SUCCESS 表示退款成功。必返。
        funds_account: 退款出资的资金账户类型。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        create_time: 微信支付创建退款单的时间，退款成功时间见 success_time。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
    """

    refund_id: str
    out_refund_no: str
    transaction_id: str
    out_trade_no: str
    channel: str
    user_received_account: str
    status: str
    funds_account: str
    amount: RefundAmount
    promotion_detail: Optional[list[RefundPromotion]] = None
    create_time: str
    success_time: Optional[str] = None


for _model in (
    RefundAccount,
    RefundAmount,
    RefundPromotionGoods,
    RefundPromotion,
    Refund,
    TrafficRefund,
    PayScoreRefund,
    PartnerPayScoreRefund,
):
    _model.__module__ = f"{__package__}.responses"
