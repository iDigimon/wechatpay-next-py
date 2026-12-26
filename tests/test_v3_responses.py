"""Check signed V3 results against independent consumer requests on both clients."""

import asyncio
import copy
import json
import re
from operator import attrgetter

import pytest
import test_v3 as wire

from wechatpay_next_py import ResponseError

credentials = wire.credentials
v3_sessions = wire.sessions
CASES = json.loads((wire.FIXTURES / "v3-response-checks.json").read_text("utf-8"))
ROUTES = {(row["id"], row["variant"]): row for row in wire.ROUTES}


def _row(operation, variant="default"):
    return copy.deepcopy(ROUTES[operation, variant])


def _exercise(sessions, row, *, valid=False):
    get, handler, _, platform = sessions
    contract = wire.CONTRACTS[row["id"]]
    method = attrgetter(wire.public_path(contract))
    for asynchronous in (False, True):
        client = get(contract["role"], row.get("partnerType"), asynchronous)
        handler.reset_mock()
        handler.return_value = wire.signed(platform, row["success"], contract["status"])

        def call():
            result = method(client)(**row["params"])
            return asyncio.run(result) if asynchronous else result

        if valid:
            model = call()
            assert model.model_dump(exclude_unset=True, by_alias=True) == row["success"]
        else:
            with pytest.raises(ResponseError):
                call()
        handler.assert_called_once()


def _echoes():
    # Derive the comparisons from independent requests and responses, never
    # from the SDK's expected bindings or its generated operation descriptors.
    echoes = {}
    for row in wire.ROUTES:
        if not isinstance(row["success"], dict):
            continue
        for field in sorted(row["params"].keys() & row["success"].keys()):
            if re.search(r"(_id|_no|_code|mchid|^account|openid|appid)$", field):
                echoes.setdefault((row["id"], field), row["variant"])
    return echoes


ECHOES = _echoes()


def test_path_echo_inventory():
    fields = {
        (name, key)
        for name, contract in wire.CONTRACTS.items()
        if contract["method"] == "GET"
        for key in re.findall(r"{(\w+)}", contract["path"])
        for variant in contract["variants"]
        if key in (ROUTES[name, variant]["success"] or {})
    }
    assert len(fields) == 102
    assert fields <= ECHOES.keys()


def test_response_binding_inventory():
    expected = set(ECHOES)
    for operation, paths in CASES["nested"].items():
        expected.update((operation, re.sub(r"\.\d+\.", "[].", p)) for p in paths)
    for operation, variants in CASES["alternative"].items():
        for fields in variants:
            expected.update((operation, k) for k in fields if k != "payment_scene")
    actual = {
        (operation, path)
        for operation, op in wire.OPERATIONS.items()
        for path in op.get("responseBindings", {})
    }
    assert len(expected) == 467
    assert expected == actual


def _different(value):
    if type(value) is int:
        return value + 1
    return value[:-1] + ("1" if value[-1] != "1" else "2")


@pytest.mark.parametrize(("operation", "field"), ECHOES)
def test_signed_identifier_mismatch(operation, field, v3_sessions):
    row = _row(operation, ECHOES[operation, field])
    assert str(row["params"][field]) == str(row["success"][field])
    row["success"][field] = _different(row["success"][field])
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("operation", CASES["nested"])
def test_nested_and_aliased_identifier_mismatch(operation, v3_sessions):
    for path in CASES["nested"][operation]:
        row = _row(operation)
        data = row["success"]
        *parents, key = path.split(".")
        for parent in parents:
            data = data[int(parent) if parent.isdigit() else parent]
        data[key] = _different(data[key])
        _exercise(v3_sessions, row)


@pytest.mark.parametrize("operation", CASES["alternative"])
def test_optional_brand_echoes(operation, v3_sessions):
    for fields in CASES["alternative"][operation]:
        row = _row(operation)
        row["params"] = fields
        if "payment_scene" in fields:
            row["success"] = dict(fields)
        _exercise(v3_sessions, row, valid=True)
        key = next(k for k in fields if k in ("appid", "service_id", "business_code"))
        row["success"][key] = _different(fields[key])
        _exercise(v3_sessions, row)


def test_numeric_ids_and_unknown_extensions(v3_sessions):
    row = _row("v3.partner.subMerchants.applications.getByApplymentId")
    data = row["success"]
    data["applyment_id"] = str(row["params"]["applyment_id"])
    data["extension"] = {"applyment_id": "unrelated", "nullable": None}
    _exercise(v3_sessions, row, valid=True)
    data["applyment_id"] = "0" + data["applyment_id"]
    _exercise(v3_sessions, row)


