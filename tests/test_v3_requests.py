"""Check V3 request constraints before encryption, signing and transmission."""

import copy
import json
import re
from collections import defaultdict
from types import SimpleNamespace
from unittest.mock import patch

import pytest
import test_v3 as wire

from tools import protection
from wechatpay_next import RequestError
from wechatpay_next._generated.operations import OPERATIONS
from wechatpay_next.core.fields import protect

credentials = wire.credentials
v3_sessions = wire.sessions
CASES = json.loads((wire.FIXTURES / "v3-request-checks.json").read_text("utf-8"))
ROUTES = {(r["id"], r["variant"]): r for r in wire.ROUTES}


def _row(operation, variant="default"):
    return copy.deepcopy(ROUTES[operation, variant])


def _exercise(row, sessions, error=None):
    get, handler, merchant, platform, run = sessions
    contract = wire.CONTRACTS[row["id"]]
    original = copy.deepcopy(row["params"])
    for asynchronous in (False, True):
        client = get(contract["role"], row.get("partnerType"))
        handler.reset_mock()

        def call():
            result = wire.bind(client, wire.public_path(contract), asynchronous)(
                **row["params"]
            )
            return run(result) if asynchronous else result

        if error:
            with (
                patch.object(client._auth, "authorize") as sign,
                patch.object(client._auth.trust, "encrypt") as encrypt,
                pytest.raises(RequestError, match=re.escape(error)),
            ):
                call()
            encrypt.assert_not_called()
            sign.assert_not_called()
            handler.assert_not_called()
        else:
            handler.return_value = wire.signed(
                platform, row["success"], contract["status"]
            )
            call()
            handler.assert_called_once()
            request = handler.call_args.args[0]
            wire.check_request(request, row, merchant, platform)
            if "detail" in row["params"]:
                assert _compact(row["params"]["detail"]) in request.content
        assert original == row["params"]


@pytest.mark.parametrize("operation", CASES["combine"]["operations"])
def test_sub_order_merchant_binding(operation, v3_sessions):
    row = _row(operation)
    for data in (row["params"], row["body"]):
        orders = data["sub_orders"]
        orders.append(dict(orders[-1], out_trade_no="ExtraSubOrder"))
    _exercise(row, v3_sessions)
    for index, path in enumerate(CASES["combine"]["conflicts"]):
        bad = copy.deepcopy(row)
        bad["params"]["sub_orders"][index]["sub_mchid"] = wire.MCH
        _exercise(bad, v3_sessions, path + " " + CASES["combine"]["reason"])


@pytest.mark.parametrize("variant", ["default", "miniapp"])
def test_partner_jsapi_sub_appid_occurs_once(variant, v3_sessions):
    for product in ("", "ecommerce."):
        row = _row(f"v3.partner.{product}combineTransaction.jsapi", variant)
        _exercise(row, v3_sessions)
        for payload in (row["params"], row["body"]):
            first, second = payload["sub_orders"]
            second["sub_appid"] = first["sub_appid"]
        _exercise(
            row,
            v3_sessions,
            None if product else "only one sub_order may contain sub_appid",
        )


@pytest.mark.parametrize("case", CASES["opening"]["cases"])
def test_opening_channel_by_partner(case, v3_sessions):
    row = _row(CASES["opening"]["operation"], case["variant"])
    assert row["partnerType"] == case["partner_type"]
    assert ("channel_id" in row["params"]) == case["required"]
    _exercise(row, v3_sessions)
    if case["required"]:
        del row["params"]["channel_id"]
        _exercise(row, v3_sessions, "channel_id")
    else:
        row["params"]["channel_id"] = row["body"]["channel_id"] = wire.MCH
        _exercise(row, v3_sessions)
    for invalid in (None, "", False, "1" * 33):
        row["params"]["channel_id"] = invalid
        _exercise(row, v3_sessions, "channel_id")


