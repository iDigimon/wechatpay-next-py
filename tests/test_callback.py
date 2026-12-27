"""Independent, ephemeral cryptographic fixtures for all V3 event contracts."""

import asyncio
import base64
import copy
import json
import os
import re
import time
from pathlib import Path

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from wechatpay_next._generated.events import EVENTS
from wechatpay_next.callback import Notifications, ParkingFeeResponder
from wechatpay_next.exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    SignatureError,
)

CASES = [
    json.loads(x)
    for x in (Path(__file__).parent / "fixtures/callbacks.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
]
SERIAL = "PUB_KEY_ID_123"
MCH = "1900000001"
APP = "wx0000000000000001"


@pytest.fixture(scope="module")
def signing_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


@pytest.fixture(scope="module")
def config(signing_key):
    pem = signing_key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    )
    return dict(mch_id=MCH, api_v3_key=os.urandom(32), platform_keys={SERIAL: pem})


def _sign(raw, signing_key):
    stamp = str(int(time.time()))
    nonce = os.urandom(8).hex()
    data = f"{stamp}\n{nonce}\n".encode() + raw + b"\n"
    sig = signing_key.sign(data, padding.PKCS1v15(), hashes.SHA256())
    return {
        "Wechatpay-Timestamp": stamp,
        "Wechatpay-Nonce": nonce,
        "Wechatpay-Serial": SERIAL,
        "Wechatpay-Signature": base64.b64encode(sig).decode(),
    }


def _delivery(case, config, signing_key, *, damage=False):
    envelope = copy.deepcopy(case["envelope"])
    resource = envelope["resource"]
    nonce = os.urandom(len(resource["nonce"])).hex()[: len(resource["nonce"])]
    resource["nonce"] = nonce
    ciphertext = AESGCM(config["api_v3_key"]).encrypt(
        nonce.encode(),
        json.dumps(case["plaintext"], ensure_ascii=False).encode(),
        resource.get("associated_data", "").encode(),
    )
    if damage:
        ciphertext = ciphertext[:-1] + bytes([ciphertext[-1] ^ 1])
    resource["ciphertext"] = base64.b64encode(ciphertext).decode()
    raw = json.dumps(envelope, ensure_ascii=False, indent=1).encode()
    return _sign(raw, signing_key), raw


def _case(scenario, event=None):
    return copy.deepcopy(
        next(
            case
            for case in CASES
            if case["scenario"] == scenario
            and (event is None or case["envelope"]["event_type"] == event)
        )
    )


def test_callback_coverage():
    assert len(CASES) == len(EVENTS) == 89
    assert {(c["scenario"], c["envelope"]["event_type"]) for c in CASES} == {
        (e["scenario"], e["event"]) for e in EVENTS
    }


@pytest.mark.parametrize(
    "case", CASES, ids=lambda x: x["scenario"] + "-" + x["envelope"]["event_type"]
)
def test_callback_contract(case, config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    headers, raw = _delivery(case, config, signing_key)
    scenario = case["scenario"]
    event = receiver.parse(scenario, headers, raw)
    assert event.id == case["envelope"]["id"]
    assert (
        event.plaintext.model_dump(mode="json", by_alias=True, exclude_unset=True)
        == case["plaintext"]
    )
    if scenario.startswith("partner_invoice_"):
        assert receiver.parse_invoice(headers, raw) == event
    with pytest.raises(SignatureError):
        receiver.parse(scenario, headers, raw + b" ")
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key, damage=True))


