"""V2 响应验签、身份核对和业务结果解码."""

import re
from urllib.parse import parse_qs, parse_qsl, urlsplit

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from ..exceptions import ResponseError
from ._bills import download
from ._details import amounts, check_sub_openid, customs, refunds, require, sharing
from ._protocol import APP, MCH, V2APIError, parse_xml, verify
from ._request import datestr, json_data, native_url, serial
from ._rules import CHANNEL

_ORDER_QUERIES = ("pay.orderQuery", "papay.orderQuery")
_REFUND_QUERIES = ("pay.refundQuery", "papay.refundQuery")


def _public_key(pem):
    require(
        len(pem) <= 2048
        and re.fullmatch(
            r"-----BEGIN (RSA PUBLIC KEY|PUBLIC KEY)-----\r?\n[A-Za-z0-9+/=\r\n]+\r?\n-----END \1-----",
            pem.strip(),
        )
    )
    try:
        key = serialization.load_pem_public_key(pem.encode())
        require(isinstance(key, rsa.RSAPublicKey) and 2048 <= key.key_size <= 6144)
        return key
    except (ValueError, TypeError):
        raise ResponseError("Invalid bank transfer key") from None


def _contract(d):
    require(d["contract_state"] in ("0", "1", "9") and serial(d["request_serial"]))
    require(
        all(
            datestr(d[k], "papay")
            for k in ("contract_signed_time", "contract_expired_time")
        )
    )
    if d["contract_state"] != "1":
        require(
            not {
                "contract_terminated_time",
                "contract_termination_mode",
                "contract_termination_remark",
            }.intersection(d)
        )
    else:
        require(
            "contract_terminated_time" not in d
            or datestr(d["contract_terminated_time"], "papay")
        )
        require(
            d.get("contract_termination_mode", "1") in ("1", "2", "3", "4", "5", "7")
        )


def _specific(name, route, d, sent):
    short = r"weixin://wxpay/s/[A-Za-z0-9_~-]+"
    if name in ("pay.unifiedOrder", "pay.contractOrder"):
        require(re.fullmatch("[!-~]{1,64}", d["prepay_id"]))
        if name == "pay.contractOrder":
            require(d["contract_result_code"] in ("SUCCESS", "FAIL"))
        if d["trade_type"] == "NATIVE":
            url = d.get("code_url", "")
            require(
                native_url(url)
                or name == "pay.contractOrder"
                and re.fullmatch(short, url)
            )
        if d["trade_type"] == "MWEB":
            url = d.get("mweb_url", "")
            require(
                re.fullmatch(r"https://wx\.tenpay\.com/[!-~]+", url)
                and not re.search(r"[\\#]|%(?![0-9a-fA-F]{2})", url)
                and "redirect_url"
                not in parse_qs(urlsplit(url).query, keep_blank_values=True)
            )
    if name == "pay.microPay":
        require(d["trade_type"] == "MICROPAY")
    if name in _ORDER_QUERIES and (
        "transaction_id" in sent or d["trade_state"] == "SUCCESS"
    ):
        require(d.get("transaction_id", "").strip())
    if name == "papay.orderQuery" and d["trade_state"] == "SUCCESS":
        require(
            d.get("trade_type") in (*CHANNEL, "PAP")
            and d.get("bank_type", "").strip()
            and d.get("trade_state_desc", "").strip()
            and datestr(d.get("time_end"))
        )
        if route["role"] == "partner":
            require(d.get("openid", "").strip())
    if name in _REFUND_QUERIES:
        rows = refunds(d)
        for k in ("refund_id", "out_refund_no"):
            if k in sent:
                require(any(row[k] == sent[k] for row in rows.values()))
    if name.endswith("customDeclareQuery"):
        customs(d, sent)
    if name == "tools.shortUrl":
        require(len(d["short_url"]) <= 64 and re.fullmatch(short, d["short_url"]))
    if name == "papay.h5EntrustWeb":
        require(
            len(d["redirect_url"]) <= 256
            and re.fullmatch(
                r"https://payapp\.weixin\.qq\.com(?:[/?][^#\s\\]*)?", d["redirect_url"]
            )
        )
    if name == "papay.preEntrustWeb":
        require(
            len(d["pre_entrustweb_id"]) <= 128
            and ("miniprogram_username" in d) == ("miniprogram_path" in d)
        )
    if name in ("papay.deleteContract", "papay.queryContract"):
        require(
            len(d["contract_id"]) <= 32
            and re.fullmatch("[0-9]{1,128}", d["plan_id"])
            and re.fullmatch("[a-zA-Z0-9]{1,128}", d["contract_code"])
        )
        if name == "papay.queryContract":
            _contract(d)
    if name in (
        "secapi.pay.profitSharing",
        "secapi.pay.multiProfitSharing",
        "pay.profitSharingQuery",
    ):
        rows = sharing(d, route["sharingFormat"])
        if "receivers" in sent:
            expected = {
                (r["type"], r["account"]): (r["amount"], r["description"])
                for r in json_data(sent["receivers"])
            }
            require(
                all(
                    expected.get((row["type"], row["account"]))
                    == (row["amount"], row["description"])
                    for row in rows
                )
            )
            require(d["status"] == "PROCESSING" or len(rows) == len(expected))
    if name in ("pay.profitSharingAddReceiver", "pay.profitSharingRemoveReceiver"):
        actual = json_data(d["receiver"])
        expected = json_data(sent["receiver"])
        require(
            isinstance(actual, dict)
            and all(actual.get(k) == expected[k] for k in ("type", "account"))
        )
    if name in ("pay.profitSharingReturnQuery", "secapi.pay.profitSharingReturn"):
        require(
            d["return_account_type"] == "MERCHANT_ID"
            and MCH.fullmatch(d["return_account"])
            and d["return_account"] != sent["mch_id"]
        )
        require(
            d["result"] in ("PROCESSING", "SUCCESS", "FAILED")
            and ("fail_reason" not in d or d["result"] == "FAILED")
        )
        if "finish_time" in d or d["result"] != "PROCESSING":
            require(datestr(d.get("finish_time")))
    if name == "mmpaymkttransfers.sendMiniProgramHb":
        require(re.fullmatch("[!-~]+", d["package"]) and len(d["send_listid"]) <= 32)
        pairs = parse_qsl(d["package"], keep_blank_values=True)
        params = dict(pairs)
        require(
            len(params) == len(pairs)
            and params.get("mchid") == sent["mch_id"]
            and params.get("appid") == sent["wxappid"]
            and all(params.get(k, "").strip() for k in ("sendid", "ver", "sign"))
        )
    if name.startswith(("mmpaysptrans.", "risk.")):
        require(d.get("err_code") in (None, "", "SUCCESS"))
    if name.startswith("mmpaysptrans."):
        require(
            0 < int(d["amount"]) <= 2000000
            and int(d["cmms_amt"]) <= 2500
            and len(d["payment_no"]) <= 64
        )
        if name.endswith("queryBank"):
            require(
                d["status"]
                in ("PROCESSING", "处理中", "SUCCESS", "FAILED", "BANK_FAIL")
                and all(
                    re.fullmatch("[a-fA-F0-9]{32}", d[k])
                    for k in ("bank_no_md5", "true_name_md5")
                )
            )