@pytest.mark.parametrize("case", CASES["opening"]["cases"])
def test_opening_required_materials(case, v3_sessions):
    for field in case["materials"]:
        row = _row(CASES["opening"]["operation"], case["variant"])
        del row["params"]["subject_info"][field]
        _exercise(row, v3_sessions, field)


@pytest.mark.parametrize(
    ("variant", "path"),
    [
        ("individual", "contact_info.contact_id_doc_copy_back"),
        ("government", "identification_info.authorize_letter_copy"),
        ("institution", "identification_info.identification_back_copy"),
        ("default", "identification_info.identification_type"),
        ("default", "identification_info.identification_name"),
        ("default", "identification_info.identification_number"),
        ("default", "identification_info.identification_front_copy"),
        ("default", "identification_info.identification_address"),
    ],
)
def test_opening_missing_document(variant, path, v3_sessions):
    row = _row(CASES["opening"]["operation"], variant)
    parent, field = path.split(".")
    del row["params"][parent][field]
    _exercise(row, v3_sessions, field)


@pytest.mark.parametrize(
    ("variant", "path", "value"),
    [
        ("default", "contact_info.name", "Other"),
        ("default", "contact_info.id_card_number", "different"),
        (
            "micro",
            "identification_info.identification_type",
            "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
        ),
        ("micro", "subject_info.assist_prove_info.store_address_code", "4X"),
        ("default", "subject_info.business_licence_info.licence_number", "1" * 15),
        (
            "individual",
            "subject_info.business_licence_info.licence_number",
            "9" + "I" * 17,
        ),
        (
            "government",
            "subject_info.certificate_info.cert_type",
            "CERTIFICATE_TYPE_2394",
        ),
        (
            "institution",
            "subject_info.certificate_info.cert_type",
            "CERTIFICATE_TYPE_2389",
        ),
        ("others", "subject_info.certificate_info.cert_type", "CERTIFICATE_TYPE_2388"),
        ("others", "subject_info.certificate_info.cert_number", "A" * 17),
    ],
)
def test_opening_document_mismatch(variant, path, value, v3_sessions):
    row = _row(CASES["opening"]["operation"], variant)
    *parents, key = path.split(".")
    obj = row["params"]
    for parent in parents:
        obj = obj[parent]
    obj[key] = value
    _exercise(row, v3_sessions, key)


def test_opening_document_exceptions(v3_sessions):
    op = CASES["opening"]["operation"]
    row = _row(op)
    row["params"]["identification_info"] = _row(op, "government")["params"][
        "identification_info"
    ]
    _exercise(row, v3_sessions, "id_holder_type")
    row = _row(op, "bank")
    # The Hong Kong travel permit is two-sided despite its enum suffix.
    row["params"]["contact_info"]["contact_id_doc_type"] = (
        "IDENTIFICATION_TYPE_HONGKONG_PASSPORT"
    )
    _exercise(row, v3_sessions, "contact_id_doc_copy_back")
    micro = _row(op, "micro")
    micro["params"]["contact_info"] = _row(op, "bank")["params"]["contact_info"]
    _exercise(micro, v3_sessions, "contact_type")

    row = _row(op, "others")
    for data in (row["params"], row["body"]):
        data["subject_info"]["certificate_info"].update(
            cert_type="CERTIFICATE_TYPE_2400", cert_number="Alternative"
        )
        data["subject_info"]["is_finance_institution"] = False
    _exercise(row, v3_sessions)


def test_opening_code_and_attachments(v3_sessions):
    row = _row(CASES["opening"]["operation"])
    for data in (row["params"], row["body"]):
        data["business_code"] = "AB_0" * 32
        data["addition_info"] = {
            "confirm_mchid_list": [str(1900000010 + i) for i in range(20)],
            "business_addition_pics": [f"pic{i}" for i in range(5)],
        }
    _exercise(row, v3_sessions)
    for invalid in ("", "invalid-", "申请", "X" * 129):
        row["params"]["business_code"] = invalid
        _exercise(row, v3_sessions, "business_code")
    row["params"]["business_code"] = row["body"]["business_code"] = "A"
    _exercise(row, v3_sessions)
    for field, item in (
        ("confirm_mchid_list", "1900000030"),
        ("business_addition_pics", "pic5"),
    ):
        items = row["params"]["addition_info"][field]
        items.append(item)
        _exercise(row, v3_sessions, field)
        items.pop()


