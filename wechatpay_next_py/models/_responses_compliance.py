"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class InactiveVerificationCreated(Response):
    """InactiveVerificationCreated 响应字段.

    Attributes:
        verification_id: 受理后请保存核实单号并查询终态。必返，最多 32 个字符。
    """

    verification_id: str


class InactiveVerification(Response):
    """InactiveVerification 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        verification_id: 微信支付生成的商户核验单号。必返，最多 32 个字符。
        state: PROCESSING 核实中，SUCCESS 成功，FAIL 失败。未知状态须人工确认。必返。
        fail_reason: 失败时返回 MATERIALS_ABNORMAL 或 PROCESS_TIMEOUT。可省略。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        finish_time: 该笔业务处理完毕的时间。可省略。
    """

    sub_mchid: str
    verification_id: str
    state: str
    fail_reason: Optional[str] = None
    create_time: str
    finish_time: Optional[str] = None


for _model in (
    InactiveVerificationCreated,
    InactiveVerification,
):
    _model.__module__ = f"{__package__}.responses"
