"""Bind signed, decrypted resources to the trusted callback configuration."""

from __future__ import annotations

from typing import Any, Optional

from ..exceptions import ResponseError

_NO_SUB = {
    "partner_security",
    "partner_complaint",
    "partner_favor_use",
    "partner_brand_member",
    "partner_parking_fee",
    "partner_delivery_plan",
    "partner_product_coupon",
}
_COMBINE_KEYS = {"combine_appid", "combine_mchid", "combine_out_trade_no", "sub_orders"}
_MERCHANT_KEYS = {"mchid", "mch_id", "sp_mchid"}


def allows_sub(scenario: str) -> bool:
    """Check whether a scenario can carry a sub-merchant identity."""
    return scenario.startswith("partner_") and scenario not in _NO_SUB


def _require(condition: bool) -> None:
    if not condition:
        raise ResponseError(
            "Notification does not match the expected recipient or event"
        )


def _state(rule: dict, value: dict) -> None:
    if "state" in rule:
        _require(value.get(rule["state"]) == rule["value"])
    scenario = rule["scenario"]
    if scenario.endswith("refund") and rule["original"] == "refund":
        _require((value.get("refund_status") == "SUCCESS") == ("success_time" in value))
    if scenario in ("complaint", "partner_complaint"):
        _require(
            (rule["event"] == "COMPLAINT.CREATE")
            == (value.get("action_type") == "CREATE_COMPLAINT")
        )
    if scenario == "transfer_authorization":
        _require((value.get("state") == "CLOSED") == ("close_info" in value))
    if scenario in ("pay_score_order", "partner_pay_score_order"):
        if rule["event"] == "PAYSCORE.USER_PAID":
            _require("state_description" not in value)
            _require(scenario == "partner_pay_score_order" or "notify_url" in value)
        elif scenario == "pay_score_order":
            _require(value.get("state_description") == "USER_CONFIRM")
    if rule["event"] == "TRANSACTION.PAY_BACK":
        _require(value.get("bank_type") == "BPA" and value.get("user_repaid") == "Y")
    if scenario == "partner_brand_member" and rule["original"] != "point_coupon":
        _require(
            not {
                "record_id",
                "exchange_coupon_template_id",
                "deduct_points",
                "product_coupon_id",
                "product_coupon_stock_type",
                "stock_id",
            }
            & value.keys()
        )
    if scenario == "partner_product_coupon":
        if rule["event"] == "PRODUCT_COUPON_SP.SEND":
            _require(
                not {"task_id", "task_state", "image_generation_type"} & value.keys()
            )
        else:
            _require(
                not {"stock_id", "coupon_code", "product_coupon_id"} & value.keys()
            )


