"""Independent field-level expectations for local V3 launch parameters."""

import base64
import copy
import json
from pathlib import Path

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next_py import frontend
from wechatpay_next_py.core.crypto import Signer
from wechatpay_next_py.exceptions import ConfigurationError, RequestError

CASES = [
    json.loads(x)
    for x in (Path(__file__).parent / "fixtures/frontend.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
]
APP = "wx0000000000000001"
MCH = "1900000001"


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


def test_launch_errors(keys):
    merchant = frontend.Frontend(keys[0], APP, MCH, "merchant")
    partner = frontend.Frontend(keys[0], APP, MCH, "partner")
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
