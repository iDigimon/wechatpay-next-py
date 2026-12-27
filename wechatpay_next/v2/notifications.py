"""V2 的支付、退款、委托代扣和签约通知."""

import base64
import hashlib
import re
from typing import Literal, Optional

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.padding import PKCS7

from ..exceptions import ConfigurationError, RequestError, ResponseError
from ._details import amounts, check_sub_openid, require
from ._protocol import APP, MCH, Fields, Result, parse_xml, verify
from ._request import datestr, serial
from .credentials import Credentials

Scenario = Literal[
    "payment", "contract_payment", "refund", "papay_contract", "papay_payment"
]


def _decrypt(ciphertext, key):
    try:
        data = base64.b64decode(ciphertext, validate=True)
        require(base64.b64encode(data).decode() == ciphertext)
        secret = hashlib.md5(key.encode()).hexdigest().encode()
        decryptor = Cipher(algorithms.AES(secret), modes.ECB()).decryptor()
        padded = decryptor.update(data) + decryptor.finalize()
        unpadder = PKCS7(128).unpadder()
        return parse_xml(unpadder.update(padded) + unpadder.finalize(), "root")[0]
    except (ResponseError, ValueError):
        raise ResponseError("Invalid V2 refund notification") from None


def _required(d, *keys):
    require(all(d.get(k, "").strip() for k in keys))


def _contract(d):
    require(
        d.get("result_code") == "SUCCESS"
        and re.fullmatch("[a-zA-Z0-9]{1,128}", d.get("contract_code", ""))
        and re.fullmatch("[1-9][0-9]{0,27}", d.get("plan_id", ""))
        and serial(d.get("request_serial", ""))
        and datestr(d.get("operate_time"), "papay")
    )
    require(
        not {
            "transaction_id",
            "out_trade_no",
            "trade_state",
            "trade_type",
            "total_fee",
        }.intersection(d)
    )
    _required(d, "openid")
    require(len(d["openid"]) <= 32)
    if d.get("change_type") == "ADD":
        require(
            "contract_termination_mode" not in d
            and (
                "contract_expired_time" not in d
                or datestr(d["contract_expired_time"], "papay")
            )
        )
    else:
        require(
            d.get("change_type") == "DELETE"
            and "contract_expired_time" not in d
            and d.get("contract_termination_mode", "1")
            in ("1", "2", "3", "4", "5", "7")
        )


def _charge(d):
    require(
        re.fullmatch("[a-zA-Z0-9_|*@-]{1,32}", d.get("out_trade_no", ""))
        and d.get("trade_type", "PAP") == "PAP"
        and not {"change_type", "contract_code", "request_serial"}.intersection(d)
    )
    if d.get("result_code") == "FAIL":
        require(
            not {
                "trade_state",
                "transaction_id",
                "total_fee",
                "cash_fee",
                "time_end",
            }.intersection(d)
            and re.fullmatch("[A-Z0-9_]{1,32}", d.get("err_code", "FAIL"))
        )
        return
    require(
        d.get("result_code") == "SUCCESS"
        and d.get("trade_state") == "SUCCESS"
        and not d.get("err_code")
        and datestr(d.get("time_end"))
    )
    _required(d, "openid", "bank_type", "transaction_id")
    amounts(d, True)
    count = int(d.get("coupon_count", 0))
    for key in ("coupon_fee", "coupon_id"):
        require(sum(bool(re.fullmatch(key + "_[0-9]+", k)) for k in d) == count)


