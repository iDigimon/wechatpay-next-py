"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class EcommerceSubjectChangeCreated(Response):
    """EcommerceSubjectChangeCreated 响应字段.

    Attributes:
        apply_id: 微信支付申请单号，若未返回请用原商户号和业务编号查询。可省略，最多 64 个字符。
    """

    apply_id: Optional[str] = None


class EcommerceSubjectChangeRevoked(Response):
    """EcommerceSubjectChangeRevoked 响应字段.

    Attributes:
        result: SUCCESS 表示撤销成功，FAIL 表示撤销失败。必返。
    """

    result: Literal["SUCCESS", "FAIL"]


class EcommerceSubjectChangeRejection(Response):
    """EcommerceSubjectChangeRejection 响应字段.

    Attributes:
        param_name: 审核未通过的参数名称。可省略，最多 128 个字符。
        reject_reason: 申请或配置被驳回的具体原因。可省略，最多 1024 个字符。
    """

    param_name: Optional[str] = None
    reject_reason: Optional[str] = None


class EcommerceSubjectChange(Response):
    """EcommerceSubjectChange 响应字段.

    Attributes:
        merchant_code: 申请主体变更的商户号。必返。
        apply_id: 微信支付生成的主体变更申请单号。必返，最多 64 个字符。
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必返，最多 64 个字符。
        state: MODIFING 表示资料修改中，EDITTING 表示编辑中。保留微信支付原始拼写。必返，最多 64 个字符。
        audit_reject_reason: 主体变更申请审核未通过的原因。可省略，最多 1024 个字符。
        audit_reject_detail: 仅驳回时可能返回审核明细。可省略。
    """

    merchant_code: str
    apply_id: str
    out_request_no: str
    state: str
    audit_reject_reason: Optional[str] = None
    audit_reject_detail: Optional[list[EcommerceSubjectChangeRejection]] = None


for _model in (
    EcommerceSubjectChangeCreated,
    EcommerceSubjectChangeRevoked,
    EcommerceSubjectChange,
    EcommerceSubjectChangeRejection,
):
    _model.__module__ = f"{__package__}.responses"
