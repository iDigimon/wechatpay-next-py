"""支付、退款、分账和报关的明细校验与解析."""

import re
from datetime import datetime
from typing import Any, Optional

from ..exceptions import RequestError, ResponseError
from ._protocol import MCH, Fields, Result
from ._request import datestr, json_data


def require(valid):
    """在返回不一致的业务结果前失败."""
    if not valid:
        raise ResponseError("Inconsistent V2 response")


def _text(value, limit):
    return isinstance(value, str) and value.strip() and len(value) <= limit


def check_sub_openid(data: Fields) -> None:
    """核对服务商支付结果中子应用和用户子标识的单向依赖."""
    if "sub_openid" in data:
        require("sub_appid" in data and _text(data["sub_openid"], 128))


def _uint(n):
    return type(n) is int and 0 <= n < 2**31


def _json(raw, limit):
    try:
        require(len(raw.encode()) <= limit)
        return json_data(raw)
    except (ValueError, TypeError, RecursionError, AttributeError):
        raise ResponseError("Invalid V2 JSON details") from None


def _promotions(data):
    if "promotion_detail" not in data:
        return []
    rows = _json(data["promotion_detail"], 6000)
    if isinstance(rows, dict):
        rows = rows.get("promotion_detail")
    if not isinstance(rows, list):
        raise ResponseError("Invalid V2 promotion rows")
    for row in rows:
        require(
            isinstance(row, dict)
            and _text(row.get("promotion_id"), 32)
            and _text(row.get("activity_id"), 32)
            and _uint(row.get("amount"))
        )
        require(
            row.get("scope", "GLOBAL") in ("GLOBAL", "SINGLE")
            and row.get("type", "COUPON") in ("COUPON", "DISCOUNT")
        )
        for k in ("wxpay_contribute", "merchant_contribute", "other_contribute"):
            v = row.get(k, 0)
            require(_uint(v) or isinstance(v, str) and re.fullmatch("[0-9]{1,32}", v))
        goods = row.get("goods_detail", [])
        require(isinstance(goods, list))
        for item in goods:
            require(
                isinstance(item, dict)
                and _text(item.get("goods_id"), 32)
                and re.fullmatch("[a-zA-Z0-9_-]+", item["goods_id"])
                and _uint(item.get("quantity"))
                and item["quantity"] > 0
                and _uint(item.get("price"))
                and _uint(item.get("discount_amount"))
                and item["discount_amount"] <= row["amount"]
            )
    return rows


def parse_promotions(result: Result) -> list[dict[str, Any]]:
    """解析已验签的付款码、支付通知或查询结果中的单品优惠，未使用时返回空列表."""
    return _promotions(result.model_dump())


def _index(raw, limit):
    require(len(raw) <= 16 and raw == str(int(raw)) and int(raw) < limit)
    return int(raw)


def amounts(data: Fields, paid: bool = False) -> None:
    """校验分单位金额、币种以及支付成功时的现金和优惠明细."""
    for k, v in data.items():
        if not re.fullmatch(
            r"(?:(?:total|cash|settlement_total|refund|settlement_refund|cash_refund|coupon|coupon_refund)_fee(?:_[0-9]+){0,2}|total_amount|refund_count|total_refund_count|amount|coupon_count|return_amount|unsplit_amount|cmms_amt)",
            k,
        ):
            continue
        require(re.fullmatch("[0-9]{1,16}", v) and int(v) < 2**53)
        if k in ("total_fee", "refund_fee", "total_amount", "return_amount"):
            require(int(v) > 0)
        if "total_fee" in data and "fee" in k:
            require(
                re.fullmatch("[0-9]{1,16}", data["total_fee"])
                and int(v) <= int(data["total_fee"])
            )
    require(
        data.get("fee_type", "CNY") == "CNY"
        and data.get("cash_fee_type", "CNY") == "CNY"
    )
    if "refund_fee" in data:
        _refund_amount(data, data)
    if not paid:
        return
    require("total_fee" in data and "cash_fee" in data)
    delta = int(data["total_fee"]) - int(data["cash_fee"])
    if "coupon_fee" in data:
        require(int(data["coupon_fee"]) == delta)
    if "promotion_detail" in data:
        require(sum(row["amount"] for row in _promotions(data)) == delta)
    count = int(data.get("coupon_count", str(2**53)))
    fees = {}
    for key, val in data.items():
        m = re.fullmatch(r"coupon_(fee|id|type)_([0-9]+)", key)
        if m:
            _index(m[2], count)
            if m[1] == "fee":
                fees[m[2]] = int(val)
            elif m[1] == "type":
                require(val in ("CASH", "NO_CASH"))
            else:
                require(_text(val, 20))
    discount = sum(fees.values())
    require(discount == delta if len(fees) == count else discount <= delta)
    if "settlement_total_fee" in data and len(fees) == count:
        if all(f"coupon_type_{i}" in data for i in fees):
            non_cash = sum(
                fee for i, fee in fees.items() if data[f"coupon_type_{i}"] == "NO_CASH"
            )
            require(
                int(data["settlement_total_fee"]) == int(data["total_fee"]) - non_cash
            )


