"""Reconcile the two documented totals on medical payment orders."""

from ..exceptions import ResponseError

COVERAGE = ("med_ins_gov_fee", "med_ins_self_fee", "med_ins_other_fee")


def amounts_match(data, *, notification=False):
    """Use only known insurance amounts, including explicit zeroes."""
    insured = data["mix_pay_type"] != "CASH_ONLY"
    has_cash = data["mix_pay_type"] != "INSURANCE_ONLY"
    total = int(data["total_fee"])
    coverage = [int(data.get(key, 0)) for key in COVERAGE]
    covered = sum(coverage)
    copay = int(data.get("med_ins_cash_fee", 0))
    wechat = int(data.get("wechat_pay_cash_fee", 0))
    if notification:
        # Notices use a single object and permit decimal strings for uint64.
        added = int(data.get("cash_add_detail", {}).get("cash_add_fee", 0))
        reduced = int(data.get("cash_reduce_detail", {}).get("cash_reduce_fee", 0))
    else:
        added = sum(row["cash_add_fee"] for row in data.get("cash_add_detail", ()))
        reduced = sum(
            row["cash_reduce_fee"] for row in data.get("cash_reduce_detail", ())
        )

    charged = covered + wechat + reduced
    assessed = covered + copay + added
    if total <= 0 or min(added, reduced, copay, wechat, *coverage) < 0:
        return False
    if charged > total or assessed > total:
        return False
    if "wechat_pay_cash_fee" in data and (not has_cash or wechat <= 0):
        return False
    if not insured:
        return not (covered or copay) and (not wechat or charged == total)
    knows_copay = "med_ins_cash_fee" in data
    knows_cash = not has_cash or "wechat_pay_cash_fee" in data
    if knows_cash and knows_copay and charged != assessed:
        return False
    if all(key in data for key in COVERAGE):
        if knows_copay and (assessed != total or covered + copay == 0):
            return False
        if knows_cash and charged != total:
            return False
    return True


def _items(rows, prefix):
    return sorted((x[prefix + "_type"], x[prefix + "_fee"]) for x in rows)


def check_medical_order(data, params):
    """Match item types and amounts without relying on the order of the rows."""
    if not amounts_match(data):
        raise ResponseError("inconsistent medical payment amounts")
    for prefix in ("cash_add", "cash_reduce"):
        key = prefix + "_detail"
        if (
            key in data
            and key in params
            and _items(data[key], prefix) != _items(params[key], prefix)
        ):
            raise ResponseError("unexpected medical payment detail")