def test_opening_license_limits(v3_sessions):
    row = _row(CASES["opening"]["operation"], "individual")
    for data in (row["params"], row["body"]):
        data["subject_info"]["special_operation_list"] = [
            {"category_id": i + 1, "operation_copy_list": [f"pic{n}" for n in range(5)]}
            for i in range(5)
        ]
    _exercise(row, v3_sessions)
    items = row["params"]["subject_info"]["special_operation_list"]
    items[-1]["operation_copy_list"].append("pic5")
    _exercise(row, v3_sessions, "operation_copy_list")
    items[-1]["operation_copy_list"].pop()
    items.append({"category_id": 6})
    _exercise(row, v3_sessions, "special_operation_list")
    row = _row(CASES["opening"]["operation"], "bank")
    for data in (row["params"], row["body"]):
        data["subject_info"]["finance_institution_info"]["finance_license_pics"] = [
            f"pic{n}" for n in range(5)
        ]
    _exercise(row, v3_sessions)
    subject = row["params"]["subject_info"]
    subject["finance_institution_info"]["finance_license_pics"].append("pic5")
    _exercise(row, v3_sessions, "finance_license_pics")


@pytest.mark.parametrize(("owner", "maximum"), [(False, 4), (True, 3)])
def test_opening_optional_beneficiaries(owner, maximum, v3_sessions):
    row = _row(CASES["opening"]["operation"], "bank")
    for data in (row["params"], row["body"]):
        data["identification_info"]["owner"] = owner
        original = data["ubo_info_list"][1]
        data["ubo_info_list"] = [
            dict(original, ubo_id_doc_number=f"P000000{i}") for i in range(maximum)
        ]
    row["encryptedFields"].extend(
        f"ubo_info_list.{index}.{key}"
        for index in range(2, maximum)
        for key in ("ubo_id_doc_number", "ubo_id_doc_name", "ubo_id_doc_address")
    )
    _exercise(row, v3_sessions)
    items = row["params"]["ubo_info_list"]
    items.append(dict(items[-1], ubo_id_doc_number="P0000099"))
    _exercise(row, v3_sessions, "ubo_info_list")


PLATFORM_PREPAYS = pytest.mark.parametrize(
    ("operation", "variant", "partner_type"),
    [
        (op, variant, role)
        for op in CASES["subsidy"]["operations"]
        for variant in wire.CONTRACTS[op]["variants"]
        for role in wire.CONTRACTS[op]["partnerTypes"]
    ],
)


@PLATFORM_PREPAYS
def test_platform_order_numbers(operation, variant, partner_type, v3_sessions):
    row = _row(operation, variant)
    row["partnerType"] = partner_type
    if "sub_orders" in row["params"]:
        scenarios = {
            "combine_out_trade_no": "combine_app"
            if operation.endswith(".app")
            else "combine",
            "out_trade_no": "sub_order",
        }
    else:
        scenarios = {"out_trade_no": "transaction"}
    for field, scenario in scenarios.items():
        case = CASES["platform_numbers"][scenario]
        params, body = row["params"], row["body"]
        if scenario == "sub_order":
            params, body = params["sub_orders"][-1], body["sub_orders"][-1]
        for value in (*case["allowed"], "X" * 32):
            params[field] = body[field] = value
            _exercise(row, v3_sessions)
        for value in (*case["forbidden"], "", "X" * 33):
            params[field] = value
            _exercise(row, v3_sessions, field)
        params[field] = body[field]


