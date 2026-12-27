"""Validate nested wire fields before signing, with no implicit coercion."""

import ipaddress
import json
import re
from datetime import date, datetime
from urllib.parse import urlsplit

from .._generated.rules import RULES
from ..exceptions import RequestError

_PATTERNS = {
    "appId": r"[A-Za-z0-9_-]{1,32}",
    "mchId": r"[0-9]{1,32}",
    "bankAliasCode": r"[0-9]{1,32}",
    "mchId64": r"[0-9]{1,64}",
    "orderNo": r"[A-Za-z0-9_|*-]{6,32}",
    "tradeNo": r"[A-Za-z0-9_|*-]{1,32}",
    "ecommerceTradeNo": r"[A-Za-z0-9_*-]{1,32}",
    "combineTradeNo": r"[A-Za-z0-9_|*-]{2,32}",
    "subsidyNo": r"[A-Za-z0-9_|*@-]+",
    "openingCode": r"[A-Za-z0-9_]{1,128}",
    "orderNo64": r"[A-Za-z0-9_*@-]{1,64}",
    "refundNo": r"[A-Za-z0-9_|*@-]{1,64}",
    "sharingNo": r"[A-Za-z0-9_|*@-]{1,64}",
    "transferBillNo": r"[A-Za-z0-9]{1,32}",
    "goodsId": r"[A-Za-z0-9_-]{1,32}",
    "mediaId": r"[A-Za-z0-9_-]{1,512}",
    "prepayId": r"[!-~]{1,64}",
    "complaintMediaId": r"[a-zA-Z0-9_+-]+={0,2}",
}
_INTS = {
    "integer": (-(2**63), 2**63 - 1),
    "int32": (-(2**31), 2**31 - 1),
    "uint": (0, 2**63 - 1),
    "positive": (1, 2**63 - 1),
    "positiveInt32": (1, 2**31 - 1),
    "papayDays": (1, 3),
}


def json_bytes(value) -> bytes:
    """Encode V3 JSON for byte limits, signing and transmission."""
    return json.dumps(
        value, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def _scalar(kind, limit, value, output=False):
    if kind in _INTS:
        low, high = _INTS[kind]
        if limit is not None:
            high = min(high, limit)
        return type(value) is int and low <= value <= high
    if kind in ("uint64", "int64Id"):
        if type(value) not in (str, int) or not re.fullmatch(
            r"0|[1-9][0-9]{0,19}", str(value)
        ):
            return False
        return 0 <= int(value) < 2**64 if kind == "uint64" else 0 < int(value) < 2**63
    if kind == "binary":
        return type(value) is bytes
    if kind == "mobilePlateColor":
        return (type(value) is int and 1 <= value <= 6) or value in (
            "BLUE",
            "YELLOW",
            "BLACK",
            "WHITE",
            "GREEN",
            "LIMEGREEN",
        )
    if kind in ("trueOnly", "boolean"):
        return type(value) is bool and (kind == "boolean" or value)
    if (
        type(value) is not str
        or not output
        and re.search(r"[\ud800-\udfff\U00010000-\U0010ffff]", value)
    ):
        return False
    if kind in _PATTERNS:
        return (kind != "complaintMediaId" or len(value) <= 256) and re.fullmatch(
            _PATTERNS[kind], value
        )
    if kind == "bytes":
        return len(value.encode()) <= limit
    if limit is not None and len(value) > limit:
        return False
    if kind in ("text", "string"):
        return kind == "string" or bool(value.strip())
    if kind in ("papayContractId", "complaintId"):
        return (
            0 < len(value) <= (32 if kind == "papayContractId" else 64)
            and value.strip() == value
            and value not in (".", "..")
            and not re.search(r"[/\\\x00-\x1f\x7f]", value)
        )
    if kind == "ip":
        return bool(ipaddress.ip_address(value))
    if kind == "dateTime":
        if not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
            value,
        ):
            return False
        return bool(
            datetime.fromisoformat(
                re.sub(r"\.[0-9]+", "", value).replace("Z", "+00:00")
            )
        )
    if kind == "url":
        url = urlsplit(value)
        return (
            url.scheme == "https"
            and url.hostname
            and url.username is None
            and not re.search(r"[?#\\\s\x00-\x1f]", value)
            and url.port != 0
        )
    return False


