"""Reconciliation helpers must reject incomplete or inconsistent records."""

import hashlib

import pytest

from wechatpay_next_py import (
    RequestError,
    complaint_image_id,
    is_known_refund_status,
    is_known_trade_state,
    is_paid_transaction,
    matches_refund_amount,
    medical_id_digest,
)
from wechatpay_next_py.models.responses import TransactionAmount


def test_medical_digest():
    # Use a fictitious region code and a lowercase check character.
    assert medical_id_digest("ID_CARD", "000000900101019") == medical_id_digest(
        "ID_CARD", "00000019900101019x"
    )
    assert (
        medical_id_digest("FOREIGNER_PASSPORT", "aBc12")
        == hashlib.md5(b"ABC12", usedforsecurity=False).hexdigest()
    )
    with pytest.raises(RequestError):
        medical_id_digest("ID_CARD", "malformed")


def test_image_ids():
    prefix = "https://api.mch.weixin.qq.com/v3/merchant-service/images/"
    assert complaint_image_id(prefix + "A%2Bb%3D") == "A+b="
    for suffix in ("A%252Fb", "a/../b", "a?b", "a#test"):
        assert complaint_image_id(prefix + suffix) is None
    assert complaint_image_id(prefix.replace("api.", "other.") + "a") is None


def test_payment_helpers():
    assert is_known_refund_status("PROCESSING") and not is_known_trade_state("UNKNOWN")
    data = {
        "trade_state": "SUCCESS",
        "transaction_id": "test",
        "amount": {"total": 10, "currency": "CNY"},
    }
    assert is_paid_transaction(data)
    assert not is_paid_transaction(dict(data, amount={}))
    assert not is_paid_transaction(dict(data, trade_state="NOTPAY"))
    assert "CNY" not in repr(TransactionAmount(total=10, currency="CNY"))


def test_refund_helpers():
    source = [
        {"account": "AVAILABLE", "amount": 20},
        {"account": "UNAVAILABLE", "amount": 30},
    ]
    amount = dict(total=100, refund=50, currency="CNY")
    assert matches_refund_amount(
        dict(amount, from_=source), dict(amount, from_=source[::-1])
    )
    assert not matches_refund_amount(
        dict(amount, from_=source), dict(amount, from_=source[:1])
    )
    assert not matches_refund_amount(amount, dict(amount, currency="USD"))
