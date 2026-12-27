"""V2 参数类型、组合条件及协议报文构造."""

import base64
import ipaddress
import json
import re
import secrets
import time
from datetime import datetime
from typing import Any, Mapping
from urllib.parse import parse_qsl, quote, urlencode, urlsplit

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

from ..exceptions import ConfigurationError, RequestError
from ._protocol import APP, MCH, Fields, Grants, encode_xml, sign
from ._rules import DETAIL, RULES, request_fields
from .credentials import Credentials

_PATTERNS = {
    "merchant": MCH.pattern,
    "app": APP.pattern,
    "order": r"[A-Za-z0-9_|*@-]{1,32}",
    "purchase": r"[A-Za-z0-9_|*-]{6,32}",
    "pap_order": r"[A-Za-z0-9_|*-]{1,32}",
    "auth": r"1[0-5][0-9]{16}",
    "bill": r"[A-Za-z0-9]{1,28}",
    "refund": r"[A-Za-z0-9_|*@-]{1,64}",
    "plan": r"[0-9]{1,128}",
    "plan_id": r"[0-9]{1,28}",
    "code": r"[A-Za-z0-9]{1,128}",
    "bank_order": r"[A-Za-z0-9]{8,32}",
    "digits": r"[0-9]{1,1024}",
    "prepay": r"[!-~]{1,64}",
    "service": r"[0-9]{32}",
}
_JSON = {
    "scene": 256,
    "json": 6144,
    "order_detail": 6144,
    "micro_detail": 6000,
    "trades": 1024,
    "receiver": 2048,
    "account": 2048,
    "allocations": 10240,
}
_MAX = 2**53 - 1
_ACCOUNT = {"type": ("MERCHANT_ID", "PERSONAL_OPENID"), "account": 64}
_ACCOUNT_RELATIONS = tuple(
    "SERVICE_PROVIDER STORE STAFF STORE_OWNER PARTNER HEADQUARTER BRAND DISTRIBUTOR USER SUPPLIER CUSTOM".split()
)
_BRAND_RELATIONS = (
    "SUPPLIER",
    "DISTRIBUTOR",
    "SERVICE_PROVIDER",
    "PLATFORM",
    "STAFF",
    "OTHERS",
)


def check(condition: object, field: str = "fields") -> None:
    """拒绝不满足规则的请求，错误不包含输入值."""
    if not condition:
        raise RequestError(f"Invalid V2 {field}")


def _pairs(pairs):
    data = dict(pairs)
    if len(pairs) != len(data):
        raise ValueError
    return data


def json_data(value: str) -> Any:
    """解析 JSON，拒绝重复键和非有限数值."""
    data = json.loads(value, object_pairs_hook=_pairs)
    json.dumps(data, allow_nan=False).encode()
    return data


def datestr(value: str, kind: str = "time") -> bool:
    """校验约定日期和时间格式."""
    fmt = {"date": "%Y%m%d", "time": "%Y%m%d%H%M%S", "papay": "%Y-%m-%d %H:%M:%S"}[kind]
    try:
        return datetime.strptime(value, fmt).strftime(fmt) == value
    except (ValueError, TypeError):
        return False


def serial(value: str) -> bool:
    """核对委托代扣正整数流水号，保留完整 int64 精度."""
    return bool(re.fullmatch("[1-9][0-9]{0,18}", value)) and int(value) < 2**63


