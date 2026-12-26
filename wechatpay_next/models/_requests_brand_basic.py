"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import TypedDict


class BrandAuthorityParams(TypedDict):
    """BrandAuthorityParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填。
    """

    brand_id: str


for _model in (BrandAuthorityParams,):
    _model.__module__ = f"{__package__}.requests"
