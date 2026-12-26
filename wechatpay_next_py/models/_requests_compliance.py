"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import TypedDict


class InactiveVerificationCreateParams(TypedDict):
    """InactiveVerificationCreateParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    sub_mchid: str


class InactiveVerificationGetParams(TypedDict):
    """InactiveVerificationGetParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        verification_id: 微信支付生成的商户核验单号。必填，最多 32 个字符。
    """

    sub_mchid: str
    verification_id: str


for _model in (
    InactiveVerificationCreateParams,
    InactiveVerificationGetParams,
):
    _model.__module__ = f"{__package__}.requests"