def _valid(rule, value):
    if rule in ("uint", "int32", "amount", "one"):
        upper = {"int32": 2**31 - 1, "one": 1}.get(rule, _MAX)
        return type(value) is int and (0 if rule == "uint" else 1) <= value <= upper
    if rule == "serial":
        return type(value) in (str, int) and serial(str(value))
    if (
        not isinstance(value, str)
        or not value.strip()
        or re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", value)
    ):
        return False
    if isinstance(rule, int):
        return len(value) <= rule
    if isinstance(rule, tuple):
        return value in rule
    if rule in ("ip", "report_ip", "packet_ip", "client_ip"):
        return (
            len(value)
            <= {"report_ip": 16, "packet_ip": 15, "client_ip": 32}.get(rule, 45)
            and "%" not in value
            and ipaddress.ip_address(value)
        )
    if rule in ("date", "time"):
        return datestr(value, rule)
    if rule in ("url", "report_url"):
        address = urlsplit(value)
        return (
            len(value) <= (127 if rule == "report_url" else 256)
            and re.fullmatch(r"https://[^?#\\\s]+", value)
            and address.hostname
            and address.username is None
            and address.port != 0
        )
    if rule == "iso":
        return (
            len(value) <= 32
            and "T" in value
            and datetime.fromisoformat(value.replace("Z", "+00:00")).tzinfo
        )
    return re.fullmatch(_PATTERNS[rule], value)


def _sharing(kind: str, data: Any, sub_app: bool, brand: bool) -> None:
    items = data if kind == "allocations" else [data]
    check(isinstance(items, list) and 1 <= len(items) <= 50)
    keys = set()
    total = 0
    for item in items:
        shape = dict(_ACCOUNT)
        if sub_app:
            shape["type"] = ("MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID")
        if kind == "allocations":
            shape.update({"amount": "amount", "description": 80, "name?": 64})
        if kind == "receiver":
            shape.update(
                {
                    "name?": 1024,
                    "relation_type": _BRAND_RELATIONS if brand else _ACCOUNT_RELATIONS,
                    "custom_relation?": 10,
                }
            )
        fields = validate(shape, item)
        if fields["type"] == "MERCHANT_ID":
            check(MCH.fullmatch(fields["account"]))
            check(("name" in item) == (kind == "receiver"))
        if kind == "receiver":
            check(
                (fields["relation_type"] == "CUSTOM") == ("custom_relation" in fields)
            )
        key = fields["type"], fields["account"]
        check(key not in keys)
        keys.add(key)
        total += item.get("amount", 0)
        check(total <= _MAX)


def _goods(data: dict, versioned: bool) -> None:
    """校验分单位商品字段，保留未指定单品优惠版本时的旧版扩展字段."""
    if "cost_price" in data:
        price = data["cost_price"]
        check(type(price) is int and 0 <= price < 2**31, "detail.cost_price")
    items = data.get("goods_detail", [])
    check(isinstance(items, list), "detail.goods_detail")
    if versioned:
        check(items and set(data) <= {"cost_price", "receipt_id", "goods_detail"})
        if "receipt_id" in data:
            check(_valid(32, data["receipt_id"]), "detail.receipt_id")
    for index, item in enumerate(items):
        path = f"detail.goods_detail[{index}]"
        check(isinstance(item, dict), path)
        if versioned or "quantity" in item:
            check(_valid("int32", item.get("quantity")), path + ".quantity")
        if versioned or "price" in item:
            price = item.get("price")
            check(type(price) is int and 0 <= price < 2**31, path + ".price")
        if versioned:
            validate(
                {"goods_id": "app", "wxpay_goods_id?": 32, "goods_name?": 256},
                # The official examples allow an empty name. Keep it in the signed JSON.
                {
                    k: v
                    for k, v in item.items()
                    if k not in ("quantity", "price") and (k != "goods_name" or v != "")
                },
            )