@pytest.mark.parametrize(
    "operation", ["v3.partner.transaction.jsapi", "v3.partner.combineTransaction.app"]
)
def test_service_provider_number_on_shared_path(operation, v3_sessions):
    row = _row(operation)
    combined = "sub_orders" in row["params"]
    key = "combine_out_trade_no" if combined else "out_trade_no"
    for data in (row["params"], row["body"]):
        data[key] = "Ord|01"
        if combined:
            data["sub_orders"][-1]["out_trade_no"] = "Sub|01"
    _exercise(row, v3_sessions)
    row["params"][key] = "Ord|1"
    _exercise(row, v3_sessions, key)


@pytest.mark.parametrize(
    ("action", "field", "number", "segment"),
    [
        ("transactions.getByOutTradeNo", "out_trade_no", "X", "X"),
        ("transactions.close", "out_trade_no", "X", "X"),
        ("combineTransactions.get", "combine_out_trade_no", "X", "X"),
        ("combineTransactions.close", "combine_out_trade_no", "X", "X"),
        ("combineTransactions.get", "combine_out_trade_no", "X|", "X%7C"),
        ("combineTransactions.close", "combine_out_trade_no", "X|", "X%7C"),
    ],
)
def test_platform_order_number_follow_up(action, field, number, segment, v3_sessions):
    row = _row(f"v3.partner.ecommerce.{action}")
    row["target"] = row["target"].replace(row["params"][field], segment)
    row["params"][field] = number
    if row["success"] is not None:
        row["success"][field] = number
    for data in (row["params"], row["body"], row["success"]):
        if data and "sub_orders" in data:
            data["sub_orders"][-1]["out_trade_no"] = "S|"
    _exercise(row, v3_sessions)


@PLATFORM_PREPAYS
def test_subsidy_per_order(operation, variant, partner_type, v3_sessions):
    row = _row(operation, variant)
    row["partnerType"] = partner_type
    total = "total_amount" if "sub_orders" in row["params"] else "total"
    for amount in CASES["subsidy"]["valid"]:
        for data in (row["params"], row["body"]):
            # Each sub-order has its own ceiling, even when their sum exceeds it.
            for order in data.get("sub_orders", [data]):
                order["amount"][total] = CASES["subsidy"]["order_total"]
                order["settle_info"] = {
                    "profit_sharing": True,
                    "subsidy_amount": amount,
                }
        _exercise(row, v3_sessions)
    orders = row["params"].get("sub_orders", [row["params"]])
    for amount in CASES["subsidy"]["invalid"]:
        orders[-1]["settle_info"]["subsidy_amount"] = amount
        _exercise(row, v3_sessions, "subsidy_amount")
    for flags in ({}, {"profit_sharing": False}):
        orders[-1]["settle_info"] = {"subsidy_amount": 1, **flags}
        _exercise(row, v3_sessions, "profit_sharing")


def test_subsidy_field_type():
    from typing_extensions import get_type_hints

    from wechatpay_next.models.requests import EcommerceSettleInfo

    assert get_type_hints(EcommerceSettleInfo)["subsidy_amount"] is int


@pytest.mark.parametrize("operation", CASES["transfer"]["operations"])
@pytest.mark.parametrize("case", CASES["transfer"]["cases"])
def test_transfer_amount_and_name(operation, case, v3_sessions):
    row = _row(operation)
    for data in (row["params"], row["body"], row["success"]):
        if "transfer_amount" in data:
            data["transfer_amount"] = case["transfer_amount"]
    if case["named"]:
        row["params"]["user_name"] = row["body"]["user_name"] = "Synthetic Recipient"
        row["encryptedFields"] = ["user_name"]
    _exercise(row, v3_sessions, case.get("reason"))


