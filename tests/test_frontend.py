"""Independent field-level expectations for local V3 launch parameters."""

import base64
import copy
import gc
import json
import weakref
from pathlib import Path

import pytest
import test_v3 as wire
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next import PartnerClient, frontend
from wechatpay_next.core.crypto import Signer
from wechatpay_next.exceptions import ConfigurationError, RequestError

CASES = [
    json.loads(x)
    for x in (Path(__file__).parent / "fixtures/frontend.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
]
APP = "wx0000000000000001"
MCH = "1900000001"
credentials = wire.credentials
v3_sessions = wire.sessions
MEDICAL = [row for row in wire.ROUTES if row["id"].endswith(".medical.orders.create")]


@pytest.fixture(scope="module")
def keys():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    return Signer(pem), key.public_key()


@pytest.mark.parametrize("case", CASES, ids=lambda x: x["method"])
def test_launch(case, keys, monkeypatch):
    params, expected = copy.deepcopy(case["params"]), copy.deepcopy(case["expected"])
    method = case["method"]
    signer, public = keys
    if method in ("payment", "choose_wx_pay", "transfer"):
        obj = frontend.Frontend(signer, APP, MCH, case["role"])
        if method == "transfer":
            assert obj.transfer(**params) == expected
            return
        stamp, nonce = (
            expected.get("timeStamp", expected.get("timestamp")),
            expected["nonceStr"],
        )
        monkeypatch.setattr(frontend.time, "time", lambda: int(stamp))
        monkeypatch.setattr(frontend.secrets, "token_hex", lambda _: nonce)
        actual = getattr(obj, method)(**params)
        app = params.get("sub_appid", APP)
        native = params.get("channel") == "app"
        package = ("" if native else "prepay_id=") + params["prepay_id"]
        raw = f"{app}\n{stamp}\n{nonce}\n{package}\n".encode()
        signature = base64.b64decode(
            actual.pop("sign" if native else "paySign"), validate=True
        )
        public.verify(signature, raw, padding.PKCS1v15(), hashes.SHA256())
        assert actual == expected
    else:
        if method == "medical_payment_launch" and "payment" in params:
            p = params["payment"]
            text = f"{params.get('appid', APP)}\n{p['timeStamp']}\n{p['nonceStr']}\n{p['package']}\n"
            p["paySign"] = expected["paySign"] = signer.sign(text.encode())
        original = copy.deepcopy(params)
        assert getattr(frontend, method)(**params) == expected
        assert params == original


def _medical_order(sessions, row, asynchronous=False):
    get, handler, _, platform, run = sessions
    contract = wire.CONTRACTS[row["id"]]
    client = get(contract["role"], row.get("partnerType"))
    handler.reset_mock()
    handler.return_value = wire.signed(platform, row["success"])
    create = wire.bind(client, wire.public_path(contract), asynchronous)
    result = create(**row["params"])
    return client, run(result) if asynchronous else result


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("row", MEDICAL, ids=lambda r: r["id"] + "-" + r["variant"])
def test_medical_launch_from_order(row, asynchronous, v3_sessions):
    client, order = _medical_order(v3_sessions, row, asynchronous)
    _, handler, public, *_ = v3_sessions
    params = row["params"]
    app = params["sub_appid"] if "sub_openid" in params else APP
    for channel in ("jsapi", "miniapp"):
        launch = client.frontend.medical_payment(order, channel=channel)
        expected = {"mixTradeNo": row["success"]["mix_trade_no"]}
        if channel == "jsapi":
            expected["appid"] = app
        if params["mix_pay_type"] != "INSURANCE_ONLY":
            stamp = launch.pop("timeStamp")
            nonce = launch.pop("nonceStr")
            package = "prepay_id=" + params["prepay_id"]
            expected.update(package=package, signType="RSA")
            public.verify(
                base64.b64decode(launch.pop("paySign"), validate=True),
                f"{app}\n{stamp}\n{nonce}\n{package}\n".encode(),
                padding.PKCS1v15(),
                hashes.SHA256(),
            )
        assert launch == expected
    handler.assert_called_once()


def test_medical_launch_requires_verified_source(v3_sessions, credentials, monkeypatch):
    row = next(row for row in MEDICAL if row["variant"] == "bank")
    client, order = _medical_order(v3_sessions, row)
    query = next(
        r
        for r in wire.ROUTES
        if r["id"] == "v3.partner.medical.orders.getByMixTradeNo"
        and r["partnerType"] == "bank"
    )
    _, queried = _medical_order(v3_sessions, query)
    original = order.model_copy(deep=True)

    def reject(*args):
        pytest.fail("untrusted order reached the signer")

    monkeypatch.setattr(Signer, "sign", reject)
    with PartnerClient(**credentials[0], partner_type="bank") as other:
        with pytest.raises(RequestError):
            other.frontend.medical_payment(order, channel="jsapi")
    with pytest.raises(RequestError):
        client.frontend.medical_payment(order, channel="app")
    for invalid in (order.model_copy(), original, queried, row["success"]):
        with pytest.raises(RequestError):
            client.frontend.medical_payment(invalid, channel="jsapi")
    for field in (
        "mix_trade_no",
        "out_trade_no",
        "prepay_id",
        "mix_pay_type",
        "appid",
        "sub_mchid",
        "sub_appid",
        "sub_openid",
    ):
        setattr(order, field, "changed")
        with pytest.raises(RequestError):
            client.frontend.medical_payment(order, channel="miniapp")
        setattr(order, field, getattr(original, field))
    order.cash_add_detail[0].cash_add_fee += 1
    with pytest.raises(RequestError):
        client.frontend.medical_payment(order, channel="miniapp")


def test_medical_launch_uses_original_optional_prepay_id(v3_sessions):
    row = copy.deepcopy(next(row for row in MEDICAL if row["variant"] == "bank_cash"))
    del row["success"]["prepay_id"]
    client, order = _medical_order(v3_sessions, row)
    expected = "prepay_id=" + row["params"]["prepay_id"]
    row["params"]["prepay_id"] = "changed"
    assert (
        client.frontend.medical_payment(order, channel="jsapi")["package"] == expected
    )


def test_medical_launch_rejects_equal_numbers_of_another_type(v3_sessions, monkeypatch):
    row = copy.deepcopy(next(row for row in MEDICAL if row["variant"] == "bank"))
    for data in (row["params"], row["success"]):
        data["cash_add_detail"][0]["cash_add_fee"] = 1
        data["wechat_pay_cash_fee"] = 401
        data["total_fee"] = 5001
    client, order = _medical_order(v3_sessions, row)
    launch = client.frontend.medical_payment
    assert launch(order, channel="miniapp")["mixTradeNo"] == order.mix_trade_no

    def reject(*args):
        pytest.fail("changed wire type reached the signer")

    monkeypatch.setattr(Signer, "sign", reject)
    for target, field, value in (
        (order, "total_fee", 5001.0),
        (order.cash_add_detail[0], "cash_add_fee", 1.0),
        (order.cash_add_detail[0], "cash_add_fee", True),
    ):
        original = getattr(target, field)
        assert value == original and type(value) is not type(original)
        setattr(target, field, value)
        with pytest.raises(RequestError):
            launch(order, channel="miniapp")
        setattr(target, field, original)


def test_only_pending_medical_orders_are_retained_weakly(v3_sessions):
    row = copy.deepcopy(next(row for row in MEDICAL if row["variant"] == "bank_cash"))
    client, order = _medical_order(v3_sessions, row)
    key, ref = id(order), weakref.ref(order)
    assert key in client.frontend._orders
    del order
    gc.collect()
    assert ref() is None and key not in client.frontend._orders
    row["success"].update(
        mix_pay_status="MIX_PAY_SUCCESS", self_pay_status="SELF_PAY_SUCCESS"
    )
    client, finished = _medical_order(v3_sessions, row)
    with pytest.raises(RequestError):
        client.frontend.medical_payment(finished, channel="jsapi")


@pytest.mark.parametrize("partner_type", ["service_provider", "platform"])
def test_partner_payment_launch(credentials, partner_type, monkeypatch):
    with PartnerClient(**credentials[0], partner_type=partner_type) as client:
        launch = client.frontend
        params = {"channel": "app", "platform": "ios", "prepay_id": "synthetic"}
        own = launch.payment(**params)
        assert (own["appId"], own["partnerId"]) == (client.app_id, client.mch_id)
        sub = launch.payment(**params, sub_appid="wxsub", sub_mchid="1900000109")
        assert (sub["appId"], sub["partnerId"]) == ("wxsub", "1900000109")
        for channel in ("jsapi", "miniapp"):
            launch.payment(channel=channel, prepay_id="synthetic", sub_appid="wxsub")

        def reject(*args):
            pytest.fail("Invalid sub-merchant number reached the signer")

        monkeypatch.setattr(Signer, "sign", reject)
        with pytest.raises(RequestError):
            launch.payment(**params, sub_appid="wxsub", sub_mchid=client.mch_id)


@pytest.mark.parametrize(
    "partner_type", ["bank", "channel", "payment_institution", "clearing"]
)
def test_partner_payment_launch_permissions(credentials, partner_type, monkeypatch):
    def reject(*args):
        pytest.fail("Unavailable payment launch reached the signer")

    with PartnerClient(**credentials[0], partner_type=partner_type) as client:
        monkeypatch.setattr(Signer, "sign", reject)
        launch = client.frontend
        for params in (
            {"channel": "app", "platform": "android"},
            {
                "channel": "app",
                "platform": "ios",
                "sub_appid": "wxsub",
                "sub_mchid": "1900000109",
            },
            {"channel": "jsapi"},
            {"channel": "miniapp", "sub_appid": "wxsub"},
        ):
            with pytest.raises(RequestError):
                launch.payment(prepay_id="synthetic", **params)
        with pytest.raises(RequestError):
            launch.choose_wx_pay(prepay_id="synthetic")


def test_launch_errors(keys):
    merchant = frontend.Frontend(keys[0], APP, MCH, "merchant")
    partner = frontend.Frontend(keys[0], APP, MCH, "partner")
    with pytest.raises(ConfigurationError):
        frontend.Frontend(keys[0], APP, MCH, "merchant", partner_type="platform")
    with pytest.raises(ConfigurationError):
        frontend.Frontend(keys[0], None, MCH, "merchant").payment(
            channel="jsapi", prepay_id="abc"
        )
    with pytest.raises(RequestError):
        merchant.payment(channel="jsapi", prepay_id="abc\n")
    with pytest.raises(RequestError):
        merchant.payment(channel="miniapp", prepay_id="abc", sub_appid="xx")
    with pytest.raises(RequestError):
        partner.payment(channel="app", platform="ios", prepay_id="abc", sub_appid="xx")
    with pytest.raises(RequestError):
        partner.transfer(channel="app", platform="ios", package_info="abc")
    with pytest.raises(RequestError):
        frontend.brand_member_attach(attach="a=1&cell=2", cell="3", card_id="1")
    with pytest.raises(RequestError):
        frontend.brand_member_launch(token="abc", expire_time="2020-01-01T00:00:00Z")
    with pytest.raises(RequestError):
        frontend.medical_payment_launch(
            channel="jsapi", appid=APP, mix_trade_no="no", mix_pay_type="CASH_ONLY"
        )
    with pytest.raises(RequestError):
        frontend.parking_repayment_launch(
            role="merchant",
            platform="miniapp",
            mchid=MCH,
            nonce_str="nonce",
            sub_openid="a",
            sub_appid=APP,
        )
    assert frontend.is_parking_repayment_due(
        dict(trade_state="SUCCESS", bank_type="BPA", user_repaid="N")
    )
    assert not frontend.is_parking_repayment_due(
        dict(trade_state="SUCCESS", bank_type="BPA", user_repaid="Y")
    )
