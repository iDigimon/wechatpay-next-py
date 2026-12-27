"""Check signed V3 results against independent consumer requests on both clients."""

import copy
import json
import re

import pytest
import test_v3 as wire

from wechatpay_next import ResponseError

credentials = wire.credentials
v3_sessions = wire.sessions
CASES = json.loads((wire.FIXTURES / "v3-response-checks.json").read_text("utf-8"))
ROUTES = {(row["id"], row["variant"]): row for row in wire.ROUTES}


def _row(operation, variant="default"):
    return copy.deepcopy(ROUTES[operation, variant])


def _exercise(sessions, row, *, valid=False):
    get, handler, _, platform, run = sessions
    contract = wire.CONTRACTS[row["id"]]
    for asynchronous in (False, True):
        client = get(contract["role"], row.get("partnerType"))
        handler.reset_mock()
        handler.return_value = wire.signed(platform, row["success"], contract["status"])

        def call():
            result = wire.bind(client, wire.public_path(contract), asynchronous)(
                **row["params"]
            )
            return run(result) if asynchronous else result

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
MONEY = [(op, field) for op, fields in CASES["money"].items() for field in fields]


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
    enums = {(op, field) for op, (_, field, _) in CASES["enums"].items()}
    assert len(MONEY) == 26
    assert len(enums) == 6
    assert expected | set(MONEY) | enums == actual
    for op, field in enums | set(MONEY):
        assert wire.OPERATIONS[op]["responseBindings"][field] == field
    assert {
        identifier: op["sharing"]
        for identifier, op in wire.OPERATIONS.items()
        if "sharing" in op
    } == CASES["sharing"]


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


@pytest.mark.parametrize(("operation", "path"), MONEY)
def test_signed_money_mismatch(operation, path, v3_sessions):
    row = _row(operation)
    original, received = row["params"], row["success"]
    *parents, key = path.split(".")
    for parent in parents:
        original, received = original[parent], received[parent]
    assert original[key] == received[key]
    received[key] = "EUR" if key == "foreign_currency" else original[key] + 1
    assert original[key] != received[key]
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("operation", CASES["enums"])
def test_signed_enum_mismatch(operation, v3_sessions):
    variant, path, other = CASES["enums"][operation]
    row = _row(operation, variant)
    sent, received = row["params"], row["success"]
    *parents, key = path.split(".")
    for parent in parents:
        sent, received = sent[parent], received[parent]
    assert sent[key] == received[key] != other
    received[key] = other
    _exercise(v3_sessions, row)
    if key == "account_type":
        del received[key]
        _exercise(v3_sessions, row, valid=True)
        del sent[key]
        received[key] = other
        _exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize(
    "op", ["v3.payScore.orders.complete", "v3.payScore.orders.modify"]
)
def test_zero_total_amount_is_bound(op, v3_sessions):
    row = _row(op, "free")
    assert row["params"]["total_amount"] == row["success"]["total_amount"] == 0
    row["success"]["total_amount"] = 1
    _exercise(v3_sessions, row)
    del row["success"]["total_amount"]
    _exercise(v3_sessions, row, valid=op.endswith(".modify"))


def test_optional_amount_and_missing_request_fields(v3_sessions):
    row = _row("v3.partner.ecommerce.subsidies.create", "partial")
    assert "amount" not in row["success"]
    _exercise(v3_sessions, row, valid=True)
    row["success"]["amount"] = row["params"]["amount"] + 1
    _exercise(v3_sessions, row)
    row = _row("v3.medical.orders.create", "cash")
    assert "med_ins_gov_fee" not in row["params"]
    row["success"]["med_ins_gov_fee"] = 0
    _exercise(v3_sessions, row, valid=True)


@pytest.mark.parametrize("op", CASES["sharing"])
def test_sharing_receiver_identity_and_amount(op, v3_sessions):
    account = CASES["sharing"][op]["account"]
    for field in (account, "type", "amount"):
        row = _row(op)
        detail = row["success"]["receivers"][0]
        if field == "type":
            detail[field] = (
                "MERCHANT_ID"
                if detail[field] == "PERSONAL_OPENID"
                else "PERSONAL_OPENID"
            )
        else:
            detail[field] = _different(detail[field])
        _exercise(v3_sessions, row)


