"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class SubSettlementModifyResponse(Response):
    """SubSettlementModifyResponse 响应字段.

    Attributes:
        application_no: 微信支付返回的修改申请单号。请与子商户号一起保存并查询审核状态。必返，最多 64 个字符。
    """

    application_no: str


class SubSettlement(Response):
    """SubSettlement 响应字段.

    Attributes:
        account_type: 资金或结算账户类型。必返。
        account_bank: 结算或提现使用的开户银行名称。必返，最多 128 个字符。
        bank_name: 银行或开户支行名称。可省略，最多 128 个字符。
        bank_branch_id: 开户支行的联行号。可省略，最多 128 个字符。
        account_number: 当前生效的结算账号，按指定规则掩码显示。必返，最多 128 个字符。
        verify_result: 当前结算账户验证结果。VERIFY_SUCCESS 已通过，VERIFY_FAIL 未通过，VERIFYING 验证中。未知值保留原文。必返。
        verify_fail_reason: 结算账户验证未通过的原因。可省略，最多 1024 个字符。
    """

    account_type: Literal["ACCOUNT_TYPE_BUSINESS", "ACCOUNT_TYPE_PRIVATE"]
    account_bank: str
    bank_name: Optional[str] = None
    bank_branch_id: Optional[str] = None
    account_number: str
    verify_result: str
    verify_fail_reason: Optional[str] = None


class SubSettlementApplication(Response):
    """SubSettlementApplication 响应字段.

    Attributes:
        account_type: 资金或结算账户类型。必返。
        account_bank: 结算或提现使用的开户银行名称。必返，最多 128 个字符。
        bank_name: 银行或开户支行名称。可省略，最多 128 个字符。
        bank_branch_id: 开户支行的联行号。可省略，最多 128 个字符。
        account_number: 本次申请修改的结算账号，按指定规则掩码显示。必返，最多 128 个字符。
        account_name: 掩码显示的申请开户名称。必返，最多 1024 个字符。
        verify_result: 本次修改申请审核结果。AUDIT_SUCCESS 已通过，AUDIT_FAIL 已驳回，AUDITING 审核中。审核中或状态未知时不要再次提交。必返。
        verify_fail_reason: 结算账户验证未通过的原因。可省略。
        verify_finish_time: 审核结果更新时间，采用 RFC 3339 格式。可省略。
    """

    account_type: Literal["ACCOUNT_TYPE_BUSINESS", "ACCOUNT_TYPE_PRIVATE"]
    account_bank: str
    bank_name: Optional[str] = None
    bank_branch_id: Optional[str] = None
    account_number: str
    account_name: str
    verify_result: str
    verify_fail_reason: Optional[str] = None
    verify_finish_time: Optional[str] = None


for _model in (
    SubSettlementModifyResponse,
    SubSettlement,
    SubSettlementApplication,
):
    _model.__module__ = f"{__package__}.responses"