def decode(name, route, sent, key, algorithm, raw, digest, model, grants):
    """先按策略验签和核对商户、订单，再解析消息并保留未知字段."""
    policy = route["response"]
    profile = route["profile"]
    if policy == "bill" and not raw[:1024].lstrip(b"\xef\xbb\xbf \r\t\n").startswith(
        b"<"
    ):
        kind = "trade" if name == "pay.downloadBill" else "fund_flow"
        return download(
            kind,
            raw,
            sent.get("tar_type") == "GZIP",
            digest if kind == "fund_flow" else None,
        )
    d, packets = parse_xml(raw, allow_list=name == "mmpaymkttransfers.getHbInfo")
    unsigned_failure = name == "papay.queryContract" and d.get("result_code") == "FAIL"
    if (
        "sign" in d
        or "sign_type" in d
        or (
            policy == "signed"
            and d.get("return_code") == "SUCCESS"
            and not unsigned_failure
        )
    ):
        verify(d, key, algorithm)
    if d.get("return_code") == "FAIL":
        raise V2APIError("return_code", d)
    require(d.get("return_code") == "SUCCESS")
    for k in ("appid", "wxappid", "mch_id", "sub_mch_id", "brand_mch_id", "msgappid"):
        require(k not in d or d[k] == sent.get(k))
    if "sub_appid" in d:
        require(d.get("sub_mch_id") and APP.fullmatch(d["sub_appid"]))
        if "sub_appid" in sent or name not in (*_ORDER_QUERIES, *_REFUND_QUERIES):
            require(sent.get("sub_appid") == d["sub_appid"])
    if d.get("result_code") == "FAIL":
        raise V2APIError("result_code", d)
    if name in ("pay.microPay", *_ORDER_QUERIES):
        check_sub_openid(d)
    single = route.get("singleCode")
    require(policy != "bill" and not (single and d.get("error_code")))
    require(
        d.get("result_code") == "SUCCESS"
        or (single or profile == "face")
        and "result_code" not in d
    )
    for k in route["required"]:
        require(
            k in d
            and (d[k].strip() or name == "risk.getPublicKey" and k == "return_msg")
        )
    if (
        policy == "signed"
        and profile != "workRedPacket"
        and name != "mmpaymkttransfers.queryWorkWxRedPack"
    ):
        require(
            ("appid" in d or profile == "merchantOnly")
            and ("mch_id" in d or profile == "face")
            and d.get("sub_mch_id") == sent.get("sub_mch_id")
        )
        if "brand_mch_id" in sent and route.get("subMerchant") == "choice":
            require(d.get("brand_mch_id") == sent["brand_mch_id"])
        require(
            profile in ("customs", "papayContract") or d.get("nonce_str", "").strip()
        )
    if name.startswith("papay.") or name in ("pay.contractOrder", "pay.papPayApply"):
        require(len(d.get("nonce_str", "")) <= 32)
    for k in (
        "transaction_id out_trade_no out_refund_no refund_id total_fee refund_fee "
        "trade_type mch_billno re_openid total_amount partner_trade_no openid "
        "sub_openid amount sub_order_no sub_order_id order_id out_order_no "
        "out_return_no return_account return_amount description contract_id "
        "contract_appid contract_mchid plan_id contract_code request_serial "
        "contract_display_account"
    ).split():
        require(k not in sent or k not in d or d[k] == sent[k])
    amounts(
        d,
        name == "pay.microPay"
        or name in _ORDER_QUERIES
        and d["trade_state"] == "SUCCESS",
    )
    _specific(name, route, d, sent)
    if packets is not None:
        for packet in packets:
            require(packet.get("openid") and packet.get("amount"))
            amounts(packet)
    if route["sandbox"]:
        require(
            "sandbox_signkey" not in d
            and "sandbox" not in d
            and d.get("trade_type", "MICROPAY") == "MICROPAY"
        )
    result = model.model_validate(d if packets is None else {**d, "hblist": packets})
    if name == "risk.getPublicKey":
        grants.remember(result, _public_key(d["pub_key"]))
    if name == "mmpaymkttransfers.sendMiniProgramHb":
        grants.remember(result, d["package"])
    return result
