"""Cross-field checks on money and payment state after V3 resource validation."""

from __future__ import annotations

import re

from ..core._response import check_finished_batch
from ..exceptions import ResponseError
from ..models import parse_response


def _require(valid: bool) -> None:
    if not valid:
        raise ResponseError("Inconsistent notification amount or payment state")


def _payment(row: dict, *, combined: bool = False, traffic: bool = False) -> None:
    amount = row["amount"]
    total = amount["total_amount" if combined else "total"]
    paid = amount.get("payer_amount" if combined else "payer_total", 0)
    _require(total > 0 and 0 <= paid <= total)
    _require(
        0 <= amount.get("discount_total", row.get("discount_total", 0)) <= total - paid
    )
    discounts = 0
    for promo in row.get("promotion_detail", []):
        discount = promo.get("amount", 0)
        discounts += discount
        _require(discount >= 0 and discounts <= (total if traffic else total - paid))
        funds = [
            promo.get(k, 0)
            for k in (
                "wxpay_contribute"
                if row.get("trade_type") == "AUTH"
                else "wechatpay_contribute",
                "merchant_contribute",
                "other_contribute",
            )
        ]
        _require(min(funds) >= 0 and sum(funds) <= promo.get("amount", total))
        if not traffic:
            _require(sum(n > 0 for n in funds) <= 1)
            amounts = [
                g.get("discount_amount", 0) for g in promo.get("goods_detail", [])
            ]
            _require(all(n >= 0 for n in amounts) and sum(amounts) <= discount)
    if not traffic:
        _require(
            bool(row["out_trade_no"])
            and bool(row["transaction_id"])
            and bool(row["success_time"])
        )
    elif row.get("trade_type") == "AUTH":
        if row["trade_state"] == "SUCCESS":
            _require(bool(row.get("transaction_id")) and bool(row.get("success_time")))
            _require(bool(row.get("bank_type")) and "payer_total" in amount)
        else:
            _require("transaction_id" not in row and "success_time" not in row)
    if "user_repaid" in row:
        _require(row["trade_state"] == "SUCCESS" and row.get("bank_type") == "BPA")


def _batch(data: dict) -> None:
    counts = {"success_num", "success_amount", "fail_num", "fail_amount"}
    _require(0 < data["total_num"] <= 3000 and data["total_amount"] > 0)
    if data["batch_status"] == "CLOSED":
        _require(
            bool(data.get("mchid"))
            and bool(data.get("close_reason"))
            and not counts & data.keys()
        )
        return
    _require("close_reason" not in data and all(data[k] >= 0 for k in counts))
    check_finished_batch(data)


def _withdrawal(data: dict) -> None:
    day_end = data["status"] in ("FINISHED", "ABNORMAL")
    sub = "sub_mchid" in data
    _require(sub == ("sp_mchid" in data))
    _require(not {"sp_appid", "sub_appid"} & data.keys())
    _require(bool(re.fullmatch(r"[0-9]{4}", data["account_number"])))
    ledger = {"success_amount", "fail_amount", "refund_amount"}
    if day_end:
        parse_response("EcommerceWithdrawalDayEndDetail", data)
        total = data["total_amount"]
        _require("amount" not in data and 0 < total <= 80_000_000_000)
        _require(all(data.get(k, 0) >= 0 for k in ledger))
        losses = data.get("fail_amount", 0) + data.get("refund_amount", 0)
        _require(losses + data.get("success_amount", 0) <= total)
        if data["status"] == "FINISHED":
            _require(
                losses == 0
                and not data.get("reason")
                and data.get("success_amount", total) == total
            )
        else:
            _require(data.get("success_amount") != total)
            _require(not {"fail_amount", "refund_amount"} <= data.keys() or losses > 0)
    else:
        parse_response(
            "EcommerceWithdrawalSubMerchantDetail"
            if sub
            else "EcommerceWithdrawalDetail",
            data,
        )
        _require(not (ledger | {"total_amount"}) & data.keys())
        _require(0 < data["amount"] <= 80_000_000_000)
        if data["status"] == "SUCCESS":
            _require(not data.get("reason") and not data.get("solution"))


