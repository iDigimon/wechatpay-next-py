"""Model-specific sensitive paths and identity rules for V3."""

import re
from typing import Any
from urllib.parse import parse_qs, urlsplit

from ..exceptions import ConfigurationError, RequestError, ResponseError
from ._medical import COVERAGE, amounts_match, check_medical_order
from ._partner_rules import partner_request, partner_response
from ._pay_score import pay_score_request, pay_score_response
from ._response import (
    check_bindings,
    check_finished_batch,
    check_overseas,
    check_refund,
)

_MEMBER = "phone_number user_information.common_field_list[].value user_information.custom_field_list[].user_chosen_values[]"
_RESPONSE_FIELDS = {
    "BrandMemberUserCard": _MEMBER,
    "BrandMemberUserCardPage": " ".join("data[]." + key for key in _MEMBER.split()),
    "InvoiceTitle": "phone email",
    "InvoiceApplication": "fapiao_information[].buyer_information.phone fapiao_information[].buyer_information.email",
    "SmartGuidePage": "data[].name data[].mobile",
    "EcommerceApplication": "account_validation.account_name account_validation.account_no",
    "Complaint": "payer_phone",
    "PartnerComplaint": "payer_phone",
    "ComplaintList": "data[].payer_phone",
    "PartnerComplaintList": "data[].payer_phone",
    "ProfitSharingReceiverAddResponse": "name",
    "PartnerProfitSharingReceiverAddResponse": "name",
    "Transfer": "user_name",
    "AuthorizedTransfer": "user_name",
    "LegacyBatchDetail": "user_name",
    "SecurityEcho": "encrypted_echo_message",
}


def _transform(value, paths, transform, path="") -> Any:
    if isinstance(value, dict):
        return {
            k: _transform(v, paths, transform, f"{path}.{k}" if path else k)
            for k, v in value.items()
        }
    if isinstance(value, list):
        return [_transform(v, paths, transform, path + "[]") for v in value]
    if path in paths:
        return transform(value)
    return value


def protect(op, fields, trust) -> dict:
    """Encrypt declared fields, including each matching element of nested lists."""
    if "encrypt" not in op:
        # prepare() only pops or injects top-level keys on validated snapshots.
        return dict(fields)
    return _transform(fields, set(op["encrypt"]), trust.encrypt)


def _check_sub_merchant(values, mch_id, prefix=""):
    if values.get("sub_mchid") == mch_id:
        raise RequestError(f"{prefix}sub_mchid must identify a different merchant")


def _check_coupon_order(values, client):
    # The original order may be direct or placed by a different provider.
    for field, identifier in (
        ("associated_order_info", "out_trade_no"),
        ("associated_pay_score_order_info", "out_order_no"),
    ):
        order = values.get(field)
        if order is None or identifier not in order:
            continue
        if order["mchid"] == client.mch_id and "sub_mchid" not in order:
            raise RequestError(f"missing {field}.sub_mchid for service provider order")
        _check_sub_merchant(order, order["mchid"], field + ".")


def _check_medical(values):
    insured = values["mix_pay_type"] != "CASH_ONLY"
    cash = values["mix_pay_type"] != "INSURANCE_ONLY"
    for key in (
        *COVERAGE,
        "med_ins_cash_fee",
        "pay_order_id",
        "pay_auth_no",
        "geo_location",
        "med_ins_order_create_time",
    ):
        if (key in values) != insured:
            raise RequestError("invalid medical insurance fields")
    for key in ("prepay_id", "wechat_pay_cash_fee"):
        if (key in values) != cash:
            raise RequestError("invalid medical cash fields")
    if (values.get("pay_for_relatives") is True) != ("relative" in values):
        raise RequestError("invalid medical relative")
    for key in ("payer", "relative"):
        if key in values and not re.fullmatch("[a-f0-9]{32}", values[key]["id_digest"]):
            raise RequestError("invalid medical identity digest")
    if not amounts_match(values):
        raise RequestError("inconsistent medical payment amounts")


