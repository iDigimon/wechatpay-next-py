"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response
from ._responses_shared import (
    DeviceScene,
    Promotion,
    TransactionPayer,
    TransactionScene,
)


class TransactionAmount(Response):
    """TransactionAmount 响应字段.

    Attributes:
        total: 原支付订单的总金额，单位为分，须与下单记录一致。可省略。
        payer_total: 用户实际支付的现金金额，单位为分，优惠抵扣后可为零。可省略。
        currency: 金额币种，境内人民币使用 CNY。可省略。
        payer_currency: 用户实际支付金额的币种。可省略。
    """

    total: Optional[int] = None
    payer_total: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    payer_currency: Optional[Literal["CNY"]] = None


class Transaction(Response):
    """Transaction 响应字段.

    Attributes:
        appid: 原支付订单所属应用的 AppID，应与下单记录一致。必返。
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。可省略。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        payer: 付款人在对应 AppID 下的用户标识信息。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        scene_info: 交易发生时的场景信息。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    appid: str
    mchid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_type: Optional[str] = None
    trade_state: str
    trade_state_desc: str
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[TransactionPayer] = None
    amount: Optional[TransactionAmount] = None
    scene_info: Optional[TransactionScene] = None
    promotion_detail: Optional[list[Promotion]] = None


class TransactionById(Response):
    """TransactionById 响应字段.

    Attributes:
        appid: 原支付订单所属应用的 AppID，应与下单记录一致。必返。
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        payer: 付款人在对应 AppID 下的用户标识信息。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返。
        scene_info: 交易发生时的场景信息。可省略。
    """

    appid: str
    mchid: str
    out_trade_no: str
    trade_state: str
    trade_state_desc: str
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[TransactionPayer] = None
    amount: Optional[TransactionAmount] = None
    promotion_detail: Optional[list[Promotion]] = None
    transaction_id: str
    trade_type: str
    scene_info: Optional[DeviceScene] = None


class PartnerTransactionPayer(Response):
    """PartnerTransactionPayer 响应字段.

    Attributes:
        sp_openid: 付款人在服务商 AppID 下的 OpenID。可省略，最多 128 个字符。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略，最多 128 个字符。
    """

    sp_openid: Optional[str] = None
    sub_openid: Optional[str] = None


class PartnerTransaction(Response):
    """PartnerTransaction 响应字段.

    Attributes:
        sp_appid: 服务商的 AppID。必返。
        sp_mchid: 签名服务商的商户号。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。可省略。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        payer: 付款人在对应 AppID 下的用户标识信息。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        scene_info: 交易发生时的场景信息。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    sp_appid: str
    sp_mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    trade_type: Optional[str] = None
    trade_state: str
    trade_state_desc: str
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[PartnerTransactionPayer] = None
    amount: Optional[TransactionAmount] = None
    scene_info: Optional[DeviceScene] = None
    promotion_detail: Optional[list[Promotion]] = None


class PartnerTransactionById(Response):
    """PartnerTransactionById 响应字段.

    Attributes:
        sp_appid: 服务商的 AppID。必返。
        sp_mchid: 签名服务商的商户号。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返。
        bank_type: 支付银行或支付方式的编码。可省略。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        success_time: 微信支付确认付款成功的时间。可省略。
        payer: 付款人在对应 AppID 下的用户标识信息。可省略。
        amount: 订单金额明细，人民币金额以分为单位。可省略。
        scene_info: 交易发生时的场景信息。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返。
    """

    sp_appid: str
    sp_mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: str
    out_trade_no: str
    trade_state: str
    trade_state_desc: str
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    success_time: Optional[str] = None
    payer: Optional[PartnerTransactionPayer] = None
    amount: Optional[TransactionAmount] = None
    scene_info: Optional[DeviceScene] = None
    promotion_detail: Optional[list[Promotion]] = None
    transaction_id: str
    trade_type: str


for _model in (
    TransactionAmount,
    Transaction,
    TransactionById,
    PartnerTransactionPayer,
    PartnerTransaction,
    PartnerTransactionById,
):
    _model.__module__ = f"{__package__}.responses"
