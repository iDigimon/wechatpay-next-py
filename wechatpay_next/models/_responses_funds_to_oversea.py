"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class EcommerceOverseasRemaining(Response):
    """EcommerceOverseasRemaining 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        available_abroad_amount: 扣除累计出境金额后的余额，单位为人民币分，可为零。必返。
    """

    transaction_id: str
    available_abroad_amount: int


class EcommerceOverseasOrder(Response):
    """EcommerceOverseasOrder 响应字段.

    Attributes:
        out_order_id: 原商户出境单号。必返，最多 64 个字符。
        sub_mchid: 申请资金出境的二级商户号，最多 64 位数字。必返。
        order_id: 微信出境单号。必返，最多 128 个字符。
        result: ACCEPT 表示已受理，须继续查询。SUCCESS 表示成功，FAIL 表示失败。必返。
        fail_reason: FAIL 时的失败原因，排查后再决定是否重新申请。可省略，最多 128 个字符。
        amount: 申请出境的人民币金额，单位为分。必返。
        foreign_amount: 成功时的实际外币金额，单位为收款币种的最小计价单位。可省略。
        foreign_currency: 申请时指定的境外收款币种。必返，最多 20 个字符。
        rate: 购汇成功时的汇率乘以 10 的 8 次方。可省略。
        exchange_rate_time: 购汇成功时的实际购汇时间。可省略。
        estimate_exchange_rate_time: 受理后可能返回的预计购汇时间。可省略。
        departure_amount: 实际出境人民币分。二级商户承担且未收支分离时扣除手续费。可省略。
        fee: 出境手续费，单位为人民币分。可省略。
        charge_mchid: 承担手续费的平台或二级商户号。可省略。
        charge_account_type: 手续费承担账户，BASIC 为基本账户，FEES 为手续费账户。可省略。
    """

    out_order_id: str
    sub_mchid: str
    order_id: str
    result: Literal["ACCEPT", "SUCCESS", "FAIL"]
    fail_reason: Optional[str] = None
    amount: int
    foreign_amount: Optional[int] = None
    foreign_currency: str
    rate: Optional[int] = None
    exchange_rate_time: Optional[str] = None
    estimate_exchange_rate_time: Optional[str] = None
    departure_amount: Optional[int] = None
    fee: Optional[int] = None
    charge_mchid: Optional[str] = None
    charge_account_type: Optional[Literal["BASIC", "FEES"]] = None


for _model in (
    EcommerceOverseasRemaining,
    EcommerceOverseasOrder,
):
    _model.__module__ = f"{__package__}.responses"
