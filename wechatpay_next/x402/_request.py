"""x402 请求校验和签名字节组装."""

import json
import re
from urllib.parse import parse_qs, urlsplit

from pydantic import TypeAdapter, ValidationError

from .._generated.x402 import ROUTE
from ..exceptions import RequestError
from .models import PayData, PaymentRequired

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