def check_recipient(
    rule: dict,
    value: dict[str, Any],
    merchant: str,
    sub: Optional[str],
    app: Optional[str],
) -> None:
    """Reject unexpected roles, recipients or states after model validation."""
    _state(rule, value)
    scenario = rule["scenario"]
    partner = rule["role"] == "partner"
    kind = scenario.removeprefix("partner_")
    if kind in ("combine", "ecommerce_combine"):
        _require(value.get("combine_mchid") == merchant)
        _require(app is None or value.get("combine_appid") == app)
        _require(
            not (
                _MERCHANT_KEYS
                | {
                    "appid",
                    "sp_appid",
                    "sub_mchid",
                    "sub_appid",
                    "out_trade_no",
                    "transaction_id",
                }
            )
            & value.keys()
        )
        orders = value["sub_orders"]
        _require(1 <= len(orders) <= 50 if partner else 2 <= len(orders) <= 10)
        for key in ("out_trade_no", "transaction_id"):
            _require(len({row[key] for row in orders}) == len(orders))
        for order in orders:
            if partner:
                _require(order["mchid"] == merchant)
                _require("sub_openid" not in order or "sub_appid" in order)
            else:
                _require(not {"sub_mchid", "sub_appid", "sub_openid"} & order.keys())
            _require(order.get("trade_state") == "SUCCESS")
            _require(sub is None or order.get("sub_mchid") == sub)
        return

    _require(not _COMBINE_KEYS & value.keys())
    if kind.endswith("profitsharing"):
        # The top-level merchant is the sender. Bind the receiving account instead.
        receiver = value.get("receiver", {})
        _require(receiver.get("account") == merchant)
        _require(receiver.get("type") == "MERCHANT_ID")
        _require(
            "mchid" not in value
            if partner
            else "sp_mchid" not in value and "sub_mchid" not in value
        )
        _require(sub is None or value.get("sub_mchid") == sub)
        return

    if app is not None:
        for key in ("appid", "sp_appid"):
            _require(key not in value or value[key] == app)
    if kind.startswith("business_circle_"):
        _require(value.get("mchid") == (sub or merchant))
        _require(not {"sp_mchid", "sp_appid", "sub_mchid", "sub_appid"} & value.keys())
        return

    if kind == "merchant_notify":
        inner = value["message_content"]
        code = inner["merchant_code"]
        _require(sub is None or code == sub)
        for data in (value, inner):
            _require(not {"mchid", "appid"} & data.keys())
            _require(data.get("sp_mchid", merchant) == merchant)
            _require(data.get("sub_mchid", code) == code)
        return

    if sub is not None:
        _require(value.get("sub_mchid") == sub)
    if not partner:
        for key in ("sub_mchid", "sub_appid", "sub_openid"):
            _require(
                key not in value
                or (kind == "mobile_plus_contract" and value[key] == "")
            )
    elif allows_sub(scenario):
        _require(value.get("sub_mchid") != merchant)
    elif kind != "complaint":
        _require("sub_mchid" not in value and "sub_appid" not in value)

    # The payer's identifier is not interchangeable with the receiver's.
    for key in _MERCHANT_KEYS:
        _require(key not in value or value[key] == merchant)
    if kind in ("payment", "refund", "ecommerce_payment", "ecommerce_refund"):
        _require(value.get("sp_mchid" if partner else "mchid") == merchant)
        _require("mch_id" not in value)
        if partner:
            _require(not {"mchid", "appid"} & value.keys())
            if kind in ("payment", "ecommerce_payment"):
                _require("sub_openid" not in value["payer"] or "sub_appid" in value)
        else:
            _require(not {"sp_mchid", "sp_appid"} & value.keys())
    elif kind == "favor_use":
        _require(value.get("stock_creator_mchid") == merchant)
    elif kind == "transfer":
        _require(value.get("mch_id") == merchant)
    elif kind == "transfer_authorization":
        _require(value.get("appid") == app)
    elif kind == "transfer_batch":
        _require("mch_id" not in value)
    elif kind == "complaint":
        _require(partner or value.get("complainted_mchid", merchant) == merchant)
    elif kind == "medical_payment":
        _require(value.get("appid") == app and not _MERCHANT_KEYS & value.keys())
        _require(("sub_mchid" in value) == ("sub_appid" in value))
    elif kind.startswith("invoice_"):
        _require(value.get("mchid") == merchant)
        _require(
            not {"mch_id", "sp_mchid", "appid", "sp_appid", "sub_appid"} & value.keys()
        )
    elif kind in ("brand_member", "parking_fee", "delivery_plan", "product_coupon"):
        _require(not _MERCHANT_KEYS & value.keys())
        if kind == "parking_fee":
            _require("appid" not in value and "sub_openid" not in value)
    elif kind.startswith("parking_") or (partner and kind == "traffic_refund"):
        _require(value.get("sp_mchid") == merchant and "mchid" not in value)
    elif kind.startswith(("pay_score_", "mobile_plus_", "traffic_refund")):
        _require(
            value.get("mchid", value.get("mch_id")) == merchant
            and "sp_mchid" not in value
        )
        if kind == "pay_score_order":
            _require("sub_openid" not in value or "sub_appid" in value)
    elif partner:
        _require("mchid" not in value and "appid" not in value)
    else:
        _require("sp_mchid" not in value and "sp_appid" not in value)
