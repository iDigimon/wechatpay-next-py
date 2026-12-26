"""x402 支付要求与普通下单结果的字段契约."""

import json
import re
from typing import Literal
from urllib.parse import parse_qs, urlsplit

from pydantic import ConfigDict, TypeAdapter, ValidationError, with_config
from typing_extensions import TypedDict

from .._generated.x402 import ROUTE
from ..exceptions import RequestError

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


_ADAPTER = TypeAdapter(PaymentRequired)


def _valid_text(value: str) -> bool:
    return (
        bool(value.strip())
        and len(value) <= ROUTE["maxLength"]
        and re.search(r"[\x00-\x1f\x7f-\x9f\ud800-\udfff]", value) is None
    )


def _valid_pay_data(data: PayData) -> bool:
    value = data["value"]
    if (
        not re.fullmatch("[!-~]+", value)
        or "\\" in value
        or "#" in value
        or data["type"] not in ROUTE["payDataTypes"]
    ):
        return False
    if data["type"] == "prepay_id":
        return "://" not in value
    url = urlsplit(value)
    if data["type"] == "code_url":
        if not re.fullmatch(
            r"weixin://(?:wxpay|pay\.weixin\.qq\.com|pay\.wechatpay\.cn)/bizpayurl(?:/up)?\?.+",
            value,
        ) or re.search(r"%(?![a-fA-F0-9]{2})", value):
            return False
        query = parse_qs(url.query, keep_blank_values=True)
        tokens = query.get("pr", []) + query.get("sr", [])
        return len(tokens) == 1 and bool(tokens[0].strip())
    return (
        value.startswith("https://")
        and bool(url.hostname)
        and url.username is None
        and url.password is None
        and (url.port is None or url.port > 0)
        and url.path.startswith("/")
    )


def preorder_body(payment_required: PaymentRequired, now: int) -> tuple[bytes, int]:
    """生成一次签名和发送共用的请求字节，返回凭证到期秒数."""
    try:
        data = _ADAPTER.validate_python(payment_required)
        limit = ROUTE["maxLength"]
        for index, item in enumerate(data["pay_items"]):
            length = len(item["pay_data"]["value"])
            if length > limit:
                raise RequestError(
                    f"x402 payment_required.pay_items[{index}].pay_data.value "
                    f"长度为 {length} 个字符，最多 {limit} 个字符，请勿截断支付信息"
                )
        expires = data["expires_at"]
        if (
            data["pay_type"] == ROUTE["payType"]
            and data["pay_mode"] == ROUTE["payMode"]
            and re.fullmatch("[1-9][0-9]{0,11}", expires)
            and now < int(expires) <= now + ROUTE["ttlSeconds"]
            and _valid_text(data["skill_info"]["skill_id"])
            and _valid_text(data["skill_info"]["skill_version"])
            and data["pay_items"]
            and all(
                _valid_text(item["product_id"]) and _valid_pay_data(item["pay_data"])
                for item in data["pay_items"]
            )
        ):
            body = json.dumps(
                {"payment_required": data}, ensure_ascii=False, separators=(",", ":")
            ).encode()
            return body, int(expires)
    except (ValidationError, ValueError):
        pass
    raise RequestError("x402 payment_required 无效")
