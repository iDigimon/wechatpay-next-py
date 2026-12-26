"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class PapayDeductDuration(TypedDict):
    """PapayDeductDuration 请求字段.

    Attributes:
        count: 显式指定时限 1 至 3 个自然日。必填。
        unit: 目前只支持 DAY，默认按自然日计算。选填。
    """

    count: Literal[1, 2, 3]
    unit: NotRequired[Literal["DAY"]]


class PapayEstimatedAmount(TypedDict):
    """PapayEstimatedAmount 请求字段.

    Attributes:
        amount: 预计扣款总额，单位为分，须为正整数。必填。
        currency: 目前只支持人民币，默认 CNY。选填。
    """

    amount: int
    currency: NotRequired[Literal["CNY"]]


class PapayNotifyParams(TypedDict):
    """PapayNotifyParams 请求字段.

    Attributes:
        contract_id: 签约成功后微信支付返回的委托代扣协议 ID，最多 32 个字符。必填。
        deduct_duration: 通知成功当日及次日为等待期。省略整个对象时，随后可扣费 7 个自然日。选填。
        estimated_amount: 预计扣费金额，实际扣款不能超过此金额。必填。
    """

    contract_id: str
    deduct_duration: NotRequired[PapayDeductDuration]
    estimated_amount: PapayEstimatedAmount


for _model in (
    PapayDeductDuration,
    PapayEstimatedAmount,
    PapayNotifyParams,
):
    _model.__module__ = f"{__package__}.requests"
