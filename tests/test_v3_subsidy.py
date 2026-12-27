"""Exercise the service provider subsidy lifecycle on both V3 clients."""

import pytest
import test_v3 as wire
import test_v3_requests as requests
import test_v3_responses as responses

credentials = wire.credentials
v3_sessions = wire.sessions
CREATE = requests.CASES["subsidy_create"]
RETURN = requests.CASES["subsidy_return"]


def test_subsidy_number(v3_sessions):
    row = requests._row(CREATE)
    for value in ("A", "a1_-|*@" * 10):
        for data in (row["params"], row["body"], row["success"]):
            data["out_subsidy_no"] = value
        requests._exercise(row, v3_sessions)
    for value in ("subsidy?01", "补差", "S ", "", None):
        row["params"]["out_subsidy_no"] = value
        requests._exercise(row, v3_sessions, "out_subsidy_no")
    row = responses._row(CREATE, "partial")
    row["success"]["out_subsidy_no"] = "S?"
    responses._exercise(v3_sessions, row)


@pytest.mark.parametrize(
    ("operation", "variant"), [(CREATE, "partial"), (RETURN, "exception")]
)
def test_subsidy_amount_depends_on_original_order(operation, variant, v3_sessions):
    row = requests._row(operation, variant)
    for value in (1, 500001):
        for data in (row["params"], row["body"], row["success"]):
            data["amount"] = value
        requests._exercise(row, v3_sessions)
    for value in (0, -1, True, 1.0, None, 2**63):
        row["params"]["amount"] = value
        requests._exercise(row, v3_sessions, "amount")


@pytest.mark.parametrize("alias", ["from", "from_"])
@pytest.mark.parametrize("account", ["AVAILABLE", "UNAVAILABLE"])
def test_return_account(alias, account, v3_sessions):
    row = requests._row(RETURN)
    for data in (row["params"], row["body"], row["success"]):
        data["from"][0]["account"] = account
    row["params"][alias] = row["params"].pop("from")
    row["success"]["from"][0]["future_field"] = 1
    requests._exercise(row, v3_sessions)
    responses._exercise(v3_sessions, row, valid=True)
    row["success"]["from"][0]["account"] = (
        "UNAVAILABLE" if account == "AVAILABLE" else "AVAILABLE"
    )
    responses._exercise(v3_sessions, row)
    del row["success"]["from"]
    responses._exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize(
    "sources",
    [
        [{"account": "UNAVAILABLE", "amount": 0}],
        [{"account": "UNAVAILABLE", "amount": 24}],
        [{"account": "UNAVAILABLE", "amount": 26}],
        [
            {"account": "UNAVAILABLE", "amount": 24},
            {"account": "AVAILABLE", "amount": 1},
        ],
        [
            {"account": "UNAVAILABLE", "amount": 24},
            {"account": "UNAVAILABLE", "amount": 1},
        ],
    ],
)
def test_invalid_return_amount_or_source_count(sources, v3_sessions):
    row = requests._row(RETURN)
    assert row["params"]["amount"] == 25
    del row["params"]["from"]
    row["params"]["from_"] = sources
    requests._exercise(row, v3_sessions, "subsidy return source")
    row = responses._row(RETURN)
    row["success"]["from"] = sources
    responses._exercise(v3_sessions, row)


def test_implicit_return_account(v3_sessions):
    row = responses._row(RETURN, "exception")
    assert "from" not in row["params"] and "from" not in row["success"]
    responses._exercise(v3_sessions, row, valid=True)
    row["success"]["from"] = [{"account": "AVAILABLE", "amount": 25}]
    responses._exercise(v3_sessions, row, valid=True)
    for invalid in ([], None, [{}], [{"account": "AVAILABLE", "amount": 24}]):
        row["success"]["from"] = invalid
        responses._exercise(v3_sessions, row)
