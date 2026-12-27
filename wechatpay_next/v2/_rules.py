"""V2 请求字段，供静态类型生成器和运行时校验器共用.

键后缀问号表示可选，整数表示最大字符数，元组表示枚举，其余值对应命名规则。
"""

from typing import Union

Shape = dict[str, Union[int, str, tuple[str, ...]]]
ORDER = {"out_trade_no?": "order", "transaction_id?": 32}
PURCHASE = {"out_trade_no?": "purchase", "transaction_id?": 32}
REFUND = {
    "out_refund_no": "refund",
    "total_fee": "amount",
    "refund_fee": "amount",
    "refund_fee_type?": ("CNY",),
    "refund_desc?": 80,
    "refund_account?": (
        "REFUND_SOURCE_UNSETTLED_FUNDS",
        "REFUND_SOURCE_RECHARGE_FUNDS",
    ),
    "notify_url?": "url",
}
REFUND_QUERY = {"out_refund_no?": "refund", "refund_id?": 32, "offset?": "uint"}
BUY = {
    "body": 127,
    "version?": ("1.0",),
    "out_trade_no": "purchase",
    "total_fee": "amount",
    "spbill_create_ip": "ip",
    "fee_type?": ("CNY",),
    "device_info?": 32,
    "detail?": "order_detail",
    "attach?": 127,
    "time_start?": "time",
    "time_expire?": "time",
    "goods_tag?": 32,
    "receipt?": ("Y", "N"),
    "profit_sharing?": ("Y", "N"),
    "scene_info?": "scene",
}
CHANNEL = ("JSAPI", "NATIVE", "APP", "MWEB")
PACKET = {
    "mch_billno": "bill",
    "re_openid": 32,
    "total_amount": "amount",
    "wishing": 128,
    "act_name": 32,
    "remark": 256,
    "scene_id?": tuple(f"PRODUCT_{i}" for i in range(1, 9)),
}
SHARE = {"transaction_id": 32, "out_order_no": "refund"}
RETURN = {"order_id?": 64, "out_order_no?": "refund", "out_return_no": "refund"}
BILL = {"bill_date": "date", "tar_type?": ("GZIP",)}
REPORT = {"interface_url": "report_url", "user_ip": "report_ip", "device_info?": 32}
DETAIL = {
    "execute_time_?": "uint",
    "return_msg?": 128,
    "return_code?": ("SUCCESS", "FAIL"),
    "result_code?": ("SUCCESS", "FAIL"),
    "err_code?": 32,
    "err_code_des?": 128,
    "out_trade_no?": "order",
    "time?": "time",
}
CUSTOMS = {
    "customs": 32,
    "out_trade_no?": "order",
    "transaction_id?": 32,
    "sub_order_no?": 32,
    "sub_order_id?": 32,
}
CONTRACT = {"contract_id?": 32, "plan_id?": "plan", "contract_code?": "code"}
PAP = {
    "body": 127,
    "out_trade_no": "pap_order",
    "total_fee": "int32",
    "notify_url": "url",
    "detail?": 8192,
    "attach?": 128,
    "goods_tag?": 32,
}
ENTRUST = {
    "plan_id": "plan_id",
    "contract_code": "code",
    "request_serial": "serial",
    "contract_display_account": 128,
    "notify_url": "url",
}
BANK_CODES = tuple(
    "1002 1005 1003 1026 1020 1001 1066 1006 1010 1021 1004 1009 1022 1027 1025 1056 4836 1024 1054 4755 4216 4051 4753 4761 4036 4752 4756 4767 4115 4150 4156 4166 4157 4153 4113 4108 4076 4052 4764 4217 4072 4769 4778 4766 4758 4763".split()
)

