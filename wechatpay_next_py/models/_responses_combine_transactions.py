"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response
from ._responses_shared import (
    PaidCombineAmount,
    PaymentPromotion,
    TransactionPayer,
    TransactionScene,
)


class CombineTransactionAmount(Response):
    """CombineTransactionAmount 响应字段.

    Attributes:
        total_amount: 商品单标价总额，单位为分。必返。
        currency: 金额币种，境内人民币使用 CNY。必返。
        payer_amount: 商品单实际支付金额，单位为分，可为零。必返。
        payer_currency: 用户实际支付金额的币种。可省略。
        settlement_rate: 标价币种与结算币种的汇率，数值按实际汇率放大一亿倍。可省略。
    """

    total_amount: int
    currency: Literal["CNY"]
    payer_amount: int
    payer_currency: Optional[Literal["CNY"]] = None
    settlement_rate: Optional[int] = None


class CombineTransactionOrder(Response):
    """CombineTransactionOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。可省略，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。可省略。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    mchid: str
    out_trade_no: str
    trade_state: str
    transaction_id: Optional[str] = None
    trade_type: Optional[str] = None
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    amount: Optional[CombineTransactionAmount] = None
    promotion_detail: Optional[list[PaymentPromotion]] = None


class PartnerCombineTransactionOrder(Response):
    """PartnerCombineTransactionOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。可省略，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。可省略。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略。
    """

    mchid: str
    out_trade_no: str
    trade_state: str
    transaction_id: Optional[str] = None
    trade_type: Optional[str] = None
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    amount: Optional[CombineTransactionAmount] = None
    promotion_detail: Optional[list[PaymentPromotion]] = None
    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None


class CombineTransaction(Response):
    """CombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。可省略。
        sub_orders: 查询返回的商品单可能不完整，入账前逐笔核对本地记录。可省略。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[TransactionScene] = None
    combine_payer_info: Optional[TransactionPayer] = None
    sub_orders: Optional[list[CombineTransactionOrder]] = None


class PartnerCombineTransaction(Response):
    """PartnerCombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。可省略。
        sub_orders: 查询返回的商品单可能不完整，入账前逐笔核对本地记录及子商户归属。可省略。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[TransactionScene] = None
    combine_payer_info: Optional[TransactionPayer] = None
    sub_orders: Optional[list[PartnerCombineTransactionOrder]] = None


class PartnerEcommerceCombineTransactionOrder(Response):
    """PartnerEcommerceCombineTransactionOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。可省略，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。可省略。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
    """

    mchid: str
    out_trade_no: str
    trade_state: str
    transaction_id: Optional[str] = None
    trade_type: Optional[str] = None
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    promotion_detail: Optional[list[PaymentPromotion]] = None
    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None
    amount: Optional[PaidCombineAmount] = None


class PartnerEcommerceCombineTransaction(Response):
    """PartnerEcommerceCombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。可省略。
        sub_orders: 合单下各商品单的明细，请逐笔核对商户号、金额和交易状态。可省略。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[TransactionScene] = None
    combine_payer_info: Optional[TransactionPayer] = None
    sub_orders: Optional[list[PartnerEcommerceCombineTransactionOrder]] = None


for _model in (
    CombineTransactionAmount,
    CombineTransactionOrder,
    PartnerCombineTransactionOrder,
    CombineTransaction,
    PartnerCombineTransaction,
    PartnerEcommerceCombineTransactionOrder,
    PartnerEcommerceCombineTransaction,
):
    _model.__module__ = f"{__package__}.responses"