def test_trusted_recipient(config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    args = _delivery(_case("partner_payment"), config, signing_key)
    assert receiver.for_sub_merchant("1900000109").parse("partner_payment", *args)
    with pytest.raises(ResponseError):
        receiver.for_sub_merchant("1900000100").parse("partner_payment", *args)
    with pytest.raises(RequestError):
        receiver.for_sub_merchant("1900000100").parse(
            "partner_payment", *args, sub_mchid="1900000109"
        )
    with pytest.raises(ResponseError):
        receiver.parse("payment", *args)
    with pytest.raises(ConfigurationError):
        Notifications(**config).parse("transfer_authorization", *args)
    with pytest.raises(ConfigurationError):
        Notifications(**dict(config, api_v3_key=b"short"))
    for scenario in [
        "payment",
        "combine",
        "profitsharing",
        "transfer",
        "favor_use",
        "partner_invoice_title",
    ]:
        args = _delivery(_case(scenario), config, signing_key)
        with pytest.raises(ResponseError):
            Notifications(**dict(config, mch_id="9000000000")).parse(scenario, *args)


@pytest.mark.parametrize("scenario", ["partner_payment", "partner_ecommerce_payment"])
def test_partner_payment_payer_app(scenario, config, signing_key):
    case = _case(scenario)
    payment = case["plaintext"]
    receiver = Notifications(**config, app_id=APP).for_sub_merchant(
        payment["sub_mchid"]
    )
    payment["payer"]["sub_openid"] = "synthetic-sub-user"
    payment.pop("sub_appid", None)
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))

    payment["sub_appid"] = "wxsub"
    receiver.parse(scenario, *_delivery(case, config, signing_key))
    del payment["payer"]["sub_openid"]
    receiver.parse(scenario, *_delivery(case, config, signing_key))


@pytest.mark.parametrize("scenario", ["pay_score_order", "partner_pay_score_order"])
@pytest.mark.parametrize(
    "changes",
    [
        {"paid_amount": 1, "paying_amount": 399},
        {"paid_amount": 401},
        {"paying_amount": 1},
        {"total_amount": 401, "paid_amount": 401},
    ],
)
def test_pay_score_collection_mismatch(scenario, changes, config, signing_key):
    case = _case(scenario, "PAYSCORE.USER_PAID")
    collection = case["plaintext"]["collection"]
    collection.pop("details")
    collection.update(changes)
    with pytest.raises(ResponseError):
        Notifications(**config, app_id=APP).parse(
            scenario, *_delivery(case, config, signing_key)
        )


@pytest.mark.parametrize("scenario", ["pay_score_order", "partner_pay_score_order"])
def test_pay_score_collection_presence(scenario, config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    case = _case(scenario, "PAYSCORE.USER_PAID")
    order = case["plaintext"]
    total = order.pop("total_amount")
    receiver.parse(scenario, *_delivery(case, config, signing_key))

    collection = order.pop("collection")
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))
    order["total_amount"] = total
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))
    order["total_amount"] = 0
    order["post_discounts"][0]["amount"] = order["post_payments"][0]["amount"]
    receiver.parse(scenario, *_delivery(case, config, signing_key))
    order.pop("total_amount")
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))

    confirmed = _case(scenario, "PAYSCORE.USER_CONFIRM")
    confirmed["plaintext"]["collection"] = collection
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(confirmed, config, signing_key))


@pytest.mark.parametrize("scenario", ["pay_score_order", "partner_pay_score_order"])
@pytest.mark.parametrize(
    "change", ["post_payments", "post_discounts", "too_much", "zero", "description"]
)
def test_pay_score_paid_details(scenario, change, config, signing_key):
    case = _case(scenario, "PAYSCORE.USER_PAID")
    data = case["plaintext"]
    if change == "zero":
        data.pop("collection")
        data["total_amount"] = 0
    elif change == "too_much":
        data["collection"]["details"][0]["amount"] += 1
    elif change == "description":
        data["state_description"] = "USER_CONFIRM"
    else:
        data[change][0]["amount"] += 1
    with pytest.raises(ResponseError):
        Notifications(**config, app_id=APP).parse(
            scenario, *_delivery(case, config, signing_key)
        )


