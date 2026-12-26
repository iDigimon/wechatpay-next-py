"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional, Union

from . import Response


class SubApplicationCreated(Response):
    """SubApplicationCreated 响应字段.

    Attributes:
        applyment_id: 微信支付申请单号。超过安全整数范围时使用十进制字符串。必返。
    """

    applyment_id: Union[int, str]


class SubApplicationAuditDetail(Response):
    """SubApplicationAuditDetail 响应字段.

    Attributes:
        field: 申请资料字段名。必返，最多 1024 个字符。
        field_name: 申请资料字段名称。必返，最多 1024 个字符。
        reject_reason: 资料驳回原因。必返，最多 1024 个字符。
    """

    field: str
    field_name: str
    reject_reason: str


class SubApplication(Response):
    """SubApplication 响应字段.

    Attributes:
        business_code: 服务商提交时使用的业务申请编号。必返，最多 124 个字符。
        applyment_id: 微信支付申请单号。超过安全整数范围时使用十进制字符串。必返。
        sub_mchid: 待签约、开通权限中或已完成时返回的特约商户号。可省略。
        sign_url: 仅供超级管理员核对资料及签约的链接，请勿记录。必返，最多 256 个字符。
        applyment_state: 申请单状态。仅 APPLYMENT_STATE_FINISHED 表示入驻完成。必返。
        applyment_state_msg: 申请状态说明。必返，最多 1024 个字符。
        audit_detail: 申请被驳回时返回的资料审核详情。可省略。
    """

    business_code: str
    applyment_id: Union[int, str]
    sub_mchid: Optional[str] = None
    sign_url: str
    applyment_state: str
    applyment_state_msg: str
    audit_detail: Optional[list[SubApplicationAuditDetail]] = None


for _model in (
    SubApplicationCreated,
    SubApplicationAuditDetail,
    SubApplication,
):
    _model.__module__ = f"{__package__}.responses"
