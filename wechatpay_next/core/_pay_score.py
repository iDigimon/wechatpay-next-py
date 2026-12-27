"""Reconcile Pay Score fees and collections after wire field validation."""

from __future__ import annotations

from typing import Optional

from ..exceptions import RequestError, ResponseError

_ORDERS = ("v3.payScore.orders.", "v3.partner.payScore.orders.")


def _item_amounts(
    data: dict, params: dict, *, optional_discounts: bool = False
) -> tuple[Optional[int], Optional[int]]:
    """Return the exact charge and its upper bound when known."""
    # Usage-based services can supply descriptions instead of numeric prices.
    # Each amount is a line total. Count is for display only.
    payments = data.get("post_payments", params.get("post_payments"))
    if not payments or any("amount" not in line for line in payments):
        return None, None
    fees = sum(line["amount"] for line in payments)
    discounts = data.get("post_discounts", params.get("post_discounts"))
    if discounts is None:
        return (None if optional_discounts else fees), fees
    upper = fees - sum(line.get("amount", 0) for line in discounts)
    if any("amount" not in line for line in discounts):
        return None, upper
    return upper, upper


def pay_score_request(op: dict, values: dict) -> None:
    """Validate Pay Score display limits and final charges before signing."""
    if not op["id"].startswith(_ORDERS):
        return
    payments = values.get("post_payments", ())
    discounts = values.get("post_discounts", ())
    if "post_payments" in values and not 1 <= len(payments) <= 100:
        raise RequestError("invalid Pay Score payment item count")
    if len(discounts) > 30:
        raise RequestError("too many Pay Score discounts")
    if any(line.get("count", 1) > 100 for line in (*payments, *discounts)):
        raise RequestError("invalid Pay Score item quantity")
    names = [line["name"] for line in discounts if "name" in line]
    if len(set(names)) != len(names):
        raise RequestError("duplicate Pay Score discount name")
    if op["id"].endswith((".complete", ".modify")):
        total, upper = _item_amounts(values, {})
        if (total is not None and total != values["total_amount"]) or (
            upper is not None and values["total_amount"] > upper
        ):
            raise RequestError("inconsistent Pay Score item amounts")


def pay_score_amounts(
    data: dict, collection: Optional[dict], params: Optional[dict] = None
) -> None:
    """Compare available final amounts on orders and paid notifications."""
    # Queries and synchronization responses can omit the entire discount list.
    # Completion and price changes have the submitted list to fall back on.
    optional_discounts = params is not None and "total_amount" not in params
    params = params or {}
    exact, upper = _item_amounts(data, params, optional_discounts=optional_discounts)
    paid = collection is not None and collection["state"] == "USER_PAID"
    amounts = [
        params.get("total_amount"),
        data.get("total_amount"),
        exact,
    ]
    if collection is not None:
        if (
            paid != (data["state"] == "DONE")
            or data.get("state_description") == "USER_CONFIRM"
        ):
            raise ResponseError("inconsistent Pay Score collection state")
        if collection.get("paying_amount" if paid else "paid_amount", 0) != 0:
            raise ResponseError("inconsistent Pay Score outstanding amount")
        amounts.extend(
            (
                collection.get("total_amount"),
                collection.get("paid_amount" if paid else "paying_amount"),
            )
        )
    totals = {n for n in amounts if n is not None}
    if len(totals) > 1:
        raise ResponseError("inconsistent Pay Score totals")
    total = next(iter(totals), None)
    risk = data.get("risk_fund")
    if risk and risk["name"] != "ESTIMATE_ORDER_COST":
        upper = risk["amount"] if upper is None else min(upper, risk["amount"])
    if upper is not None and (upper < 0 or (total is not None and total > upper)):
        raise ResponseError("invalid Pay Score charge")
    if collection is not None:
        received = sum(row.get("amount", 0) for row in collection.get("details", ()))
        limit = total if total is not None else upper
        if not paid:
            limit = 0
        if total == 0 or (limit is not None and received > limit):
            raise ResponseError("invalid Pay Score collection details")


def pay_score_response(op: dict, data: dict, params: dict) -> None:
    """Check identity, state and available charges on signed order responses."""
    if not op["id"].startswith(_ORDERS) or op["id"].endswith(".cancel"):
        return
    if op["id"] == "v3.partner.payScore.orders.get" and (
        "sub_openid" in data and "sub_appid" not in data
    ):
        raise ResponseError("missing Pay Score sub_appid")
    if data["state"] != "DOING" and "state_description" in data:
        raise ResponseError("invalid Pay Score state description")
    if op["id"].endswith(".create"):
        return
    # Completion has no declared collection. Do not interpret extensions.
    collection = None if op["id"].endswith(".complete") else data.get("collection")
    if (
        "total_amount" in params
        or collection is not None
        or data["state"] == "DONE"
        or data.get("state_description") == "MCH_COMPLETE"
    ):
        pay_score_amounts(data, collection, params)