@pytest.mark.parametrize(
    ("event", "required"),
    [
        ("PAYSCORE.USER_PAID", "notify_url"),
        ("PAYSCORE.USER_CONFIRM", "state_description"),
    ],
)
def test_pay_score_event_fields(event, required, config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    direct = _case("pay_score_order", event)
    del direct["plaintext"][required]
    with pytest.raises(ResponseError):
        receiver.parse("pay_score_order", *_delivery(direct, config, signing_key))
    scenario = "partner_pay_score_order"
    partner = _case(scenario, event)
    data = partner["plaintext"]
    data.pop(required, None)
    receiver = receiver.for_sub_merchant(data["sub_mchid"])
    receiver.parse(scenario, *_delivery(partner, config, signing_key))
    data.pop("sub_appid")
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(partner, config, signing_key))


@pytest.mark.parametrize("scenario", ["pay_score_order", "partner_pay_score_order"])
def test_pay_score_risk_limit(scenario, config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    case = _case(scenario, "PAYSCORE.USER_PAID")
    data = case["plaintext"]
    data["risk_fund"]["amount"] = data["total_amount"] - 1
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))
    data["risk_fund"]["name"] = "ESTIMATE_ORDER_COST"
    receiver.parse(scenario, *_delivery(case, config, signing_key))


def test_envelope_and_state(config, signing_key):
    receiver = Notifications(**config)
    for override in [
        {"event_type": "REFUND.SUCCESS"},
        {"id": ""},
        {"create_time": "2024-02-31T00:00:00Z"},
        {"resource_type": "plain"},
        {"summary": None},
    ]:
        case = _case("payment")
        case["envelope"].update(override)
        with pytest.raises(ResponseError):
            receiver.parse("payment", *_delivery(case, config, signing_key))
    for override in [
        {"algorithm": "AES"},
        {"original_type": "refund"},
        {"nonce": "shortonly"},
    ]:
        case = _case("payment")
        case["envelope"]["resource"].update(override)
        with pytest.raises(ResponseError):
            receiver.parse("payment", *_delivery(case, config, signing_key))
    case = _case("payment")
    case["plaintext"]["trade_state"] = "NOTPAY"
    with pytest.raises(ResponseError):
        receiver.parse("payment", *_delivery(case, config, signing_key))
    for raw in [b"garbage", b'{"id":0,"id":1}', b'{"id":NaN}']:
        with pytest.raises(ResponseError):
            receiver.parse("payment", _sign(raw, signing_key), raw)
        with pytest.raises(SignatureError):
            receiver.parse("payment", {}, raw)


def test_replies():
    assert Notifications.acknowledge().status == 204
    assert Notifications.acknowledge().body == b""
    assert (
        json.loads(Notifications.acknowledge_business_circle().body)["code"]
        == "SUCCESS"
    )
    assert Notifications.reject().status == 500
    assert json.loads(Notifications.reject().body)["code"] == "FAIL"


def test_parking_reply(config, signing_key):
    merchant_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    responder = ParkingFeeResponder(
        **config,
        parking_info_scv_url="https://example.com/parking%2Ffee",
        merchant_serial_no="AF",
        merchant_private_key=merchant_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
    )
    args = _delivery(_case("partner_parking_fee"), config, signing_key)
    result = dict(
        code="SUCCESS",
        message="成功",
        total_amount=500,
        paid_amount=200,
        payable_amount=300,
        parking_timestamp=950,
        parking_state="PARKING_STATUS_PARKING",
        pay_state="PAY_STATUS_UNPAID",
    )
    reply = responder.respond(*args, lambda _: result)
    assert reply.status == 200
    assert json.loads(reply.body) == result
    fields = dict(re.findall(r'([a-z_]+)="([^"]+)"', reply.headers["Authorization"]))
    data = (
        f"POST\n/parking%2Ffee\n{fields['timestamp']}\n{fields['nonce_str']}\n".encode()
        + reply.body
        + b"\n"
    )
    merchant_key.public_key().verify(
        base64.b64decode(fields["signature"]), data, padding.PKCS1v15(), hashes.SHA256()
    )
    with pytest.raises(RequestError):
        responder.respond(*args, lambda _: dict(result, payable_amount=301))

    async def lookup(event):
        assert event.scenario == "partner_parking_fee"
        return {"code": "FAIL", "message": "查无记录"}

    assert (
        json.loads(asyncio.run(responder.respond_async(*args, lookup)).body)["code"]
        == "FAIL"
    )


