"""Generated business models. Edit spec/models.json to regenerate."""

from . import Response


class GoldPlanMerchant(Response):
    """GoldPlanMerchant 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
    """

    sub_mchid: str


for _model in (GoldPlanMerchant,):
    _model.__module__ = f"{__package__}.responses"
