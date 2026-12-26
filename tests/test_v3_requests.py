"""Check V3 request constraints before encryption, signing and transmission."""

import asyncio
import copy
import json
import re
from collections import defaultdict
from operator import attrgetter
from types import SimpleNamespace
from unittest.mock import patch

import pytest
import test_v3 as wire

from tools import protection
from wechatpay_next_py import RequestError
from wechatpay_next_py._generated.operations import OPERATIONS
from wechatpay_next_py.core.fields import protect

credentials = wire.credentials
v3_sessions = wire.sessions
CASES = json.loads((wire.FIXTURES / "v3-request-checks.json").read_text("utf-8"))
ROUTES = {(r["id"], r["variant"]): r for r in wire.ROUTES}


def _row(operation, variant="default"):
    return copy.deepcopy(ROUTES[operation, variant])


def _exercise(row, sessions, error=None):
    get, handler, merchant, platform = sessions
    contract = wire.CONTRACTS[row["id"]]
    original = copy.deepcopy(row["params"])
    method = attrgetter(wire.public_path(contract))
    for asynchronous in (False, True):
        client = get(contract["role"], row.get("partnerType"), asynchronous)
        handler.reset_mock()

        def call():
            result = method(client)(**row["params"])
            return asyncio.run(result) if asynchronous else result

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
