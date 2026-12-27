"""从 spec/x402.json 生成的 x402 支付信息类型."""

from typing import Literal

from pydantic import ConfigDict, with_config
from typing_extensions import TypedDict

_CONFIG = ConfigDict(extra="forbid", strict=True)


@with_config(_CONFIG)
class SkillInfo(TypedDict):
    """SkillHub 上的技能标识.

    Attributes:
        skill_id: 技能定义中的名称。
        skill_version: 技能版本。
    """

    skill_id: str
    skill_version: str


@with_config(_CONFIG)
class PayData(TypedDict):
    """从普通微信支付下单结果提取的原始支付信息.

    Attributes:
        type: 预支付标识、Native 链接或 H5 链接。
        value: 原单返回的完整字段值。
    """

    type: Literal["prepay_id", "code_url", "h5_url"]
    value: str


@with_config(_CONFIG)
class PayItem(TypedDict):
    """待支付商品.

    Attributes:
        product_id: SkillHub 产品标识。
        pay_data: 对应普通下单结果中的支付信息。
    """

    product_id: str
    pay_data: PayData


@with_config(_CONFIG)
class PaymentRequired(TypedDict):
    """请求用户授权和付款.

    Attributes:
        skill_info: 技能名称与版本。
        pay_type: 商品支付。
        pay_mode: 授权并支付。
        expires_at: 未来 15 分钟内的 Unix 秒数字符串。
        pay_items: 至少一项已取得下单结果的商品。
    """

    skill_info: SkillInfo
    pay_type: Literal["GOODS_PAY"]
    pay_mode: Literal["AUTH_AND_PAY"]
    expires_at: str
    pay_items: list[PayItem]