def bind_order(op, values, client):
    """Enforce constraints that depend on the bound merchant or multiple fields."""
    partner_request(op, values)
    pay_score_request(op, values)
    model = op["params"]
    if model in {"MedicalOrderCreateParams", "PartnerMedicalOrderCreateParams"}:
        _check_medical(values)
    if model.endswith("MedicalRefundNotifyParams"):
        if (
            sum(
                values[k]
                for k in (
                    "med_refund_gov_fee",
                    "med_refund_self_fee",
                    "med_refund_other_fee",
                )
            )
            != values["med_refund_total_fee"]
        ):
            raise RequestError("inconsistent medical refund")
    if (
        op["id"] == "v3.partner.openingConfirmations.create"
        and client.partner_type in ("bank", "payment_institution")
        and "channel_id" not in values
    ):
        raise RequestError("missing channel_id for opening application")
    if model.startswith("OpeningApplication") and model.endswith(
        ("GetParams", "CancelParams")
    ):
        if not ("business_code" in values or "applyment_id" in values) or values.get(
            "applyment_id"
        ) in (0, "0"):
            raise RequestError("missing application identifier")
    _check_sub_merchant(values, client.mch_id)
    if model == "ProductUserUseParams":
        _check_coupon_order(values, client)
    if "sub_orders" in values and "combineTransaction" in op["id"]:
        orders = values["sub_orders"]
        partner = client.role == "partner"
        if len({o["out_trade_no"] for o in orders}) != len(orders) or not (
            (1 <= len(orders) <= 50) if partner else (2 <= len(orders) <= 10)
        ):
            raise RequestError("invalid combined order count or duplicate order number")
        if partner:
            apps = [o["sub_appid"] for o in orders if "sub_appid" in o]
            if op["id"] == "v3.partner.combineTransaction.jsapi" and len(apps) > 1:
                raise RequestError("only one sub_order may contain sub_appid")
            if (
                "sub_openid" in values.get("combine_payer_info", {})
                and len(set(apps)) != 1
            ):
                raise RequestError("ambiguous sub_appid")
            for index, order in enumerate(orders):
                _check_sub_merchant(order, client.mch_id, f"sub_orders[{index}].")
                order["mchid"] = client.mch_id
    if "profitSharing" in op["id"]:
        items = values.get("receivers", [])
        seen = set()
        for item in items:
            account = item.get("account", item.get("receiver_account"))
            key = (item["type"] == "MERCHANT_ID", account)
            if key in seen or len(items) > 50:
                raise RequestError("duplicate or excessive receivers")
            seen.add(key)
            if (
                model == "EcommerceSharingCreateParams"
                and values["finish"]
                and (not key[0] or account != client.mch_id)
            ):
                raise RequestError("invalid final sharing receiver")
        if any(x.get("type") == "PERSONAL_OPENID" for x in [*items, values]):
            if not client.app_id:
                raise ConfigurationError("missing app_id for personal receiver")
            values["appid"] = client.app_id
    if op["id"] in {
        "v3.transfers.create",
        "v3.transfers.createWithAuthorization",
        "v3.transfers.createAuthorized",
    }:
        if values["transfer_amount"] < 30 and "user_name" in values:
            raise RequestError("user_name is not allowed below 30 fen")
        if values["transfer_amount"] >= 200000 and not values.get("user_name"):
            raise RequestError("missing transfer recipient name")
        if (
            values.get("user_recv_style", {}).get("type") == "RED_PACKET"
            and values["transfer_amount"] > 20000
        ):
            raise RequestError("red packet amount exceeds limit")
        if values.get("transfer_scene_id") == "1000":
            reports = values.get("transfer_scene_report_infos", [])
            if len(reports) != 2 or {row["info_type"] for row in reports} != {
                "活动名称",
                "奖励说明",
            }:
                raise RequestError("invalid transfer scene report")
    if model == "LegacyBatchGetParams":
        detail = values["need_query_detail"]
        if (
            detail != ("detail_status" in values)
            or (not detail and ("offset" in values or "limit" in values))
            or not 20 <= values.get("limit", 20) <= 100
        ):
            raise RequestError("invalid batch detail options")
    if model == "LegacyBatchCreateParams":
        items = values["transfer_detail_list"]
        if not re.fullmatch("[A-Za-z0-9]+", values["out_batch_no"]):
            raise RequestError("invalid batch number")
        for item in items:
            named = "user_name" in item
            amount = item["transfer_amount"]
            if (
                not re.fullmatch("[A-Za-z0-9]+", item["out_detail_no"])
                or not 10 <= amount <= 2000000
                or named != ("user_name" in items[0])
                or (amount < 30 if named else amount >= 200000)
            ):
                raise RequestError("invalid batch detail, amount or recipient")
        if (
            values["total_num"] != len(items)
            or len(items) > 1000
            or values["total_amount"] != sum(x["transfer_amount"] for x in items)
            or len({x["out_detail_no"] for x in items}) != len(items)
        ):
            raise RequestError("invalid batch transfer count, total or identifiers")