def _indexed(data, count, columns, nested=()):
    require(re.fullmatch("[0-9]{1,16}", count))
    count = int(count)
    rows = {}
    for k, v in data.items():
        m = re.fullmatch(r"([a-z_]+)_([0-9]+)(_[0-9]+)?", k)
        if m and m[1] in (nested if m[3] else columns):
            index = _index(m[2], count)
            rows.setdefault(index, {})[m[1] + (m[3] or "")] = v
    require(len(rows) == count)
    return rows


def customs(data, sent):
    """检查报关查询各下标及所查询的子订单."""
    rows = _indexed(
        data,
        data["count"],
        "sub_order_no sub_order_id mch_customs_no customs fee_type order_fee duty transport_fee product_fee state explanation modify_time cert_check_result".split(),
    )
    for row in rows.values():
        require(
            row.get("customs")
            and row.get("state")
            and datestr(row.get("modify_time"))
            and row.get("cert_check_result")
        )
    require(
        (not rows and not {"sub_order_no", "sub_order_id"}.intersection(sent))
        or any(
            all(
                row.get(k) == sent[k]
                for k in ("customs", "sub_order_no", "sub_order_id")
                if k in sent
            )
            for row in rows.values()
        )
    )


def _refund_amount(row, data):
    refund = int(row["refund_fee"])
    require(refund > 0)
    for k, limit in (
        ("refund_fee", "refund_fee"),
        ("cash_refund_fee", "cash_fee"),
        ("settlement_refund_fee", "settlement_total_fee"),
        ("coupon_refund_fee", "coupon_refund_fee"),
    ):
        require(int(row.get(k, 0)) <= min(refund, int(data.get(limit, refund))))
    require(re.fullmatch("[0-9]{1,16}", row.get("coupon_refund_count", "0")))
    count = int(row.get("coupon_refund_count", 2**53))
    total = 0
    for k, v in row.items():
        m = re.fullmatch(r"coupon_(type|refund_id|refund_fee)_([0-9]+)", k)
        if m:
            _index(m[2], count)
            if m[1] == "refund_fee":
                total += int(v)
    coupons = int(row.get("coupon_refund_fee", total))
    cash = int(row.get("cash_refund_fee", 0))
    require(total <= coupons and cash + coupons <= refund)
    if {"coupon_refund_fee", "cash_refund_fee"} <= row.keys():
        require(cash + coupons == refund)
    return coupons


def refunds(data: Fields):
    """提取并核对当前页退款，按实际字段收集明细，不按远程计数分配空间."""
    rows = _indexed(
        data,
        data["refund_count"],
        "refund_id out_refund_no refund_status refund_fee settlement_refund_fee cash_refund_fee coupon_refund_fee coupon_refund_count refund_channel refund_account refund_recv_accout refund_success_time".split(),
        ("coupon_type", "coupon_refund_id", "coupon_refund_fee"),
    )
    require(len(rows) <= 50 and len(rows) <= int(data.get("total_refund_count", "50")))
    totals = {
        "refund_fee": 0,
        "cash_fee": 0,
        "coupon_refund_fee": 0,
        "settlement_total_fee": 0,
    }
    for row in rows.values():
        require(
            all(
                row.get(k, "").strip()
                for k in ("refund_id", "out_refund_no", "refund_status", "refund_fee")
            )
        )
        coupons = _refund_amount(row, data)
        if "refund_success_time" in row:
            require(
                row["refund_status"] == "SUCCESS"
                and datestr(row["refund_success_time"], "papay")
            )
        if row["refund_status"] == "SUCCESS":
            totals["refund_fee"] += int(row["refund_fee"])
            totals["coupon_refund_fee"] += coupons
            totals["cash_fee"] += int(row.get("cash_refund_fee", 0))
            totals["settlement_total_fee"] += int(row.get("settlement_refund_fee", 0))
    for k in ("refund_id", "out_refund_no"):
        require(len({row[k] for row in rows.values()}) == len(rows))
    require(
        totals["refund_fee"] <= int(data["total_fee"])
        and all(v <= int(data[k]) for k, v in totals.items() if k in data)
    )
    if (
        "refund_fee" in data
        and "total_refund_count" in data
        and len(rows) == int(data["total_refund_count"])
        and all(row["refund_status"] == "SUCCESS" for row in rows.values())
    ):
        require(totals["refund_fee"] == int(data["refund_fee"]))
    return rows