@pytest.mark.parametrize(
    ("scenario", "fields"),
    [
        ("payment", {"transaction_id": ""}),
        (
            "payment",
            {
                "amount": {
                    "currency": "CNY",
                    "payer_currency": "CNY",
                    "total": 99,
                    "payer_total": 100,
                }
            },
        ),
        (
            "refund",
            {
                "amount": {
                    "total": 100,
                    "refund": 101,
                    "payer_total": 70,
                    "payer_refund": 0,
                }
            },
        ),
        (
            "refund",
            {
                "amount": {
                    "total": 100,
                    "refund": 20,
                    "payer_total": 70,
                    "payer_refund": 21,
                }
            },
        ),
        (
            "partner_profitsharing",
            {
                "receiver": {
                    "type": "MERCHANT_ID",
                    "account": "1999999000",
                    "amount": 3,
                    "description": "测试",
                }
            },
        ),
        ("transfer_batch", {"total_amount": 1}),
        ("transfer", {"transfer_amount": 0}),
        ("medical_payment", {"total_fee": 1000}),
        ("partner_ecommerce_withdrawal", {"amount": -1}),
        ("business_circle_refund", {"pay_amount": 200, "refund_amount": 201}),
    ],
)
def test_bad_amount_or_recipient(scenario, fields, config, signing_key):
    case = _case(scenario)
    case["plaintext"].update(fields)
    with pytest.raises(ResponseError):
        Notifications(**config, app_id=APP).parse(
            scenario, *_delivery(case, config, signing_key)
        )


def test_reject_repeated_combined_orders(config, signing_key):
    case = _case("combine")
    items = case["plaintext"]["sub_orders"]
    items[1]["out_trade_no"] = items[0]["out_trade_no"]
    with pytest.raises(ResponseError):
        Notifications(**config, app_id=APP).parse(
            "combine", *_delivery(case, config, signing_key)
        )


def test_invoice_fallback_and_header_tampering(config, signing_key):
    receiver = Notifications(**config, app_id=APP)
    case = _case("partner_invoice_title")
    case["envelope"]["resource_type"] = "encryptresource"
    args = _delivery(case, config, signing_key)
    assert receiver.parse_invoice(*args).scenario == "partner_invoice_title"
    headers, raw = args
    for bad in [
        {"Wechatpay-Serial": "PUB_KEY_ID_9999"},
        {"wechatpay-serial": SERIAL},
        {"Wechatpay-Timestamp": "1"},
        {"Wechatpay-Signature-Type": "unsupported"},
    ]:
        with pytest.raises(SignatureError):
            receiver.parse_invoice({**headers, **bad}, raw)


def test_example_checks_local_order(config, signing_key):
    from examples.payments import verify_payment

    case = _case("payment")
    receiver = Notifications(**config, app_id=APP)
    delivery = _delivery(case, config, signing_key)
    number = case["plaintext"]["out_trade_no"]
    total = case["plaintext"]["amount"]["total"]
    identifier, payment = verify_payment(
        receiver, *delivery, number=number, total=total
    )
    assert identifier == case["envelope"]["id"]
    assert payment.out_trade_no == number
    for order, amount in [(number + "X", total), (number, total + 1)]:
        with pytest.raises(ValueError, match="local order"):
            verify_payment(receiver, *delivery, number=order, total=amount)


@pytest.mark.parametrize("scenario", ["partner_combine", "partner_ecommerce_combine"])
def test_combined_notification_requires_bound_merchant(config, signing_key, scenario):
    receiver = Notifications(**config, app_id=APP)
    case = _case(scenario)
    assert (
        receiver.parse(scenario, *_delivery(case, config, signing_key)).scenario
        == scenario
    )
    case["plaintext"]["sub_orders"][0]["mchid"] = "1900000222"
    with pytest.raises(ResponseError):
        receiver.parse(scenario, *_delivery(case, config, signing_key))
