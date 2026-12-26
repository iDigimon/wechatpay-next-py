"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional, Union

from . import Response


class OpeningApplicationCreated(Response):
    """OpeningApplicationCreated 响应字段.

    Attributes:
        applyment_id: 微信支付分配的申请单编号。超出安全整数范围时原样返回十进制字符串。必返。
    """

    applyment_id: Union[int, str]


class OpeningApplication(Response):
    """OpeningApplication 响应字段.

    Attributes:
        applyment_state: 申请单审核进度。PASSED 后还须核实指定商户号的授权状态。必返。
        qrcode_data: 用于确认或授权的小程序码，Base64 编码，有效期 30 天。仅向经核实的经办人展示。可省略，最多 30000 个字符。
        reject_param: 审核驳回或冻结时涉及的字段名。可省略，最多 256 个字符。
        reject_reason: 审核驳回或冻结时的原因，可能包含个人信息，请勿记录到日志。可省略，最多 1024 个字符。
    """

    applyment_state: Literal[
        "APPLYMENT_STATE_EDITTING",
        "APPLYMENT_STATE_WAITTING_FOR_AUDIT",
        "APPLYMENT_STATE_WAITTING_FOR_CONFIRM_CONTACT",
        "APPLYMENT_STATE_WAITTING_FOR_CONFIRM_LEGALPERSON",
        "APPLYMENT_STATE_PASSED",
        "APPLYMENT_STATE_REJECTED",
        "APPLYMENT_STATE_FREEZED",
        "APPLYMENT_STATE_CANCELED",
    ]
    qrcode_data: Optional[str] = None
    reject_param: Optional[str] = None
    reject_reason: Optional[str] = None


class OpeningConfirmationState(Response):
    """OpeningConfirmationState 响应字段.

    Attributes:
        authorize_state: 仅 AUTHORIZE_STATE_AUTHORIZED 表示该商户号已授权。新申请还需核实申请单审核通过。必返。
    """

    authorize_state: Literal[
        "AUTHORIZE_STATE_UNAUTHORIZED", "AUTHORIZE_STATE_AUTHORIZED"
    ]


for _model in (
    OpeningApplicationCreated,
    OpeningApplication,
    OpeningConfirmationState,
):
    _model.__module__ = f"{__package__}.responses"
