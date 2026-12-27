"""Check the operation-specific V3 response echoes before generating either client."""

import json
import re
from datetime import date
from pathlib import Path

_TEXT_IDENTIFIERS = {
    "appId",
    "mchId",
    "mchId64",
    "string",
    "text",
    "bankAliasCode",
    "orderNo",
    "orderNo64",
    "complaintId",
    "refundNo",
    "tradeNo",
    "ecommerceTradeNo",
    "combineTradeNo",
    "subsidyNo",
    "openingCode",
    "sharingNo",
    "transferBillNo",
    "prepayId",
}

_SOURCE = Path(__file__).resolve().parents[1] / "spec" / "response-bindings.json"


def _unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate binding key {key}")
        result[key] = value
    return result


def _field(model, name):
    """Read a declared wire field with either presence policy."""
    if name in model:
        return model[name]
    return model.get(name + "?")


def _target(models, result, path, *, side="response"):
    """Resolve a wire path, requiring list markers exactly where declared."""
    if not re.fullmatch(r"(?:[A-Za-z_]\w*(?:\[\])?\.)*[A-Za-z_]\w*", path):
        raise ValueError(f"Invalid {side} binding path in {result}.{path}")
    parts = path.split(".")
    for part in parts[:-1]:
        rule = _field(models[result], part.removesuffix("[]"))
        if not isinstance(rule, str) or part.endswith("[]") != rule.endswith("[]"):
            raise ValueError(f"Invalid {side} parent in {result}.{path}")
        result = rule.removesuffix("[]")
        if result not in models:
            raise ValueError(f"Invalid {side} parent in {path}")
    return _field(models[result], parts[-1])


def _bind_sharing(op, req, res, rule):
    """Validate the receiver key and order state used for unordered allocations."""
    if (
        not isinstance(rule, dict)
        or rule.keys() != {"account", "state"}
        or rule["account"] not in ("account", "receiver_account")
        or rule["state"] not in ("state", "status")
        or not _field(res[op["result"]], rule["state"])
    ):
        raise ValueError(f"Invalid sharing declaration for {op['id']}")
    for models, name in ((req, op["params"]), (res, op["result"])):
        items = models[name].get("receivers")
        if not isinstance(items, str) or not items.endswith("[]"):
            raise ValueError(f"Missing sharing receivers in {name}")
        item = models.get(items[:-2], {})
        if (
            not isinstance(item.get("type"), list)
            or item.get(rule["account"]) != "text:64"
            or item.get("amount") != "positive"
            or (models is res and "result" not in item)
        ):
            raise ValueError(f"Invalid sharing receiver in {name}")
    op["sharing"] = rule


def bind_responses(ops, req, res):
    """Attach verified response path to request or client identity bindings by ID."""
    manifest = json.loads(
        _SOURCE.read_text(encoding="utf-8"), object_pairs_hook=_unique_fields
    )
    date.fromisoformat(manifest["checked"])
    pending = manifest["operations"]
    for op in ops:
        entry = pending.pop(op["id"], None)
        fields = entry["fields"] if entry else {}
        if entry and (
            not fields
            or not op["url"].removesuffix(".md").endswith("/v3/" + entry["doc"])
        ):
            raise ValueError(f"Check response binding source for {op['id']}")
        outputs = res.get(op["result"], {})
        if op["method"] == "GET":
            for name in re.findall(r"{(\w+)}", op["path"]):
                if _field(outputs, name) and fields.get(name) != name:
                    raise ValueError(f"Missing response binding for {op['id']}.{name}")
        numeric = []
        for path, source in fields.items():
            rule = _target(res, op["result"], path)
            if source in ("@mch_id", "@app_id"):
                original = "mchId" if source == "@mch_id" else "appId"
            elif isinstance(source, str) and "[]" not in source:
                original = _target(req, op["params"], source, side="request")
            else:
                raise ValueError(f"Invalid request binding for {op['id']}.{source}")
            if isinstance(rule, list) and rule and original == rule:
                # The two sides have the same closed set of wire values.
                continue
            if not isinstance(rule, str) or rule in res or rule.endswith("[]"):
                raise ValueError(f"Invalid response binding for {op['id']}.{path}")
            if (
                not isinstance(original, str)
                or original in req
                or original.endswith("[]")
            ):
                raise ValueError(f"Invalid request binding for {op['id']}.{source}")
            if rule in {"int64Id", "uint64"} and original == rule:
                numeric.append(path)
            elif rule in {"positive", "uint"} and original == rule:
                # Money is compared as integers only, without ID normalization.
                continue
            elif not all(
                value.partition(":")[0] in _TEXT_IDENTIFIERS
                for value in (original, rule)
            ):
                raise ValueError(f"Incompatible response binding for {op['id']}.{path}")
        if fields:
            op["responseBindings"] = fields
            if "sharing" in entry:
                _bind_sharing(op, req, res, entry["sharing"])
            if numeric:
                op["numericBindings"] = numeric
            if overrides := entry.get("overriddenBy"):
                for secondary, primary in overrides.items():
                    if (
                        not {secondary, primary} <= set(fields.values())
                        or primary in overrides
                    ):
                        raise ValueError(f"Invalid binding precedence for {op['id']}")
                op["overriddenBy"] = overrides
    if pending:
        raise ValueError(f"Unknown response binding operations: {sorted(pending)}")