RULES: dict[str, Shape] = {
    "pay.unifiedOrder": {
        **BUY,
        "trade_type": CHANNEL,
        "notify_url": "url",
        "product_id?": 32,
        "openid?": 128,
        "limit_pay?": ("no_credit",),
    },
    "pay.orderQuery": {**PURCHASE, "version?": ("1.0",)},
    "pay.closeOrder": {"out_trade_no": "purchase"},
    "pay.microPay": {**BUY, "detail?": "micro_detail", "auth_code": "auth"},
    "secapi.pay.reverse": ORDER,
    "secapi.pay.refund": {**PURCHASE, **REFUND},
    "pay.refundQuery": {**PURCHASE, **REFUND_QUERY},
    "pay.downloadBill": {
        **BILL,
        "bill_type?": ("ALL", "SUCCESS", "REFUND", "RECHARGE_REFUND"),
    },
    "pay.downloadFundFlow": {**BILL, "account_type": ("Basic", "Operation", "Fees")},
    "tools.authCodeToOpenId": {"auth_code": "auth"},
    "tools.shortUrl": {"long_url": 512},
    "secapi.pay.profitSharing": {**SHARE, "receivers": "allocations"},
    "secapi.pay.multiProfitSharing": {**SHARE, "receivers": "allocations"},
    "pay.profitSharingQuery": SHARE,
    "pay.profitSharingOrderAmountQuery": {"transaction_id": 32},
    "pay.profitSharingAddReceiver": {"receiver": "receiver"},
    "pay.profitSharingRemoveReceiver": {"receiver": "account"},
    "secapi.pay.profitSharingFinish": {**SHARE, "description": 80},
    "pay.profitSharingReturnQuery": RETURN,
    "secapi.pay.profitSharingReturn": {
        **RETURN,
        "return_account_type": ("MERCHANT_ID",),
        "return_account": "merchant",
        "return_amount": "amount",
        "description": 80,
    },
    "papay.preEntrustWeb": {**ENTRUST, "return_app?": ("Y",)},
    "papay.h5EntrustWeb": {**ENTRUST, "clientip": "client_ip", "return_appid?": "app"},
    "papay.queryContract": CONTRACT,
    "papay.deleteContract": {**CONTRACT, "contract_termination_remark": 512},
    "papay.orderQuery": ORDER,
    "papay.refund": {**ORDER, **REFUND},
    "papay.refundQuery": {**ORDER, **REFUND_QUERY},
    "pay.papPayApply": {
        **PAP,
        "contract_id": 32,
        "trade_type?": ("PAP",),
        "fee_type?": ("CNY",),
        "spbill_create_ip?": "report_ip",
    },
    "pay.contractOrder": {
        **PAP,
        **ENTRUST,
        "attach?": 127,
        "plan_id": "int32",
        "contract_notify_url": "url",
        "trade_type": CHANNEL,
        "spbill_create_ip": "report_ip",
        "device_info?": 32,
        "time_start?": "time",
        "time_expire?": "time",
        "product_id?": 32,
        "openid?": 128,
    },
    "payitil.report": {**REPORT, **DETAIL, "trades?": "trades"},
    "risk.getPublicKey": {},
    "mmpaysptrans.payBank": {
        "partner_trade_no": "bank_order",
        "bank_code": BANK_CODES,
        "bank_no": "digits",
        "true_name": 1024,
        "amount": "amount",
        "desc?": 100,
        "public_key": "key",
    },
    "mmpaysptrans.queryBank": {"partner_trade_no": "bank_order"},
    "mmpaymkttransfers.sendMiniProgramHb": {
        **PACKET,
        "send_name": 32,
        "total_amount": "int32",
    },
    "mmpaymkttransfers.sendRedPack": {
        **PACKET,
        "total_num": "one",
        "send_name": 32,
        "client_ip": "packet_ip",
        "risk_info?": 128,
    },
    "mmpaymkttransfers.getHbInfo": {"mch_billno": "bill", "bill_type?": ("MCHT",)},
    "mmpaymkttransfers.sendWorkWxRedPack": {
        **PACKET,
        "scene_id?": 32,
        "sender_name?": 32,
        "agentid?": "uint",
    },
    "mmpaymkttransfers.queryWorkWxRedPack": {"mch_billno": "bill"},
    "mmpaymkttransfers.promotion.payWwSpTrans2Pocket": {
        "partner_trade_no": 32,
        "openid": 128,
        "amount": "amount",
        "desc": 100,
        "check_name": ("FORCE_CHECK", "NO_CHECK"),
        "spbill_create_ip": "ip",
        "ww_msg_type": ("NORMAL_MSG", "APPROVAL_MSG"),
        "act_name": 32,
        "re_user_name?": 64,
        "approval_number?": 64,
        "approval_type?": "one",
    },
    "mmpaymkttransfers.promotion.queryWwSpTrans2Pocket": {"partner_trade_no": 32},
    "cgiBin.mch.customs.customDeclareOrder": {
        "transaction_id": 32,
        "out_trade_no": "order",
        "customs": 32,
        "mch_customs_no?": 32,
        "duty?": "uint",
        "action_type?": ("ADD", "MODIFY"),
        "sub_order_no?": 32,
        "fee_type?": ("CNY",),
        "order_fee?": "amount",
        "transport_fee?": "uint",
        "product_fee?": "uint",
        "cert_type?": ("IDCARD",),
        "cert_id?": 64,
        "name?": 64,
    },
    "cgiBin.mch.customs.customDeclareQuery": CUSTOMS,
    "cgiBin.mch.newCustoms.customDeclareRedeclare": {**CUSTOMS, "mch_customs_no?": 32},
    "face.getWxPayFaceAuthInfo": {
        "store_id": 32,
        "store_name": 128,
        "device_id": 32,
        "rawdata": 2048,
        "attach?": "json",
    },
}


def request_fields(name: str, route: dict) -> Shape:
    """由角色契约构造生成器与请求校验器共用的字段集."""
    fields = RULES[name]
    if route["role"] != "partner":
        return fields
    result = fields.copy()
    sub = route["subMerchant"]
    if sub == "required":
        result["sub_mch_id"] = "merchant"
    elif sub in ("optional", "choice"):
        result["sub_mch_id?"] = "merchant"
    if route["subApp"]:
        result["sub_appid?"] = "app"
    if sub == "choice" or route.get("brand"):
        result["brand_mch_id?"] = "merchant"
    if name == "pay.unifiedOrder":
        result["sub_openid?"] = 128
    elif name == "mmpaymkttransfers.sendRedPack":
        result["msgappid"] = "app"
    elif name == "pay.papPayApply":
        del result["spbill_create_ip?"]
        result.update({"spbill_create_ip": "ip", "receipt?": ("Y",)})
    elif name == "payitil.report":
        result["user_ip?"] = result.pop("user_ip")
    return result
