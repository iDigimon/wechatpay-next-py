"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class EcommerceWithdrawalDayEndDetail(Response):
    """EcommerceWithdrawalDayEndDetail 响应字段.

    Attributes:
        sp_mchid: 发起提现的平台商户号。必返。
        sub_mchid: 原预约提现的二级商户号。必返。
        status: CREATED 可核实后按原参数重试，PROCESSING 等待查单。FINISHED 后仍可能因银行退票变为 ABNORMAL。必返。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必返，最多 64 个字符。
        out_request_no: 申请时的商户预约提现单号。必返。
        total_amount: 发起提现的金额，单位分。必返。
        success_amount: 提现成功金额，单位分。若发生退票，成功金额会相应扣减。可省略。
        fail_amount: 提现失败金额，单位分，包含关单金额。可省略。
        refund_amount: 银行退票金额，单位分。大于零时请核实入账账户。可省略。
        create_time: 提交预约的时间，格式为 RFC 3339。必返。
        update_time: 状态更新时间，格式为 RFC 3339。处理通知时注意重复及乱序。必返。
        reason: 提现失败、退票或关单时的原因。可省略，最多 255 个字符。
        remark: 商户提现备注。可省略，最多 255 个字符。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。可省略，最多 32 个字符。
        account_type: 出款账户类型。BASIC 为基本账户，FEES 为手续费账户，OPERATION 为运营账户。必返。
        account_number: 入账银行账号后四位。必返，最多 4 个字符。
        account_bank: 入账开户银行。必返，最多 10 个字符。
        bank_name: 入账银行全称，含支行。可省略，最多 128 个字符。
    """

    sp_mchid: str
    sub_mchid: str
    status: Literal["CREATED", "PROCESSING", "FINISHED", "ABNORMAL"]
    withdraw_id: str
    out_request_no: str
    total_amount: int
    success_amount: Optional[int] = None
    fail_amount: Optional[int] = None
    refund_amount: Optional[int] = None
    create_time: str
    update_time: str
    reason: Optional[str] = None
    remark: Optional[str] = None
    bank_memo: Optional[str] = None
    account_type: Literal["BASIC", "FEES", "OPERATION"]
    account_number: str
    account_bank: str
    bank_name: Optional[str] = None


for _model in (EcommerceWithdrawalDayEndDetail,):
    _model.__module__ = f"{__package__}.responses"