@pytest.mark.parametrize("op", CASES["sharing"])
def test_sharing_receiver_progress(op, v3_sessions):
    row = _row(op)
    account = CASES["sharing"][op]["account"]
    state = CASES["sharing"][op]["state"]
    data = row["success"]
    details = data["receivers"]
    if len(details) == 1:
        other = {
            account: _different(details[0][account]),
            "amount": details[0]["amount"] + 1,
        }
        request = row["params"]["receivers"]
        request.append({**request[0], **other})
        details.append({**details[0], **other, "detail_id": "second"})
    for item in details:
        item["result"] = "SUCCESS"
    data[state] = "FINISHED"
    details.reverse()
    _exercise(v3_sessions, row, valid=True)
    old_id = details[0]["detail_id"]
    details[0]["detail_id"] = details[1]["detail_id"]
    _exercise(v3_sessions, row)
    details[0]["detail_id"] = old_id
    details[0]["result"] = "CLOSED"
    _exercise(v3_sessions, row, valid=True)
    details[0]["result"] = "PENDING"
    _exercise(v3_sessions, row)
    data[state] = "PROCESSING"
    _exercise(v3_sessions, row, valid=True)
    data["receivers"] = [details[0], dict(details[0], detail_id="duplicate")]
    _exercise(v3_sessions, row)
    data["receivers"] = details[1:]
    _exercise(v3_sessions, row, valid=True)
    data[state] = "FINISHED"
    _exercise(v3_sessions, row)
    data["receivers"] = []
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("op", CASES["sharing"])
def test_sharing_query_progress(op, v3_sessions):
    row = _row(op.removesuffix("create") + "get")
    state = CASES["sharing"][op]["state"]
    data = row["success"]
    assert data[state] == "FINISHED"
    data["receivers"][0]["result"] = "PENDING"
    _exercise(v3_sessions, row)
    data[state] = "PROCESSING"
    _exercise(v3_sessions, row, valid=True)
    data["receivers"].append(dict(data["receivers"][0]))
    _exercise(v3_sessions, row)


def test_combined_query_identity_scope(v3_sessions):
    for op in (
        "v3.partner.combineTransactions.get",
        "v3.partner.ecommerce.combineTransactions.get",
    ):
        row = _row(op)
        row["success"]["sub_orders"][0]["mchid"] = "1900000222"
        _exercise(v3_sessions, row, valid=".ecommerce." in op)
        row = _row(op)
        row["success"]["combine_mchid"] = "1900000222"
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
    for kind in ("amount", "num"):
        for outcome in ("success", "fail"):
            for key in ("success_" + kind, "fail_" + kind):
                batch.pop(key, None)
            field = outcome + "_" + kind
            batch[field] = batch["total_" + kind]
            _exercise(v3_sessions, row, valid=True)
            batch[field] += 1
            _exercise(v3_sessions, row)
            del batch[field]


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
        ('{"batch.id":"amount.total"}', "Invalid request parent"),
        ('{"batch.id":"receivers[].account"}', "Invalid request binding"),
        ('{"batch.id?":"id"}', "Invalid response binding path"),
        ('{"batch?.id":"id"}', "Invalid response binding path"),
        ('{"batch.id":"id?"}', "Invalid request binding path"),
        ('{"batch.id":"identity?.id"}', "Invalid request binding path"),
        ('{"batch.account_type":"account"}', "Invalid response binding"),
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
            {
                "Input": {
                    "id?": "text",
                    "amount": "uint",
                    "identity?": "Input",
                    "account": ["BASIC"],
                }
            },
            {
                "Output": {"batch?": "Batch"},
                "Batch": {"id?": "text", "account_type?": ["BASIC", "DEPOSIT"]},
            },
        )


