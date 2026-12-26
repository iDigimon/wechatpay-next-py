"""Local WeChat Pay identifiers, payment status and reconciliation helpers."""

import hashlib
import re
from typing import Any, Mapping, Optional, Union
from urllib.parse import unquote

from pydantic import BaseModel

from .exceptions import RequestError

_Record = Union[Mapping[str, Any], BaseModel]


def complaint_image_id(url: str) -> Optional[str]:
    """Return a complaint media ID from an official URL, or None for other URLs."""
    if not isinstance(url, str) or len(url) > 512:
        return None
    match = re.fullmatch(
        r"https://api2?\.mch\.weixin\.qq\.com/v3/merchant-service/images/((?:[A-Za-z0-9_+-]|%2[Bb])+(?:=|%3[Dd]){0,2})",
        url,
    )
    if match is None:
        return None
    media_id = unquote(match[1])
    return media_id if len(media_id) <= 256 else None


def medical_id_digest(card_type: str, card_number: str) -> str:
    """Compute the medical payment identity digest before SDK field encryption.

    Args:
        card_type: WeChat Pay medical identity type.
        card_number: Original document number, including a possible check digit.

    Returns:
        Lowercase identity digest for payer.id_digest or relative.id_digest.

    Raises:
        RequestError: Unsupported identity type or invalid identifier format.
    """
    from ._generated.rules import RULES

    if (
        card_type not in RULES["MedicalIdentity"]["card_type"]
        or not isinstance(card_number, str)
        or not card_number
        or re.search(r"[\s\x00-\x1f\x7f-\x9f\ud800-\udfff]", card_number)
    ):
        raise RequestError("invalid medical identity")
    number = card_number.upper()
    if card_type == "ID_CARD":
        if re.fullmatch("[0-9]{15}", number):
            number = number[:6] + "19" + number[6:]
            weights = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
            check = sum(int(n) * w for n, w in zip(number, weights)) % 11
            number += "10X98765432"[check]
        if not re.fullmatch("[0-9]{17}[0-9X]", number):
            raise RequestError("invalid identity number format")
    return hashlib.md5(number.encode(), usedforsecurity=False).hexdigest()


def is_known_trade_state(value: str) -> bool:
    """Identify currently modeled order states, retaining unknown values elsewhere."""
    return value in (
        "SUCCESS",
        "REFUND",
        "NOTPAY",
        "CLOSED",
        "REVOKED",
        "USERPAYING",
        "PAYERROR",
    )


def is_known_refund_status(value: str) -> bool:
    """Identify currently modeled refund statuses."""
    return value in ("SUCCESS", "CLOSED", "PROCESSING", "ABNORMAL")


def _mapping(value: _Record) -> Mapping[str, Any]:
    if isinstance(value, BaseModel):
        return value.model_dump(by_alias=True, exclude_unset=True)
    return value


def is_paid_transaction(order: _Record) -> bool:
    """Check payment state and amount, leaving local order reconciliation to the caller."""
    data = _mapping(order)
    number = data.get("transaction_id")
    amount = data.get("amount")
    return (
        data.get("trade_state") == "SUCCESS"
        and isinstance(number, str)
        and bool(number.strip())
        and isinstance(amount, Mapping)
        and type(amount.get("total")) is int
        and amount["total"] > 0
        and amount.get("currency") == "CNY"
    )


def _sources(items, refund):
    if not isinstance(items, list) or not items:
        return None
    accounts = {}
    for item in items:
        if not isinstance(item, Mapping):
            return None
        key, amount = item.get("account"), item.get("amount")
        if (
            not isinstance(key, str)
            or not key
            or key in accounts
            or type(amount) is not int
            or amount < 0
        ):
            return None
        accounts[key] = amount
    return accounts if sum(accounts.values()) == refund else None


def matches_refund_amount(expected: _Record, actual: _Record) -> bool:
    """Compare refund amounts and, when present on both sides, account allocations.

    Args:
        expected: Amount from the locally stored request, with currency.
        actual: Authenticated amount from the refund response.

    Returns:
        Whether amounts and currencies agree. Also check the order and refund IDs.
    """
    left, right = _mapping(expected), _mapping(actual)
    for data in (left, right):
        if (
            type(data.get("total")) is not int
            or type(data.get("refund")) is not int
            or not 0 < data["refund"] <= data["total"]
            or data.get("currency") != "CNY"
        ):
            return False
    if any(left[key] != right[key] for key in ("total", "refund", "currency")):
        return False
    accounts = []
    for data in (left, right):
        if "from" in data or "from_" in data:
            items = data.get("from", data.get("from_"))
            account = _sources(items, data["refund"])
            if account is None:
                return False
            accounts.append(account)
    return len(accounts) < 2 or accounts[0] == accounts[1]
