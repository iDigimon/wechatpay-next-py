"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class PartnerMedia(Response):
    """PartnerMedia 响应字段.

    Attributes:
        media_id: 上传成功后用于进件等场景的文件标识。必返。
    """

    media_id: str


class EcommerceBalance(Response):
    """EcommerceBalance 响应字段.

    Attributes:
        available_amount: 可用余额，单位为分。仅此部分可用于提现。必返。
        pending_amount: 不可用余额，单位为分。字段缺失时不要据此推断总余额。可省略。
    """

    available_amount: int
    pending_amount: Optional[int] = None


class EcommerceWithdrawalCreated(Response):
    """EcommerceWithdrawalCreated 响应字段.

    Attributes:
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必返，最多 128 个字符。
        out_request_no: 申请时的商户预约提现单号。必返。
    """

    withdraw_id: str
    out_request_no: str


class EcommerceWithdrawalDetail(Response):
    """EcommerceWithdrawalDetail 响应字段.

    Attributes:
        status: INIT 可核实后按原参数重试，CREATE_SUCCESS 等待查单。SUCCESS 后仍可能发生银行退票。必返。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必返，最多 128 个字符。
        out_request_no: 申请时的商户预约提现单号。必返。
        amount: 预约提现金额，单位分，最大 8 亿元。必返。
        create_time: 提交预约的时间，格式为 RFC 3339。必返。
        update_time: 状态更新时间，格式为 RFC 3339。处理通知时注意重复及乱序。必返。
        reason: 提现失败、退票或关单时的原因。必返，最多 255 个字符。
        remark: 商户提现备注。必返，最多 255 个字符。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。必返，最多 32 个字符。
        account_type: 出款账户类型。BASIC 为基本账户，FEES 为手续费账户，OPERATION 为运营账户。必返。
        solution: 提现失败、退票或关单时的处理建议。必返，最多 255 个字符。
        account_number: 入账银行账号后四位。必返，最多 4 个字符。
        account_bank: 入账开户银行。必返，最多 10 个字符。
        bank_name: 入账银行全称，含支行。可省略，最多 128 个字符。
    """

    status: Literal["CREATE_SUCCESS", "SUCCESS", "FAIL", "REFUND", "CLOSE", "INIT"]
    withdraw_id: str
    out_request_no: str
    amount: int
    create_time: str
    update_time: str
    reason: str
    remark: str
    bank_memo: str
    account_type: Literal["BASIC", "FEES", "OPERATION"]
    solution: str
    account_number: str
    account_bank: str
    bank_name: Optional[str] = None


for _model in (
    PartnerMedia,
    EcommerceBalance,
    EcommerceWithdrawalCreated,
    EcommerceWithdrawalDetail,
):
    _model.__module__ = f"{__package__}.responses"