def accept(op, data: dict, params, client) -> dict:
    """Match verified responses against local identifiers before decrypting fields."""
    result = op["result"]
    if result == "NativePrepayResponse":
        url = data["code_url"]
        if not re.fullmatch(
            r"weixin://(?:wxpay|pay\.weixin\.qq\.com|pay\.wechatpay\.cn)/bizpayurl(?:/up)?\?[!-~]+",
            url,
        ) or re.search(r"[\\#]|%(?![a-fA-F0-9]{2})", url):
            raise ResponseError("invalid Native payment URL")
        query = parse_qs(urlsplit(url).query, keep_blank_values=True)
        tokens = query.get("pr", []) + query.get("sr", [])
        if len(tokens) != 1 or not tokens[0].strip():
            raise ResponseError("invalid Native payment token")
    if result == "H5PrepayResponse":
        url = data["h5_url"]
        try:
            parsed = urlsplit(url)
            if (
                parsed.scheme != "https"
                or not parsed.hostname
                or parsed.username is not None
                or re.search(r"[\s\\]", url)
            ):
                raise ValueError
        except ValueError:
            raise ResponseError("invalid H5 payment URL") from None
    check_bindings(op, data, params, client)
    partner_response(op, data, params)
    pay_score_response(op, data, params)
    if result in {"MedicalOrder", "PartnerMedicalOrder"}:
        check_medical_order(data, params)
    if result == "LegacyBatchQuery":
        check_finished_batch(data["transfer_batch"])
    if result == "EcommerceOverseasOrder":
        check_overseas(data)
    if result in {
        "ParkingOrder",
        "PartnerParkingOrder",
        "ParkingOrderAcceptance",
        "PartnerParkingOrderAcceptance",
    }:
        amount = data["amount"]
        if (
            amount.get("payer_total", 0) + amount.get("discount_total", 0)
            > amount["total"]
        ):
            raise ResponseError("inconsistent parking payment amount")
    if result in {
        "Transaction",
        "TransactionById",
        "PartnerTransaction",
        "PartnerTransactionById",
    }:
        forbidden = (
            {"appid", "mchid"}
            if client.role == "partner"
            else {"sp_mchid", "sp_appid", "sub_mchid", "sub_appid"}
        )
        if forbidden.intersection(data) or "combine_mchid" in data:
            raise ResponseError("wrong payment identity")
        if (
            client.role == "partner"
            and "sub_openid" in data.get("payer", {})
            and "sub_appid" not in data
        ):
            raise ResponseError("missing payment sub_appid")
        if data.get("trade_state") == "SUCCESS" and not (
            data.get("transaction_id")
            and data.get("amount", {}).get("total", 0) > 0
            and data["amount"].get("currency") == "CNY"
        ):
            raise ResponseError("incomplete paid transaction")
        amount = data.get("amount", {})
        if "total" in amount and amount.get("payer_total", 0) > amount["total"]:
            raise ResponseError("inconsistent payment amount")
    if result in {
        "Refund",
        "PayScoreRefund",
        "PartnerPayScoreRefund",
        "TrafficRefund",
        "EcommerceRefundCreated",
        "EcommerceRefund",
    }:
        check_refund(result, data, params)
    if result in _RESPONSE_FIELDS:
        data = _transform(
            data, set(_RESPONSE_FIELDS[result].split()), client._auth.signer.decrypt
        )
        for key in ("name", "user_name", "encrypted_echo_message", "phone_number"):
            if key in data and key in params and data[key] != params[key]:
                raise ResponseError("decrypted value does not match")
    return data