def test_parking_lot_prefers_wechat_identifier(v3_sessions):
    row = _row("v3.partner.parking.reminders.getLot", "both")
    row["params"]["out_parking_lot_id"] = "alternate"
    _exercise(v3_sessions, row, valid=True)
    row["success"].pop("out_parking_lot_id")
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("prefix", ["v3.", "v3.partner.", "v3.partner.ecommerce."])
@pytest.mark.parametrize("suffix", ["getByOutTradeNo", "getByTransactionId"])
@pytest.mark.parametrize("state", ["SUCCESS", "NOTPAY"])
def test_payment_amount_shape(prefix, suffix, state, v3_sessions):
    row = _row(prefix + "transactions." + suffix)
    data = row["success"]
    data.update(trade_state=state)
    data.setdefault("transaction_id", "4200000000202612250000000001")
    data.pop("amount", None)
    _exercise(v3_sessions, row, valid=state == "NOTPAY")
    data["amount"] = None
    _exercise(v3_sessions, row)
    data["amount"] = {}
    _exercise(v3_sessions, row, valid=state == "NOTPAY")
    data["amount"] = {"total": 125, "currency": "CNY", "payer_total": 0}
    _exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize("suffix", ["getByBatchId", "getByOutBatchNo"])
def test_batch_final_totals_and_partial_progress(suffix, v3_sessions):
    operation = "v3.transferBatches." + suffix
    for change in CASES["batch_errors"]:
        row = _row(operation)
        row["success"]["transfer_batch"].update(change)
        _exercise(v3_sessions, row)
    row = _row(operation)
    batch = row["success"]["transfer_batch"]
    batch.update(batch_status="PROCESSING", total_amount=999, total_num=5)
    row["success"].pop("transfer_detail_list", None)
    _exercise(v3_sessions, row, valid=True)
    del batch["fail_amount"], batch["fail_num"]
    batch.update(batch_status="FINISHED")
    _exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize(
    "suffix", ["create", "getByRefundId", "getByOutRefundNo", "applyAbnormal"]
)
def test_platform_refund_amounts(suffix, v3_sessions):
    operation = "v3.partner.ecommerce.refunds." + suffix
    for change in CASES["refund_amount_errors"]:
        row = _row(operation)
        row["success"]["amount"].update(change)
        _exercise(v3_sessions, row)
    row = _row(operation)
    row["success"]["amount"].update(payer_refund=0, discount_refund=200)
    _exercise(v3_sessions, row, valid=True)


def test_platform_refund_creation_extensions(v3_sessions):
    row = _row("v3.partner.ecommerce.refunds.create")
    data = row["success"]
    data["status"] = {"processing": True}
    data["amount"]["total"] = {"estimate": 1}
    _exercise(v3_sessions, row, valid=True)
    data["status"] = "SUCCESS"
    _exercise(v3_sessions, row, valid=True)
    data["amount"]["refund"] += 1
    _exercise(v3_sessions, row)


def test_platform_refund_query_declared_status(v3_sessions):
    row = _row("v3.partner.ecommerce.refunds.getByRefundId")
    data = row["success"]
    data.pop("success_time", None)
    for status in ({"processing": True}, "SUCCESS"):
        data["status"] = status
        _exercise(v3_sessions, row)
    data["status"] = "PROCESSING"
    _exercise(v3_sessions, row, valid=True)


def test_platform_refund_sources_and_promotions(v3_sessions):
    row = _row("v3.partner.ecommerce.refunds.create", "sources")
    _exercise(v3_sessions, row, valid=True)
    data = row["success"]
    promo = data["promotion_detail"][0]
    promo["amount"] = promo["refund_amount"] - 1
    _exercise(v3_sessions, row)
    promo["amount"] = 50
    data["promotion_detail"].append(dict(promo, promotion_id="10000002"))
    _exercise(v3_sessions, row)
    data["promotion_detail"].pop()
    sources = data["amount"]["from"]
    sources[0]["amount"] -= 1
    sources[1]["amount"] += 1
    _exercise(v3_sessions, row)


@pytest.mark.parametrize(
    ("mapping", "error"),
    [
        ('{"batch.id": "id", "batch.id": "id"}', "Duplicate binding"),
        ('{"batch[].id":"id"}', "Invalid response parent"),
        ('{"batch.missing":"id"}', "Invalid response binding"),
        ('{"batch.id":"amount"}', "Incompatible response binding"),
        ('{"batch.id":"unknown"}', "Invalid request binding"),
    ],
)
def test_reject_bad_echo_declaration(mapping, error, tmp_path, monkeypatch):
    from tools import response_bindings

    source = tmp_path / "bindings.json"
    source.write_text(
        '{"checked":"2026-12-27","operations":{"query":{"doc":"merchant/1","fields":'
        + mapping
        + "}}}",
        encoding="utf-8",
    )
    monkeypatch.setattr(response_bindings, "_SOURCE", source)
    operation = {
        "id": "query",
        "method": "GET",
        "path": "/v3/example/{id}",
        "params": "Input",
        "result": "Output",
        "url": "https://pay.weixin.qq.com/doc/v3/merchant/1",
    }
    with pytest.raises(ValueError, match=error):
        response_bindings.bind_responses(
            [operation],
            {"Input": {"id": "text", "amount": "uint"}},
            {"Output": {"batch": "Batch"}, "Batch": {"id": "text"}},
        )
