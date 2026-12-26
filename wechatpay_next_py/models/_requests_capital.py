"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import NotRequired, TypedDict


class BankListParams(TypedDict):
    """BankListParams 请求字段.

    Attributes:
        offset: 从 0 开始，默认 0。选填。
        limit: 本次查询最大条数，传正整数。必填。
    """

    offset: NotRequired[int]
    limit: int


class BankBranchListParams(TypedDict):
    """BankBranchListParams 请求字段.

    Attributes:
        bank_alias_code: 微信支付分配的银行别名编码。必填。
        city_code: 微信支付城市编码，查询下一页时保持一致。必填。
        offset: 从 0 开始，默认 0。选填。
        limit: 本次查询最大条数，传正整数。必填。
    """

    bank_alias_code: str
    city_code: int
    offset: NotRequired[int]
    limit: int


for _model in (
    BankListParams,
    BankBranchListParams,
):
    _model.__module__ = f"{__package__}.requests"