def _json(kind, value, *, versioned=False, sub_app=False, brand=False):
    if kind in ("trades", "allocations", "account", "receiver"):
        check(not isinstance(value, str))
    raw = (
        value
        if isinstance(value, str)
        else json.dumps(
            value, allow_nan=False, ensure_ascii=False, separators=(",", ":")
        )
    )
    limit = 6000 if versioned and kind == "order_detail" else _JSON[kind]
    check(len(raw.encode()) <= limit)
    data = json_data(raw)
    if kind in ("account", "receiver", "allocations"):
        _sharing(kind, data, sub_app, brand)
    elif kind == "trades":
        check(isinstance(data, list) and len(data))
        for row in data:
            trade = validate(
                {
                    "out_trade_no": "order",
                    "begin_time": "time",
                    "end_time": "time",
                    "state": ("OK", "FAIL", "CANCLE"),
                    "err_msg?": 1024,
                },
                row,
            )
            check(trade["begin_time"] <= trade["end_time"])
    elif kind in ("order_detail", "micro_detail") and isinstance(data, list):
        check(not versioned and data and isinstance(value, (str, list)), "detail")
        for group in data:
            check(isinstance(group, dict) and group.get("goods_detail"), "detail")
            _goods(group, versioned=False)
    else:
        check(isinstance(data, dict))
        if kind in ("order_detail", "micro_detail"):
            _goods(data, versioned)
        if kind == "scene" and "store_info" in data:
            validate(
                {"id": 32, "name?": 64, "area_code?": 6, "address?": 128},
                data["store_info"],
            )
    return raw


def validate(shape: Mapping[str, Any], data: Mapping[str, Any]) -> Fields:
    """验证确切字段集合、格式和取值，区分缺失和显式空值."""
    result = {}
    try:
        check(isinstance(data, dict))
        for key, rule in shape.items():
            field = key.rstrip("?")
            if field not in data:
                check(key.endswith("?"), field)
                continue
            value = data[field]
            if rule in _JSON:
                result[field] = _json(
                    rule,
                    value,
                    versioned="version" in data,
                    sub_app="sub_appid" in data,
                    brand="brand_mch_id" in data,
                )
            else:
                check(_valid(rule, value), field)
                result[field] = str(value)
        check(set(result) == set(data))
        return result
    except (ValueError, KeyError, TypeError, OverflowError, RecursionError):
        raise RequestError("Invalid V2 fields") from None


def _prepay(name: str, f: Fields):
    if f.get("trade_type") == "JSAPI":
        check(len({"openid", "sub_openid"}.intersection(f)) == 1, "openid")
    if f.get("trade_type") == "NATIVE":
        check("product_id" in f, "product_id")
    if name == "pay.unifiedOrder" and f["trade_type"] == "MWEB":
        check("scene_info" in f and "version" not in f, "scene_info")
        h5 = json_data(f["scene_info"]).get("h5_info")
        check(isinstance(h5, dict))
        variants = {
            "Wap": {"wap_url": 256, "wap_name": 256},
            "IOS": {"app_name": 256, "bundle_id": 256},
            "Android": {"app_name": 256, "package_name": 256},
        }
        check(isinstance(h5.get("type"), str) and h5.get("type") in variants)
        validate({"type": ("Wap", "IOS", "Android"), **variants[h5["type"]]}, h5)
        if h5["type"] == "Wap":
            check(re.match(r"https?://[^/?#\s]+", h5["wap_url"]))
    if name == "pay.contractOrder":
        check(
            len(f["contract_code"]) <= 64 and len(f["contract_display_account"]) <= 64
        )
    if "version" in f:
        check("detail" in f, "detail")


def native_url(value: str, config: Any = None):
    """校验微信 Native 链接和可选商户身份，不重排原查询串."""
    if not re.fullmatch(
        r"weixin://(?:wxpay|pay\.weixin\.qq\.com|pay\.wechatpay\.cn)/bizpayurl(?:/up)?\?[!-~]+",
        value,
    ) or re.search(r"[\\#]|%(?![0-9a-fA-F]{2})", value):
        return False
    query = value.split("?", 1)[1]
    pairs = parse_qsl(query, keep_blank_values=True)
    items = dict(pairs)
    if (
        len(items) != len(pairs)
        or len(pairs) != len(query.split("&"))
        or any(not v.strip() for v in items.values())
    ):
        return False
    if config is not None:
        if (
            any(
                not re.fullmatch("[A-Za-z0-9_]+", p.split("=")[0])
                for p in query.split("&")
            )
            or items.get("mch_id", config.mch_id) != config.mch_id
            or items.get("appid", config.app_id) != config.app_id
            or {"sub_appid", "sub_mch_id"}.intersection(items)
        ):
            return False
        if value.startswith("weixin://wxpay/"):
            return not {"pr", "sr"} <= items.keys()
    return len({"pr", "sr"}.intersection(items)) == 1


