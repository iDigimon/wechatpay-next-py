"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class BrandAuthority(Response):
    """BrandAuthority 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返。
        authorization_type: 全托管或部分授权。必返。
        authorization_product: 当前生效的已授权产品列表。可省略。
        update_time: 平台记录的最近权限更新时间。必返。
    """

    brand_id: str
    authorization_type: Literal[
        "AUTHORIZATION_TYPE_HOSTING", "AUTHORIZATION_TYPE_PARTLY"
    ]
    authorization_product: Optional[
        list[
            Literal[
                "BRAND_PRODUCT_AUTHORITY_MERCHANT_CARD",
                "BRAND_PRODUCT_AUTHORITY_CARD_LINK",
                "BRAND_PRODUCT_AUTHORITY_PRODUCT_COUPON",
                "BRAND_PRODUCT_AUTHORITY_SHAKE_COUPON",
                "BRAND_PRODUCT_AUTHORITY_BRAND_PAY_GIFT",
                "BRAND_PRODUCT_AUTHORITY_BRAND_STORE",
                "BRAND_PRODUCT_AUTHORITY_PAYMENT_MERCHANT_MANAGE",
                "BRAND_PRODUCT_AUTHORITY_APPID_MANAGE",
                "BRAND_PRODUCT_AUTHORITY_FINDER_MANAGE",
                "BRAND_PRODUCT_AUTHORITY_CATEGORY_MANAGE",
                "BRAND_PRODUCT_AUTHORITY_MULTI_DISCOUNT",
            ]
        ]
    ] = None
    update_time: str


for _model in (BrandAuthority,):
    _model.__module__ = f"{__package__}.responses"
