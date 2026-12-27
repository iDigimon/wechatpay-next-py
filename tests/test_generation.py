"""Reject incomplete, ambiguous or invalid entity declarations before writing files."""

import json

import pytest

from tools import generate, generate_v2, response_bindings


def test_papay_models_must_not_shadow_regular_payments():
    rows = generate_v2.index_rows()
    next(r for r in rows if r["name"] == "papay.orderQuery").pop("modelPrefix")
    with pytest.raises(ValueError, match="conflicting V2 model OrderQuery"):
        generate_v2._models(rows)


@pytest.mark.parametrize("case", ["account", "state", "result", "receivers"])
def test_invalid_sharing_binding(case):
    models = json.loads((generate.SPEC / "models.json").read_text(encoding="utf-8"))
    req = generate.flattened(models["input"])
    res = generate.flattened(models["output"])
    op = next(o for o in generate.operations() if o["id"] == "v3.profitSharing.create")
    rule = {"account": "account", "state": "state"}
    if case == "account":
        rule["account"] = "receiver_account"
    elif case == "state":
        rule["state"] = "status"
    elif case == "result":
        del res["ProfitSharingDetail"]["result"]
    else:
        del req[op["params"]]["receivers"]
    with pytest.raises(ValueError, match="sharing"):
        response_bindings._bind_sharing(op, req, res, rule)


@pytest.mark.parametrize(
    "bindings",
    [
        {"order": {"order.get": "query"}},
        {"pay.order": {"order.get": "class"}},
        {"pay.order": {"order.get": "Query"}},
        {"pay/order": {"order.get": "query"}},
        {"pay.order": {"order.get": "query"}, "pay.order.child": {"child": "create"}},
        {"pay.order": {"order.get": "query"}, "pay.bill": {"order.get": "create"}},
    ],
)
def test_invalid_entity_bindings(bindings):
    with pytest.raises(ValueError):
        generate.entity_bindings(bindings)


def test_duplicate_declaration():
    with pytest.raises(ValueError, match="Duplicate entity declaration"):
        json.loads(
            '{"pay.order":{"order.get":"query","order.get":"search"}}',
            object_pairs_hook=generate._unique,
        )


@pytest.mark.parametrize("case", ["unused", "missing", "conflict", "roles", "partial"])
def test_generation_fails_before_writing(case, monkeypatch):
    """Mutate copies of the actual spec to exercise the complete generation path."""
    original = generate.entity_bindings

    def modified(entities):
        orders = entities["pay.order"]
        if case == "missing":
            del orders["pay.transactions"]
        elif case == "unused":
            orders["unused"] = "unused"
        elif case == "conflict":
            orders["pay.transactions.close"] = "query"
        return original(entities)

    load = generate.lines
    render = generate.resource_sources

    def render_entities(ops, shapes, async_mode):
        if case == "partial":
            ops = [op for op in ops if op["id"] != "v3.transactions.getByTransactionId"]
        return render(ops, shapes, async_mode)

    def source(file):
        rows = load(file)
        if file.startswith("B"):
            for row in rows:
                if case == "roles" and row["id"] == "v3.partner.transaction.jsapi":
                    del row["partnerTypes"]
        return rows

    monkeypatch.setattr(generate, "resource_sources", render_entities)
    monkeypatch.setattr(generate, "entity_bindings", modified)
    monkeypatch.setattr(generate, "lines", source)
    with pytest.raises(ValueError, match="entity|Role|Ambiguous"):
        generate.generate()