class Notifications:
    """客户端和独立 Web 路由均可使用的 V2 通知处理器."""

    def __init__(self, *, credentials: Credentials):
        """绑定通知接收方的 V2 签名配置."""
        if not isinstance(credentials, Credentials):
            raise ConfigurationError("Expected V2 credentials")
        self._config = credentials
        self._role: Optional[str] = None

    @classmethod
    def _for_client(cls, credentials: Credentials, role: str) -> "Notifications":
        receiver = cls(credentials=credentials)
        receiver._role = role
        return receiver

    def parse(
        self,
        scenario: Scenario,
        raw_body: bytes,
        *,
        sub_mch_id: Optional[str] = None,
        sub_app_id: Optional[str] = None,
    ) -> Result:
        """按预先配置的场景校验 XML 并解密退款内容.

        Args:
            scenario: 普通支付、签约支付、退款、签解约或代扣结果。
            raw_body: 未修改的原始 XML 字节。
            sub_mch_id: 服务商客户端必须提供预期子商户号，不适用于签约支付。
            sub_app_id: 预期子应用 ID，须同时提供子商户号。

        Returns:
            已核对的 XML 字段。应继续核对业务单号、金额、状态并幂等入账。

        Raises:
            WeChatPayError: 场景、签名、身份、金额或密文异常。
        """
        if (
            (self._role == "partner" and sub_mch_id is None)
            or (self._role == "merchant" and sub_mch_id is not None)
            or scenario
            not in (
                "payment",
                "contract_payment",
                "refund",
                "papay_contract",
                "papay_payment",
            )
            or (
                sub_mch_id is not None
                and (
                    scenario == "contract_payment"
                    or not isinstance(sub_mch_id, str)
                    or not MCH.fullmatch(sub_mch_id)
                )
            )
            or (
                sub_app_id is not None
                and (
                    not sub_mch_id
                    or scenario == "papay_contract"
                    or not isinstance(sub_app_id, str)
                    or not APP.fullmatch(sub_app_id)
                )
            )
        ):
            raise RequestError("Invalid V2 notification configuration")
        c = self._config
        d, _ = parse_xml(raw_body)
        if scenario != "refund" or "sign" in d or "sign_type" in d:
            verify(
                d,
                c.api_v2_key,
                (c.sign_type or "MD5") if scenario in ("payment", "refund") else "MD5",
            )
        require(
            d.get("return_code") == "SUCCESS"
            and d.get("mch_id") == c.mch_id
            and d.get("sub_mch_id") == sub_mch_id
        )
        if "sub_appid" in d:
            require(sub_mch_id and APP.fullmatch(d["sub_appid"]))
        if scenario == "payment":
            check_sub_openid(d)
        if sub_app_id is not None:
            require(d.get("sub_appid") == sub_app_id)
        if scenario != "papay_contract" or "appid" in d:
            require(d.get("appid") == c.app_id)
        if scenario != "papay_contract":
            _required(d, "nonce_str")
        if scenario in ("papay_payment", "papay_contract"):
            _required(d, "contract_id")
            require(len(d["contract_id"]) <= 32 and "req_info" not in d)
            if scenario == "papay_contract":
                _contract(d)
            else:
                _charge(d)
        elif scenario == "refund":
            require("req_info" in d and "result_code" not in d)
            inner: Fields = _decrypt(d["req_info"], c.api_v2_key)
            for k in ("appid", "mch_id", "sub_appid", "sub_mch_id"):
                require(k not in inner or inner[k] == d.get(k))
                if k in d:
                    inner[k] = d[k]
            d = inner
            _required(
                d,
                "out_trade_no",
                "transaction_id",
                "total_fee",
                "refund_id",
                "out_refund_no",
                "refund_fee",
            )
            amounts(d)
            require(d.get("refund_status") in ("SUCCESS", "CHANGE", "REFUNDCLOSE"))
        else:
            _required(d, "out_trade_no", "transaction_id", "trade_type", "openid")
            require(
                d.get("result_code") == "SUCCESS"
                and d["trade_type"] != "PAP"
                and not {"contract_id", "change_type", "req_info"}.intersection(d)
            )
            if scenario == "contract_payment":
                require(d["trade_type"] in ("JSAPI", "APP", "NATIVE", "MWEB"))
            amounts(d, True)
        return Result.model_validate(d)

    @staticmethod
    def acknowledge() -> bytes:
        """持久化成功后返回 HTTP 200 所需的 text/xml 应答字节."""
        return (
            b"<xml><return_code>SUCCESS</return_code><return_msg>OK</return_msg></xml>"
        )

    @staticmethod
    def reject() -> bytes:
        """返回 HTTP 200 所需的失败应答字节."""
        return (
            b"<xml><return_code>FAIL</return_code><return_msg>FAIL</return_msg></xml>"
        )
