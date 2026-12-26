"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class LegacyCancellationWithdrawalCreated(Response):
    """LegacyCancellationWithdrawalCreated 响应字段.

    Attributes:
        applyment_id: 原样保存微信支付申请单号。提交受理不代表出款成功。可省略，最多 32 个字符。
        out_request_no: 提交的商户提现申请单号。可省略，最多 32 个字符。
    """

    applyment_id: Optional[str] = None
    out_request_no: Optional[str] = None


class LegacyCancellationWithdrawalOrder(Response):
    """LegacyCancellationWithdrawalOrder 响应字段.

    Attributes:
        applyment_id: 微信支付提现申请单号。必返，最多 32 个字符。
        out_request_no: 商户提现申请单号。必返，最多 32 个字符。
        state: PASSED 表示付款执行中。PAY_SUCCEED 后仍可能发生 BANK_REFUNDED。必返。
        fail_reason: 付款关闭、失败或退票原因。可省略，最多 1024 个字符。
        modify_time: 申请单最后更新时间。可省略，最多 32 个字符。
    """

    applyment_id: str
    out_request_no: str
    state: Literal[
        "SUBMITTED", "PASSED", "PAY_SUCCEED", "REJECTED", "PAY_FAILED", "BANK_REFUNDED"
    ]
    fail_reason: Optional[str] = None
    modify_time: Optional[str] = None


class LegacyCancellationWithdrawal(Response):
    """LegacyCancellationWithdrawal 响应字段.

    Attributes:
        withdrawl_apply: 旧版提现申请单据，字段拼写沿用官方接口。必返。
    """

    withdrawl_apply: LegacyCancellationWithdrawalOrder


for _model in (
    LegacyCancellationWithdrawalCreated,
    LegacyCancellationWithdrawal,
    LegacyCancellationWithdrawalOrder,
):
    _model.__module__ = f"{__package__}.responses"
