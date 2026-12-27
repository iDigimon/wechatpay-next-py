"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class Payer(TypedDict):
    """Payer 请求字段.

    Attributes:
        openid: 付款人在下单 AppID 下的 OpenID。必填，最多 128 个字符。
    """

    openid: str


class SettleInfo(TypedDict):
    """SettleInfo 请求字段.

    Attributes:
        profit_sharing: 是否按分账订单处理，启用后须另行分账或解冻。选填。
    """

    profit_sharing: NotRequired[bool]


class RefundSource(TypedDict):
    """RefundSource 请求字段.

    Attributes:
        account: 承担退款金额的商户资金账户类型。必填。
        amount: 该账户的退款出资金额，单位为分。必填。
    """

    account: Literal["AVAILABLE", "UNAVAILABLE"]
    amount: int


class H5Info(TypedDict):
    """H5Info 请求字段.

    Attributes:
        type: 按实际 H5 使用场景填写。必填。
        app_name: H5 支付场景中的应用或网站名称。选填，最多 64 个字符。
        app_url: H5 支付对应的网站地址。选填，最多 128 个字符。
        bundle_id: iOS 应用的 Bundle ID。选填，最多 128 个字符。
        package_name: Android 应用包名。选填，最多 128 个字符。
    """

    type: Literal["Wap", "iOS", "Android"]
    app_name: NotRequired[str]
    app_url: NotRequired[str]
    bundle_id: NotRequired[str]
    package_name: NotRequired[str]


class CombineAmount(TypedDict):
    """CombineAmount 请求字段.

    Attributes:
        total_amount: 商品单标价总额，单位为分。必填。
        currency: 金额币种，境内人民币使用 CNY。必填。
    """

    total_amount: int
    currency: Literal["CNY"]


class EcommerceSettleInfo(TypedDict):
    """EcommerceSettleInfo 请求字段.

    Attributes:
        profit_sharing: 指定分账后才可传补差金额。选填。
        subsidy_amount: 本单最大补差金额，单位分。仅在 profit_sharing 为 true 时可填写。合单在每个商品单指定。选填，范围 1 至 500000。
    """

    profit_sharing: NotRequired[bool]
    subsidy_amount: NotRequired[int]


for _model in (
    Payer,
    SettleInfo,
    RefundSource,
    H5Info,
    CombineAmount,
    EcommerceSettleInfo,
):
    _model.__module__ = f"{__package__}.requests"