def _convert(rule, value, path, empty=False, output=False):
    if (isinstance(rule, str) and rule.endswith("[]")) or (
        isinstance(rule, list) and isinstance(rule[0], list)
    ):
        if type(value) is not list or not (empty or value):
            raise RequestError(path)
        item = rule[0] if isinstance(rule, list) else rule[:-2]
        return [_convert(item, child, path + "[]", output=output) for child in value]
    if isinstance(rule, list):
        valid = type(value) is str and value in rule
    elif rule in RULES:
        if output and value is None:
            # Optional response objects may be omitted, not sent as JSON null.
            raise RequestError(f"invalid value for {path}")
        return value if output else validate(rule, value)
    else:
        kind, _, limit = rule.partition(":")
        try:
            valid = _scalar(kind, int(limit) if limit else None, value, output)
        except (ValueError, TypeError, OverflowError):
            valid = False
    if not valid:
        raise RequestError(f"invalid value for {path}")
    return value


def _dependencies(shape, values, name):
    def require(condition, key):
        if not condition:
            raise RequestError(f"invalid combination in {name}: {key}")

    if "$oneOf" in shape:
        options = shape["$oneOf"]
        require(sum(k in values for k in options) == 1, "|".join(options))
    if "$anyOf" in shape:
        options = shape["$anyOf"]
        require(any(k in values for k in options), "|".join(options))
    for key, required in shape.get("$dependentRequired", {}).items():
        if key in values:
            for dependency in required:
                require(dependency in values, dependency)
    for key, other in shape.get("$paired", {}).items():
        require((key in values) == (other in values), key)
    if "$requires" in shape:
        rule = shape["$requires"]
        child = values.get(rule["parent"])
        if isinstance(child, list):
            active = any(row.get(rule["key"]) == rule["equals"] for row in child)
        else:
            active = isinstance(child, dict) and rule["key"] in child
        require(not active or rule["required"] in values, rule["required"])
    if "$onlyIfTrue" in shape:
        rule = shape["$onlyIfTrue"]
        require(
            rule["field"] not in values or values.get(rule["flag"]) is True,
            rule["flag"],
        )
    if "$when" in shape:
        rule = shape["$when"]
        for key in rule["required"]:
            require(
                (values.get(rule["field"]) == rule["equals"]) == (key in values), key
            )
    for rule in shape.get("$requiredIf", []):
        if values.get(rule["field"]) == rule["equals"]:
            require(rule["required"] in values, rule["required"])
        else:
            require(
                not any(key in values for key in rule.get("optional", [])),
                rule["field"],
            )


def validate(name: str, data: dict) -> dict:
    """Return an independent request snapshot with normalized protocol aliases."""
    if type(data) is not dict:
        raise RequestError(f"expected {name} object")
    shape = RULES[name]
    fields = {}
    known = set()
    for field, rule in shape.items():
        if field.startswith("$"):
            continue
        key = field.rstrip("?")
        known.add(key)
        alias = key
        if key == "from" and "from_" in data:
            if key in data:
                raise RequestError("duplicate from field")
            alias = "from_"
            known.add(alias)
        if alias not in data:
            if field.endswith("?"):
                continue
            raise RequestError(f"missing {name}.{key}")
        empty = (name, key) in {
            ("ProductCouponUpdateParams", "available_product_no_list"),
            ("BrandCardCreateParams", "service_list"),
        }
        fields[key] = _convert(rule, data[alias], f"{name}.{key}", empty)
    if not known.issuperset(data):
        raise RequestError(f"unknown field in {name}")
    _dependencies(shape, fields, name)
    limit = shape.get("$maxJsonBytes")
    if limit is not None and len(json_bytes(fields)) > limit:
        raise RequestError(f"{name} exceeds {limit} UTF-8 bytes")
    if name.endswith("RefundRequestAmount"):
        if fields["refund"] > fields["total"]:
            raise RequestError("refund exceeds total")
        if "from" in fields:
            sources = fields["from"]
            if (
                len({s["account"] for s in sources}) != len(sources)
                or sum(s["amount"] for s in sources) != fields["refund"]
            ):
                raise RequestError("inconsistent refund sources")
    if "bill_date" in fields:
        try:
            date.fromisoformat(fields["bill_date"])
            if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", fields["bill_date"]):
                raise ValueError
        except ValueError:
            raise RequestError("invalid bill_date") from None
    return fields


def check_response_fields(name: str, data: dict) -> None:
    """Check additional wire constraints while preserving unknown response keys."""
    try:
        for field, rule in RULES[name].items():
            key = field.rstrip("?")
            if not key.startswith("$") and key in data:
                _convert(rule, data[key], key, empty=True, output=True)
    except RequestError:
        raise ValueError("invalid response field") from None