def _medical(data: dict) -> None:
    _require(("openid" in data) != ("sub_openid" in data))
    insured = data["mix_pay_type"] != "CASH_ONLY"
    has_cash = data["mix_pay_type"] != "INSURANCE_ONLY"
    if "self_pay_status" in data:
        _require(
            data["self_pay_status"]
            == ("SELF_PAY_SUCCESS" if has_cash else "NO_SELF_PAY")
        )
    if "med_ins_pay_status" in data:
        _require(
            data["med_ins_pay_status"]
            == ("MED_INS_PAY_SUCCESS" if insured else "NO_MED_INS_PAY")
        )
    coverage = {"med_ins_gov_fee", "med_ins_self_fee", "med_ins_other_fee"}
    if not has_cash:
        _require(not {"wechat_pay_cash_fee", "prepay_id"} & data.keys())
    if not insured:
        _require(
            not (
                coverage
                | {
                    "med_ins_cash_fee",
                    "pay_order_id",
                    "pay_auth_no",
                    "geo_location",
                    "med_ins_order_create_time",
                }
            )
            & data.keys()
        )
    total = int(data["total_fee"])
    add = int(data.get("cash_add_detail", {}).get("cash_add_fee", 0))
    reduce = int(data.get("cash_reduce_detail", {}).get("cash_reduce_fee", 0))
    wechat = int(data.get("wechat_pay_cash_fee", 0))
    cash = int(data.get("med_ins_cash_fee", 0))
    fees = [int(data.get(k, 0)) for k in coverage]
    _require(total > 0 and min(add, reduce, wechat, cash, *fees) >= 0)
    _require("wechat_pay_cash_fee" not in data or wechat > 0)
    paid = sum(fees)
    after = paid + wechat + reduce
    _require(after <= total and paid + cash + add <= total)
    if not insured:
        _require(not wechat or after == total)
        return
    if "med_ins_cash_fee" in data and (not has_cash or wechat):
        _require(cash + add == wechat + reduce)
    if coverage <= data.keys():
        if "med_ins_cash_fee" in data:
            _require(paid + cash + add == total and paid + cash > 0)
        _require((has_cash and not wechat) or after == total)


def check_amounts(scenario: str, data: dict) -> None:
    """Reject inconsistent totals and contradictory payment states."""
    kind = scenario.removeprefix("partner_")
    if kind in (
        "payment",
        "ecommerce_payment",
        "mobile_plus_payment",
        "parking_payment",
    ):
        _payment(data, traffic=kind in ("mobile_plus_payment", "parking_payment"))
    elif kind in ("combine", "ecommerce_combine"):
        for row in data["sub_orders"]:
            _payment(row, combined=True)
    elif kind in ("refund", "ecommerce_refund", "traffic_refund"):
        a = data["amount"]
        _require(0 < a["refund"] <= a["total"] and 0 <= a["payer_total"] <= a["total"])
        _require(0 <= a["payer_refund"] <= min(a["payer_total"], a["refund"]))
        _require(
            all(
                data[k]
                for k in (
                    "transaction_id",
                    "refund_id",
                    "out_trade_no",
                    "out_refund_no",
                )
            )
        )
    elif kind == "transfer":
        _require(data["transfer_amount"] > 0)
    elif kind == "transfer_batch":
        _batch(data)
    elif kind == "ecommerce_withdrawal":
        _withdrawal(data)
    elif kind == "medical_payment":
        _medical(data)
    elif kind.endswith("profitsharing"):
        _require(data["receiver"]["amount"] > 0)
    elif kind == "business_circle_payment":
        _require(0 < data["amount"] < 2**31)
    elif kind == "business_circle_refund":
        _require(0 < data["refund_amount"] <= data["pay_amount"])
