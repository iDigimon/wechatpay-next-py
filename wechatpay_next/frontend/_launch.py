"""Helpers for medical insurance, Pay Score, brand membership and coupon launches."""

from __future__ import annotations

import base64
import re
from datetime import datetime, timezone
from typing import Any, Mapping, Optional
from urllib.parse import quote

from ..exceptions import RequestError


def encoded(value: str) -> str:
    """Use the same safe characters as JavaScript encodeURIComponent."""
    return quote(value, safe="~()*!.'-_")


def app_id_valid(value: object) -> bool:
    """Check the local AppID format before composing client parameters."""
    return isinstance(value, str) and bool(re.fullmatch("[A-Za-z0-9_-]{1,32}", value))


def printable(value: object, maximum: int) -> bool:
    """Require a nonempty, visible ASCII token."""
    return (
        isinstance(value, str)
        and len(value) <= maximum
        and bool(re.fullmatch("[!-~]+", value))
    )


def medical_payment_launch(
    *,
    channel: str,
    mix_trade_no: str,
    mix_pay_type: str,
    appid: Optional[str] = None,
    payment: Optional[Mapping[str, str]] = None,
) -> dict[str, str]:
    """Build requestMedicalInsurancePay parameters for a mixed order.

    Prefer client.frontend.medical_payment for this client's verified orders.
    Pass existing signed fields for CASH_ONLY or CASH_AND_INSURANCE.
    INSURANCE_ONLY requires no ordinary payment. Supply appid only for jsapi.
    Invalid fields raise RequestError. This checks the signature format only.
    """
    if not printable(mix_trade_no, 256) or channel not in ("jsapi", "miniapp"):
        raise RequestError("Invalid medical payment channel or mix_trade_no")
    result = {"mixTradeNo": mix_trade_no}
    if channel == "jsapi" and appid is not None and app_id_valid(appid):
        result["appid"] = appid
    elif channel == "jsapi" or appid is not None:
        raise RequestError("Invalid medical payment appid")
    if mix_pay_type == "INSURANCE_ONLY" and payment is None:
        return result
    if mix_pay_type not in ("CASH_ONLY", "CASH_AND_INSURANCE") or not isinstance(
        payment, Mapping
    ):
        raise RequestError("Invalid medical payment combination")
    signed = dict(payment)
    if channel == "jsapi" and signed.pop("appId", None) != appid:
        raise RequestError("Medical payment AppID mismatch")
    try:
        if (
            set(signed) != {"timeStamp", "nonceStr", "package", "signType", "paySign"}
            or not re.fullmatch("[1-9][0-9]{9}", signed["timeStamp"])
            or not printable(signed["nonceStr"], 32)
            or not re.fullmatch("prepay_id=[!-~]{1,64}", signed["package"])
            or signed["signType"] != "RSA"
            or not isinstance(signed["paySign"], str)
            or len(signed["paySign"]) != 344
            or len(base64.b64decode(signed["paySign"], validate=True)) != 256
        ):
            raise ValueError
    except (TypeError, ValueError):
        raise RequestError("Invalid medical payment fields") from None
    return {**result, **signed}


def pay_score_confirm_launch(*, channel: str, package: str) -> dict[str, Any]:
    """Build a Pay Score confirmation launch or raise RequestError for an invalid order package or channel."""
    if not isinstance(package, str) or not re.fullmatch(
        "[A-Za-z0-9_-]{1,300}", package
    ):
        raise RequestError("Invalid Pay Score package")
    base = {"businessType": "wxpayScoreUse"}
    if channel == "jsapi":
        return {**base, "queryString": f"package={package}"}
    if channel == "app":
        return {
            **base,
            "query": f"package={package}",
            "extInfo": '{"miniProgramType":0}',
        }
    if channel == "miniapp":
        return {**base, "extraData": {"package": package}}
    if channel == "miniapp_legacy":
        return {
            "appId": "wxd8f3793ea3b935b8",
            "path": "pages/use/use",
            "extraData": {"package": package},
        }
    raise RequestError("Invalid Pay Score launch channel")


def brand_member_attach(
    *, cell: str, card_id: str, attach: str = "", user_card_code: Optional[str] = None
) -> str:
    """Append bracketed member values to order attach, rejecting collisions with RequestError."""
    if (
        not isinstance(attach, str)
        or re.search(
            r"[\x00-\x1f\x7f-\x9f\ud800-\udfff]|(?:^|&)(?:cell|card_id|user_card_code)=",
            attach,
        )
        or not isinstance(cell, str)
        or not re.fullmatch(
            r"[0-9]{1,5}(?:_[^_&\[\]\s\x00-\x1f\x7f-\x9f\ud800-\udfff]+)*", cell
        )
    ):
        raise RequestError("Invalid member attach or cell")
    for key in [card_id] if user_card_code is None else [card_id, user_card_code]:
        if (
            not printable(key, 32)
            or key in (".", "..")
            or re.search(r"[&\[\]/\\]", key)
        ):
            raise RequestError("Invalid member card ID or code")
    sep = "" if not attach or attach.endswith("&") else "&"
    result = f"{attach}{sep}cell=[{cell}]&card_id=[{card_id}]"
    if user_card_code is not None:
        result += f"&user_card_code=[{user_card_code}]"
    if len(result) > 128:
        raise RequestError("Member attach exceeds 128 characters")
    return result


def brand_member_launch(*, token: str, expire_time: str) -> dict[str, str]:
    """Prepare a member card view or raise RequestError for an invalid or expired token."""
    try:
        if (
            not printable(token, 32)
            or not isinstance(expire_time, str)
            or "T" not in expire_time
        ):
            raise ValueError
        expires = datetime.fromisoformat(expire_time.replace("Z", "+00:00"))
        if expires <= datetime.now(timezone.utc):
            raise ValueError
    except (TypeError, ValueError):
        raise RequestError("Invalid or expired member token") from None
    return {
        "businessType": "wxpayCardMember",
        "queryString": f"token={encoded(token)}&scene=CARD_MEMBER",
    }


def product_coupon_receive_launch(*, token: str) -> dict[str, Any]:
    """Prepare a coupon claim view or raise RequestError for an invalid pre-issue token."""
    if not printable(token, 1024):
        raise RequestError("Invalid product coupon token")
    return {
        "businessType": "wxpayCouponUse",
        "extraData": {"action": "receiveCoupon", "token": token},
    }


def product_coupon_use_launch(
    *, coupon_code: str, stock_id: str, auth_state: str
) -> dict[str, Any]:
    """Prepare a coupon selector or raise RequestError for invalid IDs or login state."""
    if any(
        not isinstance(key, str) or not re.fullmatch("[A-Za-z0-9_-]{1,40}", key)
        for key in (coupon_code, stock_id)
    ) or auth_state not in ("verified", "invalidCredentials", "unauthenticated"):
        raise RequestError("Invalid product coupon parameters")
    return {
        "businessType": "wxpayCouponUse",
        "extraData": {
            "couponCode": coupon_code,
            "stockId": stock_id,
            "authState": auth_state,
        },
    }