@pytest.mark.parametrize("product", ["partner.", "partner.ecommerce."])
@pytest.mark.parametrize("suffix", ["getByTransactionId", "getByOutTradeNo"])
def test_payment_query_sub_app(product, suffix, v3_sessions):
    row = _row("v3." + product + "transactions." + suffix)
    data = row["success"]
    data["payer"] = {"sp_openid": "synthetic"}
    data["sub_appid"] = "wx0000000000000009"
    _exercise(v3_sessions, row, valid=True)
    data["payer"]["sub_openid"] = "synthetic-child"
    _exercise(v3_sessions, row, valid=True)
    for field in ("sp_openid", "sub_openid"):
        data["payer"][field] = "X" * 128
        _exercise(v3_sessions, row, valid=True)
        data["payer"][field] += "X"
        _exercise(v3_sessions, row)
        data["payer"][field] = "synthetic"
    del data["sub_appid"]
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("prefix", ["v3.", "v3.partner."])
@pytest.mark.parametrize("suffix", ["create", "getByMixTradeNo", "getByOutTradeNo"])
def test_medical_order_totals(prefix, suffix, v3_sessions):
    op = prefix + "medical.orders." + suffix
    for action in ("add", "reduce"):
        row = _row(op)
        row["success"][f"cash_{action}_detail"][0][f"cash_{action}_fee"] += 1
        _exercise(v3_sessions, row)
    row = _row(op, "relative")
    row["success"]["cash_reduce_detail"][0]["cash_reduce_fee"] -= 1
    _exercise(v3_sessions, row)
    row["success"]["wechat_pay_cash_fee"] = 1
    _exercise(v3_sessions, row)
    row = _row(op, "cash")
    row["success"]["med_ins_self_fee"] = 1
    _exercise(v3_sessions, row)
    row = _row(op)
    del row["success"]["med_ins_other_fee"]
    _exercise(v3_sessions, row, valid=True)
    row["success"]["cash_add_detail"][0]["cash_add_fee"] -= 1
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("prefix", ["v3.", "v3.partner."])
@pytest.mark.parametrize("missing", ["med_ins_cash_fee", "wechat_pay_cash_fee"])
def test_medical_query_uses_known_total(prefix, missing, v3_sessions):
    row = _row(prefix + "medical.orders.getByOutTradeNo")
    del row["success"][missing]
    _exercise(v3_sessions, row, valid=True)
    # The other sum is still fully specified.
    row["success"]["total_fee"] += 1
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("prefix", ["v3.", "v3.partner."])
def test_medical_unordered_item_binding(prefix, v3_sessions):
    row = _row(prefix + "medical.orders.create")
    parts = [
        {"cash_add_type": "FREIGHT", "cash_add_fee": 40},
        {"cash_add_type": "DEFAULT_ADD_TYPE", "cash_add_fee": 60},
    ]
    row["params"]["cash_add_detail"] = parts
    row["success"]["cash_add_detail"] = copy.deepcopy(parts[::-1])
    _exercise(v3_sessions, row, valid=True)
    first, second = row["success"]["cash_add_detail"]
    first["cash_add_fee"], second["cash_add_fee"] = 40, 60
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("prefix", ["v3.", "v3.partner."])
@pytest.mark.parametrize("suffix", ["create", "get"])
def test_parking_order_totals(prefix, suffix, v3_sessions):
    row = _row(prefix + "parking.orders." + suffix)
    amount = row["success"]["amount"]
    total = amount["total"]
    amount.update(payer_total=total - 1, discount_total=1)
    _exercise(v3_sessions, row, valid=True)
    amount["discount_total"] = 2
    _exercise(v3_sessions, row)
    del amount["discount_total"]
    amount["payer_total"] = total + 1
    _exercise(v3_sessions, row)


@pytest.mark.parametrize("suffix", ["create", "get"])
def test_overseas_departure_and_fee(suffix, v3_sessions):
    row = _row("v3.partner.ecommerce.overseas." + suffix)
    data = row["success"]
    data.update(charge_mchid=wire.MCH, charge_account_type="FEES", fee=13)
    total = data["amount"]
    data["departure_amount"] = total
    _exercise(v3_sessions, row, valid=True)
    for invalid in (total + 1, total - 13):
        data["departure_amount"] = invalid
        _exercise(v3_sessions, row)
    data.update(charge_mchid=data["sub_mchid"], charge_account_type="BASIC")
    _exercise(v3_sessions, row, valid=True)
    data["fee"] += 1
    _exercise(v3_sessions, row)
    del data["fee"]
    _exercise(v3_sessions, row, valid=True)
    data["departure_amount"] = total + 1
    _exercise(v3_sessions, row)
