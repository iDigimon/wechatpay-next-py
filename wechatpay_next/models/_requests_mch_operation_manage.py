"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import TypedDict


class SubMerchantLimitationsParams(TypedDict):
    """SubMerchantLimitationsParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    sub_mchid: str


for _model in (SubMerchantLimitationsParams,):
    _model.__module__ = f"{__package__}.requests"