def find_refund(
    result: Result,
    *,
    refund_id: Optional[str] = None,
    out_refund_no: Optional[str] = None,
) -> Optional[dict[str, Any]]:
    """在已验签退款查询的当前页按一个退款单号查找明细，未找到返回 None."""
    if (refund_id is None) == (out_refund_no is None) or not _text(
        refund_id or out_refund_no, 64
    ):
        raise RequestError("Expected exactly one refund identifier")
    for index, row in refunds(result.model_dump()).items():
        if row["refund_id"] == refund_id or row["out_refund_no"] == out_refund_no:
            return {**row, "index": index}
    return None


def _sharing_finish(value, direct):
    require(_text(value, 64))
    if not direct:
        require(datestr(value))
        return
    require(
        re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
            r"(?:\.[0-9]+)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
            value,
        )
    )
    try:
        # Validate the calendar independently of Python's fractional precision.
        datetime.fromisoformat(value[:19])
    except ValueError:
        raise ResponseError("Invalid sharing timestamp") from None


def sharing(data, layout):
    """解析分账创建及查询中的接收方，逐项核验金额、状态和时间."""
    require(layout in ("merchant", "partner", "query"))
    query = layout == "query"
    direct = layout == "merchant"
    rows = _json(data["receivers"], 10240)
    require(
        isinstance(rows, list)
        and len(rows) <= 50
        and data["status"] in ("PROCESSING", "FINISHED")
    )
    require(rows or data["status"] == "PROCESSING")
    seen = set()
    detail_ids = set()
    for row in rows:
        require(isinstance(row, dict))
        account = row.get("receiver_account" if direct else "account")
        require(
            _text(account, 64)
            and _text(row.get("detail_id"), 64)
            and (
                row.get("type") in ("MERCHANT_ID", "PERSONAL_OPENID")
                or (row.get("type") == "PERSONAL_SUB_OPENID" and data.get("sub_mch_id"))
            )
        )
        require(
            row.get("account", account) == account
            and row.get("receiver_account", account) == account
        )
        if row["type"] == "MERCHANT_ID":
            require(
                MCH.fullmatch(account)
                and row.get("receiver_mchid", account if query else None) == account
            )
        else:
            require("receiver_mchid" not in row)
        row["account"] = account
        key = (row["type"], account)
        require(key not in seen and row["detail_id"] not in detail_ids)
        seen.add(key)
        detail_ids.add(row["detail_id"])
        require(
            row.get("result") in ("SUCCESS", "CLOSED", "PENDING")
            and (data["status"] != "FINISHED" or row["result"] != "PENDING")
        )
        if not query or "amount" in row or "description" in row:
            require(
                type(row.get("amount")) is int
                and 0 < row["amount"] < 2**53
                and _text(row.get("description"), 80)
            )
        if "fail_reason" in row:
            require(row["result"] == "CLOSED" and _text(row["fail_reason"], 32))
        if row["result"] != "PENDING" or "finish_time" in row:
            _sharing_finish(row.get("finish_time"), direct)
    return rows


def parse_sharing_receivers(result: Result) -> list[dict[str, Any]]:
    """将已验签的分账创建或查询明细统一为含 account 的列表.

    Args:
        result: 普通商户或服务商单次分账、多次分账或查询分账的响应。

    Returns:
        接收方明细列表，保留原始完成时间和各角色的扩展字段。

    Raises:
        ResponseError: 响应类型不匹配，或明细与该操作的格式不符。
    """
    return sharing(result.model_dump(), getattr(type(result), "_sharing_format", None))
