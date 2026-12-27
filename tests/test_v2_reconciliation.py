"""Exercise V2 payment details and recipient rules through signed XML."""

import pytest
import test_v2 as wire

from wechatpay_next import RequestError, ResponseError, v2

ROLES = pytest.mark.parametrize(
    "samples", [wire.SAMPLES, wire.PARTNERS], ids=["merchant", "partner"]
)
MODES = pytest.mark.parametrize("aio", [False, True], ids=["sync", "async"])


def _case(samples, name):
    return next(r for r in samples if r["name"] == name)


def _paid(samples):
    row = _case(samples, "pay.orderQuery")
    return row, {
        **row["success"],
        "trade_state": "SUCCESS",
        "transaction_id": "42000000000000001234",
        "openid": "synthetic-payer",
        "trade_type": "JSAPI",
        "bank_type": "CFT",
        "time_end": "20261211101900",
        "total_fee": "100",
        "cash_fee": "90",
        "coupon_fee": "10",
        "coupon_count": "2",
        "coupon_type_1": "CASH",
        "coupon_fee_0": "7",
        "coupon_fee_1": "3",
        "coupon_type_0": "NO_CASH",
        "settlement_total_fee": "93",
    }


@ROLES
@MODES
def test_settlement_by_coupon_index(samples, aio):
    row, data = _paid(samples)

    def query():
        return wire._call_v2_case(aio, row, row["params"], data)

    assert query().settlement_total_fee == "93"
    for amount in ("90", "97", "100"):
        data["settlement_total_fee"] = amount
        with pytest.raises(ResponseError):
            query()
    # Without a type, the unclassified amount may be a cash coupon.
    del data["coupon_type_0"]
    assert query().settlement_total_fee == "100"
    data.update(coupon_type_0="CASH")
    assert query().settlement_total_fee == "100"
    del data["coupon_fee_0"]
    assert query().settlement_total_fee == "100"


@ROLES
def test_payment_notification_settlement_and_sub_app(samples):
    _, data = _paid(samples)
    del data["trade_state"]
    partner = samples is wire.PARTNERS
    cls = v2.PartnerClient if partner else v2.Client
    with cls(credentials=wire.CREDENTIALS) as client:

        def parse():
            return client.notifications.parse(
                "payment", wire.xml(data, "MD5"), sub_mch_id=data.get("sub_mch_id")
            )

        assert parse().settlement_total_fee == "93"
        data["settlement_total_fee"] = "100"
        with pytest.raises(ResponseError):
            parse()
        if partner:
            data.update(settlement_total_fee="93", sub_appid="wxExampleChild")
            assert parse().sub_appid == "wxExampleChild"
            for invalid in ("", "   ", "X" * 129):
                data["sub_openid"] = invalid
                with pytest.raises(ResponseError):
                    parse()
            data["sub_openid"] = "synthetic-child"
            assert parse().sub_openid == "synthetic-child"
            del data["sub_appid"]
            with pytest.raises(ResponseError):
                parse()


@MODES
@pytest.mark.parametrize(
    "operation", ["pay.microPay", "pay.orderQuery", "papay.orderQuery"]
)
def test_sub_openid_requires_sub_app(aio, operation):
    row = _case(wire.PARTNERS, operation)
    params = dict(row["params"])
    if operation == "pay.microPay":
        params["sub_appid"] = "wxExampleChild"
    reply = {
        **row["success"],
        "sub_appid": params.get("sub_appid", "wxExampleChild"),
        "sub_openid": "synthetic-child",
    }
    assert wire._call_v2_case(aio, row, params, reply).sub_openid == "synthetic-child"
    for invalid in ("", "   ", "X" * 129):
        with pytest.raises(ResponseError):
            wire._call_v2_case(aio, row, params, {**reply, "sub_openid": invalid})
    del reply["sub_appid"]
    with pytest.raises(ResponseError):
        wire._call_v2_case(aio, row, params, reply)


@ROLES
@MODES
@pytest.mark.parametrize("operation", ["pay.refundQuery", "papay.refundQuery"])
def test_refund_totals_and_optional_success_time(samples, aio, operation):
    row = _case(samples, operation)
    params = {
        **row["params"],
        "offset": 0,
        "out_trade_no": row["success"]["out_trade_no"],
    }
    params.pop("out_refund_no", None)
    reply = {
        **row["success"],
        "total_refund_count": "1",
        "refund_fee": "50",
        "refund_success_time_0": "2026-12-11 10:19:00",
    }

    def query(**change):
        return wire._call_v2_case(aio, row, params, {**reply, **change})

    assert query().refund_count == "1"
    for change in (
        {"refund_fee": "51"},
        {"refund_fee": "49"},
        {"refund_status_0": "PROCESSING"},
        {"refund_success_time_0": "2026-02-30 10:19:00"},
    ):
        with pytest.raises(ResponseError):
            query(**change)
    assert query(total_refund_count="2", refund_fee="51").refund_fee == "51"
    del reply["refund_success_time_0"]
    assert query(refund_status_0="PROCESSING").refund_count == "1"
    del reply["total_refund_count"]
    assert query(refund_fee="51").refund_fee == "51"


@MODES
def test_partner_receiver_relation_by_principal(aio):
    row = _case(wire.PARTNERS, "pay.profitSharingAddReceiver")
    sub = row["params"]["sub_mch_id"]

    def add(relation, *, brand, **extra):
        owner = {"brand_mch_id": "1900000333"} if brand else {"sub_mch_id": sub}
        receiver = {**row["params"]["receiver"], "relation_type": relation, **extra}
        reply = dict(row["success"])
        del reply["sub_mch_id"]
        return wire._call_v2_case(
            aio, row, {**owner, "receiver": receiver}, {**reply, **owner}
        )

    for relation in (
        "SUPPLIER",
        "DISTRIBUTOR",
        "SERVICE_PROVIDER",
        "PLATFORM",
        "STAFF",
        "OTHERS",
    ):
        assert add(relation, brand=True).result_code == "SUCCESS"
    assert add("STORE", brand=False).result_code == "SUCCESS"
    assert add("CUSTOM", brand=False, custom_relation="合作").result_code == "SUCCESS"
    with pytest.raises(RequestError):
        add("CUSTOM", brand=True, custom_relation="合作")
    for relation, brand in (
        ("STORE", True),
        ("CUSTOM", False),
        ("PLATFORM", False),
        ("OTHERS", False),
    ):
        with pytest.raises(RequestError):
            add(relation, brand=brand)
