"""Reconcile authenticated V3 business data with the original request."""

from ..exceptions import ResponseError

# Also check familiar identifiers in extensions to older response models.
_COMMON_ECHOES = (
    "sub_mchid",
    "sub_appid",
    "transaction_id",
    "out_trade_no",
    "out_refund_no",
    "refund_id",
    "combine_out_trade_no",
    "out_bill_no",
    "out_batch_no",
    "transfer_bill_no",
    "transfer_amount",
    "out_order_no",
    "out_request_no",
    "echo_message",
    "out_return_no",
    "out_detail_no",
)


def _values(data, path):
    """Yield present leaves of a declared path after validating the wire model."""
    name, _, tail = path.partition(".")
    if not tail:
        if name in data:
            yield data[name]
    elif name.endswith("[]"):
        for item in data.get(name[:-2], ()):
            yield from _values(item, tail)
    elif name in data:
        yield from _values(data[name], tail)


def check_bindings(op, data, params, client):
    """Check identifiers, including nested identities and documented aliases."""
    result = op["result"]
    expected = {
        "mch_id": client.mch_id,
        "mchid": client.mch_id,
        "sp_mchid": client.mch_id,
        "combine_mchid": client.mch_id,
        "sp_appid": client.app_id,
        "combine_appid": client.app_id,
    }
    if not result.startswith("Brand"):
        expected["appid"] = params.get("appid", client.app_id)
    for name in _COMMON_ECHOES:
        if name in params:
            expected[name] = params[name]

    overrides = op.get("overriddenBy", {})
    for path, source in op.get("responseBindings", {}).items():
        if source in overrides and overrides[source] in params:
            continue
        if source == "@mch_id":
            expected[path] = client.mch_id
        elif source == "@app_id":
            expected[path] = client.app_id
        elif source in params:
            expected[path] = params[source]

    for path, value in expected.items():
        if value is None or (path not in data and "." not in path):
            continue
        for actual in _values(data, path):
            if actual == value:
                continue
            # These fields passed the same canonical integer rule on both sides.
            if path in op.get("numericBindings", ()) and str(actual) == str(value):
                continue
            raise ResponseError(f"unexpected {path} in {result}")


def check_finished_batch(batch):
    """Reconcile final amounts and counts when both outcomes are available."""
    if batch["batch_status"] != "FINISHED":
        return
    for field in ("amount", "num"):
        success = batch.get(f"success_{field}")
        failure = batch.get(f"fail_{field}")
        if success is not None and failure is not None:
            if success + failure != batch[f"total_{field}"]:
                raise ResponseError(f"inconsistent batch total_{field}")
    for outcome in ("success", "fail"):
        count = batch.get(f"{outcome}_num")
        amount = batch.get(f"{outcome}_amount")
        if count is not None and amount is not None and (count == 0) != (amount == 0):
            raise ResponseError("inconsistent batch count and amount")


def _check_ecommerce_refund(data):
    amount = data["amount"]
    refund = amount["refund"]
    remainder = refund - amount["payer_refund"]
    if (
        remainder < 0
        or amount.get("discount_refund", 0) > remainder
        or amount.get("advance", 0) > refund
    ):
        raise ResponseError("inconsistent ecommerce refund amount")
    promotions = data.get("promotion_detail", ())
    if any(item["refund_amount"] > item["amount"] for item in promotions):
        raise ResponseError("refund exceeds promotion amount")
    if sum(item["refund_amount"] for item in promotions) > amount.get(
        "discount_refund", remainder
    ):
        raise ResponseError("inconsistent promotion refund total")


def check_refund(result, data, params):
    """Validate ordinary and platform refunds without assuming missing amounts."""
    amount = data["amount"]
    platform = result in {"EcommerceRefund", "EcommerceRefundCreated"}
    # Creation acknowledges receipt. Only subsequent platform queries and
    # regular refunds declare a status and its corresponding success time.
    if result != "EcommerceRefundCreated":
        status = data["status"]
        if status in {"SUCCESS", "CLOSED", "PROCESSING", "ABNORMAL"} and (
            (status == "SUCCESS") != ("success_time" in data)
        ):
            raise ResponseError("inconsistent refund status")
    if platform:
        _check_ecommerce_refund(data)
    elif (
        amount["refund"] > amount["total"]
        or amount["payer_total"] > amount["total"]
        or amount["payer_refund"] > min(amount["refund"], amount["payer_total"])
        or amount["settlement_total"] > amount["total"]
        or amount["settlement_refund"]
        > min(amount["settlement_total"], amount["refund"])
        or amount["discount_refund"] > amount["refund"] - amount["payer_refund"]
    ):
        raise ResponseError("inconsistent refund amount")

    original = params.get("amount", {})
    if "from" in amount:
        accounts = {row["account"]: row["amount"] for row in amount["from"]}
        if (
            len(accounts) != len(amount["from"])
            or sum(accounts.values()) != amount["refund"]
        ):
            raise ResponseError("inconsistent refund sources")
        if "from" in original and accounts != {
            row["account"]: row["amount"] for row in original["from"]
        }:
            raise ResponseError("refund sources do not match")
    if "refund" in original:
        # Platform refunds declare total only in the request.
        fields = ("refund", "currency") if platform else ("refund", "total", "currency")
        for key in fields:
            if key in amount and amount[key] != original.get(key, "CNY"):
                raise ResponseError("refund amount does not match")
