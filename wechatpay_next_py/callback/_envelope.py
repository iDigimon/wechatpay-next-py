"""Verify notification structure and authenticate the encrypted resource."""

from __future__ import annotations

import base64
import json
import re
from datetime import datetime
from typing import Any, NoReturn

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from .._generated.events import EVENTS
from ..exceptions import ResponseError

_EVENT_MAP = {(r["scenario"], r["event"]): r for r in EVENTS}
_EVENT_MAP.update(
    {
        ("partner_invoice", r["event"]): r
        for r in EVENTS
        if r["scenario"].startswith("partner_invoice_")
    }
)


def _unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError
    return value


def _invalid_number(_: str) -> NoReturn:
    raise ValueError


def _object(raw: bytes) -> dict[str, Any]:
    value = json.loads(
        raw.decode("utf-8"), object_pairs_hook=_unique, parse_constant=_invalid_number
    )
    if not isinstance(value, dict):
        raise ValueError
    return value


def _timestamp(value: str, compact: bool) -> bool:
    if compact and re.fullmatch(r"[0-9]{14}", value):
        datetime.strptime(value, "%Y%m%d%H%M%S")
        return True
    if len(value) > 32 or not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
        r"(?:\.[0-9]+)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
        value,
    ):
        return False
    datetime.fromisoformat(re.sub(r"\.[0-9]+", "", value).replace("Z", "+00:00"))
    return True


def _envelope(rule: dict, data: dict) -> None:
    scenario = rule["scenario"]
    invoice = scenario.startswith("partner_invoice_")
    compact = invoice or scenario.endswith("medical_payment")
    legacy = scenario == "partner_legacy_violation"
    max_id = 32 if invoice or legacy else 64 if compact else 36
    max_summary = (
        16 if rule["original"] == "refund" and scenario != "traffic_refund" else 64
    )
    summary = data.get("summary", "" if compact else None)
    if (
        not isinstance(data["id"], str)
        or not data["id"].strip()
        or len(data["id"]) > max_id
        or not _timestamp(data["create_time"], compact or legacy)
        or not isinstance(summary, str)
        or len(summary) > max_summary
        or (legacy and not summary.strip())
        or (scenario == "partner_parking_fee" and summary != "停车缴费查询交易信息")
        or (
            data["resource_type"] != "encrypt-resource"
            and not (invoice and data["resource_type"] == "encryptresource")
        )
        or not isinstance(data["resource"], dict)
    ):
        raise ValueError


def _decrypt(rule: dict, resource: dict, key: bytes) -> dict:
    scenario = rule["scenario"]
    original = rule["original"]
    if "original_type" in resource:
        allowed = [original]
        if "originalAlias" in rule:
            allowed.append(rule["originalAlias"])
        if resource["original_type"] not in allowed:
            raise ValueError
    elif not rule.get("optionalOriginal"):
        raise ValueError
    nonce = resource["nonce"].encode("utf-8")
    associated = resource.get("associated_data", "")
    ciphertext = resource["ciphertext"]
    nonce_limit = 12
    if original == "discount_card" or scenario.endswith("traffic_refund"):
        nonce_limit = 32
    elif (
        original in ("mch_payment", "complaint", "coupon")
        or scenario.startswith(
            ("partner_ecommerce_", "partner_brand_", "partner_invoice_")
        )
        or scenario.removeprefix("partner_").startswith(
            (
                "mobile_plus_",
                "pay_score_",
                "parking_",
                "medical_payment",
                "legacy_violation",
                "delivery_plan",
                "product_coupon",
            )
        )
    ):
        nonce_limit = 16
    if (
        resource["algorithm"] != "AEAD_AES_256_GCM"
        or not resource["nonce"].strip()
        or not 12 <= len(nonce) <= nonce_limit
        or not isinstance(ciphertext, str)
        or len(ciphertext) > 1048576
        or not isinstance(associated, str)
        or (original == "highway_mobile_plus" and associated != original)
        or (
            "associated_data" in resource
            and original in ("point_coupon", "sync_user_point")
            and associated != original
        )
        or (
            len(associated) > 16
            and original != "highway_mobile_plus"
            and not (
                scenario == "partner_product_coupon"
                and associated == "product_coupon_sp"
            )
        )
    ):
        raise ValueError
    encrypted = base64.b64decode(ciphertext, validate=True)
    if len(encrypted) <= 16 or base64.b64encode(encrypted).decode() != ciphertext:
        raise ValueError
    return _object(AESGCM(key).decrypt(nonce, encrypted, associated.encode("utf-8")))


def decode_verified(scenario: str, body: bytes, key: bytes) -> tuple[dict, dict, dict]:
    """Decode an already signature-verified notification expected by this endpoint."""
    try:
        envelope = _object(body)
        rule = _EVENT_MAP[scenario, envelope["event_type"]]
        _envelope(rule, envelope)
        return rule, envelope, _decrypt(rule, envelope["resource"], key)
    except (
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        InvalidTag,
        RecursionError,
    ):
        raise ResponseError("Invalid or undecryptable notification") from None