def _conditions(name: str, f: Fields, c: Credentials, route: dict):
    if "sub_appid" in f:
        check("sub_mch_id" in f, "sub_mch_id")
    if "sub_openid" in f:
        check("sub_appid" in f, "sub_appid")
    if "time_start" in f and "time_expire" in f:
        check(f["time_start"] < f["time_expire"], "time_expire")
    if choices := route.get("identifiers"):
        supplied = {key for group in choices for key in group if key in f}
        check(any(supplied == set(group) for group in choices), "identifiers")
    if name in ("pay.unifiedOrder", "pay.microPay", "pay.contractOrder"):
        _prepay(name, f)
    if name.startswith("papay.") or name in (
        "pay.contractOrder",
        "pay.papPayApply",
        "mmpaymkttransfers.sendMiniProgramHb",
    ):
        check(not any(re.search(r"[\U00010000-\U0010ffff]", v) for v in f.values()))
    if name == "pay.papPayApply":
        f["trade_type"] = "PAP"
    if name in ("secapi.pay.refund", "papay.refund"):
        check(int(f["refund_fee"]) <= int(f["total_fee"]), "refund_fee")
    if name == "secapi.pay.profitSharingReturn":
        check(f["return_account"] != c.mch_id)
    if name == "secapi.pay.profitSharing":
        payer = f.get("sub_mch_id", c.mch_id)
        check(
            not any(
                r["type"] == "MERCHANT_ID" and r["account"] == payer
                for r in json_data(f["receivers"])
            )
        )
    if name == "tools.shortUrl":
        check(native_url(f["long_url"], c), "long_url")
    if name == "payitil.report":
        if "trades" in f:
            check(not {k.rstrip("?") for k in DETAIL}.intersection(f))
        else:
            check(
                {"execute_time_", "return_code", "result_code", "user_ip"} <= f.keys()
            )
            check("sub_mch_id" in f or "return_msg" in f)
        if "sub_mch_id" not in f:
            check(
                ("trades" in f)
                == (
                    f["interface_url"]
                    == "https://api.mch.weixin.qq.com/pay/batchreport/micropay/total"
                )
            )
    if name in ("mmpaymkttransfers.sendMiniProgramHb", "mmpaymkttransfers.sendRedPack"):
        check("scene_id" in f or 100 <= int(f["total_amount"]) <= 20000, "scene_id")
        if name.endswith("sendMiniProgramHb"):
            bill = f["mch_billno"]
            check(
                bill.startswith(c.mch_id)
                and re.fullmatch("[0-9]{18}", bill[len(c.mch_id) :])
                and datestr(bill[-18:-10], "date"),
                "mch_billno",
            )
            f.update(total_num="1", notify_way="MINI_PROGRAM_JSAPI")
    if name == "mmpaymkttransfers.getHbInfo":
        f["bill_type"] = "MCHT"
    if name.endswith("payWwSpTrans2Pocket"):
        check(f["check_name"] != "FORCE_CHECK" or "re_user_name" in f)
        check(
            f["ww_msg_type"] != "APPROVAL_MSG"
            or {"approval_number", "approval_type"} <= f.keys()
        )
    if name.endswith(("customDeclareOrder", "customDeclareRedeclare")):
        check(f["customs"] == "NO" or "mch_customs_no" in f)
        if name.endswith("customDeclareOrder"):
            fees = {"order_fee", "transport_fee", "product_fee"}
            if "sub_order_no" in f:
                check(
                    fees <= f.keys()
                    and "fee_type" in f
                    and int(f["order_fee"])
                    == int(f["transport_fee"]) + int(f["product_fee"])
                )
            else:
                check(not fees.intersection(f))
            check(len({"cert_type", "cert_id", "name"}.intersection(f)) in (0, 3))


