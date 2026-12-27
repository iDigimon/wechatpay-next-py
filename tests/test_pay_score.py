"""Check Pay Score charges before signing and on authenticated responses."""

import copy

import pytest
import test_v3 as wire
import test_v3_requests as requests
import test_v3_responses as responses

credentials = wire.credentials
v3_sessions = wire.sessions
roles = pytest.mark.parametrize("prefix", ["v3.", "v3.partner."])


@roles
@pytest.mark.parametrize("method", ["complete", "modify"])
def test_final_charge_before_signing(prefix, method, v3_sessions):
    row = requests._row(prefix + "payScore.orders." + method)
    for section in ("params", "body"):
        body = row[section]
        body["post_payments"] = [
            {"name": "服务费", "amount": body["total_amount"], "count": 2},
            {"name": "配送费", "amount": 60},
        ]
        body["post_discounts"] = [
            {"name": "会员", "description": "两次合计", "amount": 60, "count": 2}
        ]
    requests._exercise(row, v3_sessions)
    for key in ("post_payments", "post_discounts"):
        invalid = copy.deepcopy(row)
        invalid["params"][key][-1]["amount"] += 1
        requests._exercise(invalid, v3_sessions, "inconsistent Pay Score")
    # A missing amount can describe an industry-specific billing rule.
    for section in ("params", "body"):
        del row[section]["post_payments"][0]["amount"]
    requests._exercise(row, v3_sessions)


@roles
@pytest.mark.parametrize("method", ["create", "complete", "modify"])
def test_display_limits(prefix, method, v3_sessions):
    row = requests._row(prefix + "payScore.orders." + method)
    for section in ("params", "body"):
        body = row[section]
        body["post_payments"] = [
            {"name": f"费用{i}", "count": 100, "description": "按时计费"}
            for i in range(100)
        ]
        body["post_discounts"] = [
            {"name": f"优惠{i}", "count": 100, "description": "会员"} for i in range(30)
        ]
    requests._exercise(row, v3_sessions)
    for key, message in (
        ("post_payments", "payment item count"),
        ("post_discounts", "too many Pay Score discounts"),
    ):
        invalid = copy.deepcopy(row)
        items = invalid["params"][key]
        items.append(dict(items[0], name="额外"))
        requests._exercise(invalid, v3_sessions, message)
        items.pop()
        items[-1]["count"] = 101
        requests._exercise(invalid, v3_sessions, "item quantity")
    row["params"]["post_discounts"][-1]["name"] = "优惠0"
    requests._exercise(row, v3_sessions, "duplicate Pay Score discount")


@roles
@pytest.mark.parametrize("field", ["paying_amount", "paid_amount", "total_amount"])
def test_collection_totals(prefix, field, v3_sessions):
    row = responses._row(prefix + "payScore.orders.get")
    received = row["success"]
    received["collection"][field] += 1
    responses._exercise(v3_sessions, row)
    received.pop("total_amount")
    responses._exercise(v3_sessions, row)
    received["collection"][field] -= 1
    responses._exercise(v3_sessions, row, valid=True)


@roles
@pytest.mark.parametrize("partial", [False, True])
def test_optional_query_discounts(prefix, partial, v3_sessions):
    row = responses._row(prefix + "payScore.orders.get")
    data = row["success"]
    if partial:
        data["post_discounts"] = [{"amount": 20}, {"name": "会员"}]
        limit = 280
    else:
        del data["post_discounts"]
        limit = 300
    assert data["total_amount"] == 250
    responses._exercise(v3_sessions, row, valid=True)
    for charge in (limit, limit + 1):
        data["total_amount"] = charge
        data["collection"].update(total_amount=charge, paid_amount=charge)
        data["collection"]["details"][0]["amount"] = charge
        responses._exercise(v3_sessions, row, valid=charge == limit)
    # Even when totals are absent the known fees still bound the payment details.
    del data["total_amount"]
    del data["collection"]["total_amount"]
    del data["collection"]["paid_amount"]
    responses._exercise(v3_sessions, row)
    data["collection"]["details"][0]["amount"] = limit
    responses._exercise(v3_sessions, row, valid=True)


@roles
def test_partial_collection_and_details(prefix, v3_sessions):
    row = responses._row(prefix + "payScore.orders.get")
    received = row["success"]
    received.pop("total_amount")
    received.pop("post_payments")
    received["collection"] = {"state": "USER_PAID"}
    responses._exercise(v3_sessions, row, valid=True)
    received["collection"].update(
        paid_amount=250, details=[{"amount": 200}, {"amount": 50}, {"seq": 3}]
    )
    responses._exercise(v3_sessions, row, valid=True)
    received["collection"]["details"][1]["amount"] = 51
    responses._exercise(v3_sessions, row)


@roles
def test_pending_and_free_queries(prefix, v3_sessions):
    row = responses._row(prefix + "payScore.orders.get")
    data = row["success"]
    data["state_description"] = "USER_CONFIRM"
    responses._exercise(v3_sessions, row)
    data.update(state="DOING", state_description="MCH_COMPLETE")
    data["collection"] = {
        "state": "USER_PAYING",
        "paying_amount": 250,
        "paid_amount": 0,
    }
    responses._exercise(v3_sessions, row, valid=True)
    for field in ("paying_amount", "paid_amount"):
        data["collection"][field] += 1
        responses._exercise(v3_sessions, row)
        data["collection"][field] -= 1
    data["state"] = "DONE"
    data.pop("state_description")
    responses._exercise(v3_sessions, row)
    data.pop("collection")
    data["total_amount"] = 0
    responses._exercise(v3_sessions, row)
    data["post_discounts"][0]["amount"] = 300
    responses._exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize(
    "operation",
    [
        "v3.payScore.orders.complete",
        "v3.payScore.orders.modify",
        "v3.payScore.orders.get",
        "v3.partner.payScore.orders.get",
        "v3.payScore.orders.sync",
    ],
)
def test_signed_item_amounts(operation, v3_sessions):
    row = responses._row(operation)
    data = row["success"]
    data["post_payments"][0]["amount"] += 1
    responses._exercise(v3_sessions, row)
    data["post_payments"][0].pop("amount")
    responses._exercise(v3_sessions, row, valid=True)


def test_optional_completion_discount(v3_sessions):
    row = responses._row("v3.payScore.orders.complete")
    data = row["success"]
    data.pop("post_discounts")
    responses._exercise(v3_sessions, row, valid=True)
    data["post_payments"][0]["amount"] += 1
    responses._exercise(v3_sessions, row)


def test_partner_payer_app(v3_sessions):
    row = responses._row("v3.partner.payScore.orders.get")
    data = row["success"]
    data.update(sub_openid="synthetic", sub_appid="wxSub")
    responses._exercise(v3_sessions, row, valid=True)
    data.pop("sub_appid")
    responses._exercise(v3_sessions, row)
    data.pop("sub_openid")
    data["sub_appid"] = "wxSub"
    responses._exercise(v3_sessions, row, valid=True)