def _compact(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _detail(size):
    goods = [
        {
            "merchant_goods_id": f"G{n}",
            "goods_name": "茶" * 245 + '"\\',
            "quantity": 1,
            "unit_price": 1,
        }
        for n in range(8)
    ]
    data = {"goods_detail": goods}
    goods[-1]["goods_name"] = ""
    chars, extra = divmod(size - len(_compact(data)), 3)
    goods[-1]["goods_name"] = "茶" * chars + "X" * extra
    assert len(_compact(data)) == size
    return data


@pytest.mark.parametrize("operation", CASES["detail"]["operations"])
def test_encoded_detail_size(operation, v3_sessions):
    row = _row(operation)
    limit = CASES["detail"]["max_bytes"]
    row["params"]["detail"] = row["body"]["detail"] = _detail(limit)
    _exercise(row, v3_sessions)
    row["params"]["detail"] = _detail(limit + 1)
    _exercise(row, v3_sessions, CASES["detail"]["reason"])


@pytest.mark.parametrize("order", CASES["redeem"]["orders"])
def test_coupon_order_identifiers(order, v3_sessions):
    row = _row(CASES["redeem"]["operation"], order["variant"])
    field = order["field"]
    number = order["number"]
    _exercise(row, v3_sessions)  # Both order identifiers can be present.
    original = row["params"][field]
    for values, reason in (
        ({}, order["required"]),
        ({number: original[number]}, "mchid"),
        ({number: original[number], "mchid": wire.MCH}, "sub_mchid"),
        (dict(original, sub_mchid=original["mchid"]), "sub_mchid"),
    ):
        bad = copy.deepcopy(row)
        bad["params"][field] = values
        _exercise(bad, v3_sessions, reason)
    for values in (
        {number: original[number], "mchid": "10008001"},
        {number: original[number], "mchid": wire.MCH, "sub_mchid": "10008002"},
    ):
        row["params"][field] = row["body"][field] = values
        _exercise(row, v3_sessions)


def test_encryption_inventory():
    expected = defaultdict(set)
    for row in wire.ROUTES:
        for key in ("encryptedFields", "encryptedQuery"):
            for path in row.get(key, []):
                expected[row["id"]].add(re.sub(r"\.\d+", "[]", path))
    for op, paths in CASES["additional_encrypted_fields"].items():
        expected[op].update(paths)
    actual = {op: set(v["encrypt"]) for op, v in OPERATIONS.items() if "encrypt" in v}
    assert actual == expected


def test_encrypt_only_exact_paths():
    trust = SimpleNamespace(encrypt=lambda value: "protected:" + value)
    op = OPERATIONS["v3.partner.subMerchants.applications.create"]
    fields = {
        "bank_account_info": {"account_name": "expected"},
        "future_object": {"account_name": "unrelated"},
        "subject_info": {
            "ubo_info_list": [{"ubo_id_doc_name": str(i)} for i in range(2)]
        },
    }
    old = copy.deepcopy(fields)
    protected = protect(op, fields, trust)
    assert fields == old
    assert protected["bank_account_info"]["account_name"] == "protected:expected"
    assert protected["future_object"] == fields["future_object"]
    assert protected["subject_info"]["ubo_info_list"] == [
        {"ubo_id_doc_name": "protected:0"},
        {"ubo_id_doc_name": "protected:1"},
    ]


@pytest.mark.parametrize(
    "path",
    [
        "items.secret",
        "items[].missing",
        "items[].number",
        "items[]",
        "items[].secret[]",
    ],
)
def test_generator_rejects_invalid_encryption_paths(tmp_path, monkeypatch, path):
    spec = tmp_path / "protection.json"
    spec.write_text(json.dumps({"example": [path]}))
    monkeypatch.setattr(protection, "SPEC", spec)
    models = {
        "Request": {"items?": "Item[]"},
        "Item": {"secret": "text", "number": "uint"},
    }
    with pytest.raises(ValueError, match="Invalid encryption path"):
        protection.bind_protection([{"id": "example", "params": "Request"}], models)