def _bank(fields, grants):
    key = grants.get(fields.pop("public_key", None), "pub_key")
    shape = {
        k: v for k, v in RULES["mmpaysptrans.payBank"].items() if k != "public_key"
    }
    f = validate(shape, fields)
    check(int(f["amount"]) <= 2000000)
    check(
        not re.search(
            r"[\x00-\x1f\x7f-\x9f\U00010000-\U0010ffff]",
            f["true_name"] + f.get("desc", ""),
        )
    )
    for field in ("bank_no", "true_name"):
        try:
            encrypted = key.encrypt(
                f.pop(field).encode(),
                padding.OAEP(
                    mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
                ),
            )
        except ValueError:
            raise RequestError("Invalid V2 bank details") from None
        f["enc_" + field] = base64.b64encode(encrypted).decode()
    return f


def query(fields: Fields) -> str:
    """按键排序并编码签名完成的查询串."""
    return urlencode(sorted(fields.items()), quote_via=quote, safe="~()*!.'-")


def prepare(
    name: str,
    fields: Mapping[str, Any],
    route: dict,
    c: Credentials,
    key: str,
    grants: Grants,
):
    """组装一次发送的原始参数、签名算法、查询串及 XML."""
    profile = route["profile"]
    if name == "getSignKey":
        f = {"mch_id": c.mch_id, "nonce_str": secrets.token_hex(16)}
        f["sign"] = sign(f, c.api_v2_key)
        return f, "MD5", "", encode_xml(f)
    if name == "mmpaysptrans.payBank":
        f = _bank(dict(fields), grants)
    else:
        shape = request_fields(name, route)
        if name == "pay.unifiedOrder" and fields.get("trade_type") == "MWEB":
            shape = {**shape, "body": 128}
        f = validate(shape, fields)
    _conditions(name, f, c, route)
    if route["sandbox"]:
        check("sub_mch_id" not in f)
    policy = route["algorithm"]
    if name == "payitil.report" and "trades" not in f and "sub_mch_id" not in f:
        policy = "select"
    default = "HMAC-SHA256" if name == "papay.h5EntrustWeb" else "MD5"
    algorithm = (c.sign_type or default) if policy == "select" else policy
    if profile != "merchantOnly":
        f["wxappid" if profile in ("redPacket", "workRedPacket") else "appid"] = (
            c.app_id
        )
    f["mch_id"] = c.mch_id
    if profile in ("papayEntrust", "papayContract"):
        f["version"] = "1.0"
        if profile == "papayEntrust":
            f["timestamp"] = str(int(time.time()))
    elif profile != "customs":
        size = 31 if name in ("risk.getPublicKey", "mmpaysptrans.queryBank") else 32
        f["nonce_str"] = secrets.token_hex(16)[:size]
    if profile == "papayOrder":
        f.update(contract_appid=c.app_id, contract_mchid=c.mch_id)
    if policy != "MD5":
        f["sign_type"] = algorithm
    if profile == "face":
        f.update(now=str(int(time.time())), version="1")
    if profile in ("workRedPacket", "workPayment"):
        if not c.work_secret:
            raise ConfigurationError("work_secret required")
        names = (
            "amount appid desc mch_id nonce_str openid partner_trade_no ww_msg_type"
            if profile == "workPayment"
            else "act_name mch_billno mch_id nonce_str re_openid total_amount wxappid"
        )
        f["workwx_sign"] = sign(
            {k: f[k] for k in names.split()}, c.work_secret, label="secret"
        )
    f["sign"] = sign(f, key, algorithm)
    if route["method"] == "GET":
        return f, algorithm, "?" + query(f), b""
    wire = (
        f
        if name != "tools.shortUrl"
        else {**f, "long_url": quote(f["long_url"], safe="~()*!.'-")}
    )
    return f, algorithm, "", encode_xml(wire)
