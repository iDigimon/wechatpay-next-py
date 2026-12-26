"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class EcommerceWithdrawalDayEndCreateParams(TypedDict):
    """EcommerceWithdrawalDayEndCreateParams 请求字段.

    Attributes:
        sub_mchid: 发起预约提现的二级商户号。必填。
        out_request_no: 商户预约提现单号，1 至 32 位字母或数字。提交前保存原单号和全部参数，结果不明时按原单号查询。必填。
        calculate_amount_type: 当前余额低于日终余额时，ONLY_DAY_END_BALANCE 返回余额不足，ALLOW_CURRENT_BALANCE 改按当前余额计算。必填。
        remark: 商户提现备注，最多 56 个字符。选填。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。选填，最多 32 个字符。
        notify_url: 提现结果通知地址，须为公网可访问的 HTTPS 地址，不能带查询参数。选填，最多 256 个字符。
        reserve_amount: 计算提现金额时扣除的留存额，单位分。选填。
    """

    sub_mchid: str
    out_request_no: str
    calculate_amount_type: Literal["ONLY_DAY_END_BALANCE", "ALLOW_CURRENT_BALANCE"]
    remark: NotRequired[str]
    bank_memo: NotRequired[str]
    notify_url: NotRequired[str]
    reserve_amount: NotRequired[int]


class EcommerceWithdrawalDayEndGetParams(TypedDict):
    """EcommerceWithdrawalDayEndGetParams 请求字段.

    Attributes:
        sub_mchid: 原预约提现的二级商户号。必填。
        out_request_no: 发起预约时使用的商户单号，可查询 90 日内的单据。必填。
    """

    sub_mchid: str
    out_request_no: str


for _model in (
    EcommerceWithdrawalDayEndCreateParams,
    EcommerceWithdrawalDayEndGetParams,
):
    _model.__module__ = f"{__package__}.requests"
