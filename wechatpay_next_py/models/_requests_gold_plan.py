"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class GoldPlanChangeParams(TypedDict):
    """GoldPlanChangeParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        operation_type: 本次申请执行的操作类型。必填。
        operation_pay_scene: 未指定时仅对 JSAPI 生效。选填。
    """

    sub_mchid: str
    operation_type: Literal["OPEN", "CLOSE"]
    operation_pay_scene: NotRequired[
        Literal["JSAPI_AND_MINIPROGRAM", "JSAPI", "MINIPROGRAM"]
    ]


class GoldPlanReceiptParams(TypedDict):
    """GoldPlanReceiptParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        operation_type: 本次申请执行的操作类型。必填。
    """

    sub_mchid: str
    operation_type: Literal["OPEN", "CLOSE"]


class GoldPlanFilterParams(TypedDict):
    """GoldPlanFilterParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        advertising_industry_filters: 传入 1 至 3 项会覆盖原标签，清空请在商户平台操作。必填。
    """

    sub_mchid: str
    advertising_industry_filters: list[
        Literal[
            "E_COMMERCE",
            "LOVE_MARRIAGE",
            "POTOGRAPHY",
            "EDUCATION",
            "FINANCE",
            "TOURISM",
            "SKINCARE",
            "FOOD",
            "SPORT",
            "JEWELRY_WATCH",
            "HEALTHCARE",
            "BUSSINESS",
            "PARENTING",
            "CATERING",
            "RETAIL",
            "SERVICES",
            "LAW",
            "ESTATE",
            "TRANSPORTATION",
            "ENERGY_SAVING",
            "SECURITY",
            "BUILDING_MATERIAL",
            "COMMUNICATION",
            "MERCHANDISE",
            "ASSOCIATION",
            "COMMUNITY",
            "ONLINE_AVR",
            "WE_MEDIA",
            "CAR",
            "SOFTWARE",
            "GAME",
            "CLOTHING",
            "INDUSTY",
            "AGRICULTURE",
            "PUBLISHING_MEDIA",
            "HOME_DIGITAL",
        ]
    ]


class GoldPlanOpenAdsParams(TypedDict):
    """GoldPlanOpenAdsParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        advertising_industry_filters: 传入 1 至 3 项会覆盖原标签，清空请在商户平台操作。选填。
    """

    sub_mchid: str
    advertising_industry_filters: NotRequired[
        list[
            Literal[
                "E_COMMERCE",
                "LOVE_MARRIAGE",
                "POTOGRAPHY",
                "EDUCATION",
                "FINANCE",
                "TOURISM",
                "SKINCARE",
                "FOOD",
                "SPORT",
                "JEWELRY_WATCH",
                "HEALTHCARE",
                "BUSSINESS",
                "PARENTING",
                "CATERING",
                "RETAIL",
                "SERVICES",
                "LAW",
                "ESTATE",
                "TRANSPORTATION",
                "ENERGY_SAVING",
                "SECURITY",
                "BUILDING_MATERIAL",
                "COMMUNICATION",
                "MERCHANDISE",
                "ASSOCIATION",
                "COMMUNITY",
                "ONLINE_AVR",
                "WE_MEDIA",
                "CAR",
                "SOFTWARE",
                "GAME",
                "CLOTHING",
                "INDUSTY",
                "AGRICULTURE",
                "PUBLISHING_MEDIA",
                "HOME_DIGITAL",
            ]
        ]
    ]


class GoldPlanCloseAdsParams(TypedDict):
    """GoldPlanCloseAdsParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    sub_mchid: str


for _model in (
    GoldPlanChangeParams,
    GoldPlanReceiptParams,
    GoldPlanFilterParams,
    GoldPlanOpenAdsParams,
    GoldPlanCloseAdsParams,
):
    _model.__module__ = f"{__package__}.requests"
