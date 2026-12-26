"""微信支付 APIv2 静态凭据、规范签名、XML 和结果类型."""

import hashlib
import hmac
import re
import time
from dataclasses import dataclass
from threading import RLock
from typing import Any, Mapping, Optional
from weakref import ReferenceType, ref
from xml.sax.saxutils import escape

from defusedxml import ElementTree
from pydantic import BaseModel, ConfigDict

from ..exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    SignatureError,
    WeChatPayError,
)

XML_LIMIT = 2 * 1024 * 1024
NAME = re.compile(r"[a-zA-Z_][a-zA-Z0-9_]{0,127}")
APP = re.compile("[a-zA-Z0-9_-]{1,32}")
MCH = re.compile("[0-9]{1,32}")
Fields = dict[str, str]


class Result(BaseModel):
    """保留已验证的 XML 扩展字段，金额及标识均为原始字符串."""

    model_config = ConfigDict(
        frozen=True, extra="allow", strict=True, hide_input_in_errors=True
    )

    def __repr_args__(self):
        """避免显示签名、个人信息和订单原文."""
        return []


class V2APIError(WeChatPayError):
    """通信或业务失败，signed 标记响应是否通过签名验证."""

    def __init__(self, stage: str, fields: Fields):
        """仅保留错误阶段、标准错误码及经验证的撤销提示."""
        self.stage = stage
        self.signed = bool(fields.get("sign"))
        code = fields.get(
            "err_code", fields.get("error_code", fields.get("result_msg", "FAIL"))
        )
        self.code = code if re.fullmatch("[A-Z0-9_]{1,64}", code) else "FAIL"
        self.recall = (
            fields.get("recall")
            if self.signed and fields.get("recall") in ("Y", "N")
            else None
        )
        super().__init__(f"V2 {stage} failure")


@dataclass(frozen=True, repr=False)
class Credentials:
    """商户独立的 V2 签名配置."""

    app_id: str
    mch_id: str
    key: str
    sign_type: Optional[str] = None
    work_secret: Optional[str] = None

    def __post_init__(self):
        """配置必须先于网络连接完成校验."""
        if (
            not isinstance(self.app_id, str)
            or not APP.fullmatch(self.app_id)
            or not isinstance(self.mch_id, str)
            or not MCH.fullmatch(self.mch_id)
            or self.sign_type not in (None, "MD5", "HMAC-SHA256")
            or not isinstance(self.key, str)
            or not self.key.strip()
            or len(self.key.encode("utf8", "replace")) != 32
            or re.search("[\ud800-\udfff]", self.key)
            or (
                self.work_secret is not None
                and (
                    not isinstance(self.work_secret, str)
                    or not self.work_secret.strip()
                )
            )
        ):
            raise ConfigurationError("Invalid V2 credentials")


@dataclass(frozen=True, repr=False)
class _Grant:
    source: ReferenceType
    issued: float
    snapshot: dict[str, Any]
    value: Any


class Grants:
    """只允许当前客户端取得的原始响应授权银行卡加密及红包领取."""

    def __init__(self) -> None:
        """按客户端隔离授权，回收响应时一并移除快照."""
        self._values: dict[int, _Grant] = {}
        self._lock = RLock()

    def remember(self, result: Result, value: Any) -> None:
        """保存对原始结果的弱引用和不可经调用者修改的快照."""
        key = id(result)

        def discard(source: ReferenceType) -> None:
            with self._lock:
                current = self._values.get(key)
                if current is not None and current.source is source:
                    del self._values[key]

        grant = _Grant(ref(result, discard), time.time(), result.model_dump(), value)
        with self._lock:
            self._values[key] = grant

    def get(self, result: Result, kind: str):
        """核对结果的来源、完整性、用途以及领取时限."""
        with self._lock:
            grant = self._values.get(id(result))
        if grant is None or grant.source() is not result:
            raise RequestError("V2 requires the original response from this client")
        if (
            kind not in grant.snapshot
            or grant.snapshot != result.model_dump()
            or (kind == "package" and not 0 <= time.time() - grant.issued < 86400)
        ):
            raise RequestError("Invalid or expired V2 response")
        return grant.value


def sign(
    fields: Mapping[str, str], key: str, algorithm: str = "MD5", label: str = "key"
) -> str:
    """按 ASCII 字段顺序拼接非空原值，XML 转义和 URL 编码在签名后执行."""
    pairs = [f"{k}={v}" for k, v in sorted(fields.items()) if k != "sign" and v != ""]
    message = "&".join([*pairs, f"{label}={key}"]).encode()
    if algorithm == "HMAC-SHA256":
        return hmac.new(key.encode(), message, "sha256").hexdigest().upper()
    if algorithm != "MD5":
        raise ConfigurationError("Unsupported V2 signature algorithm")
    return hashlib.md5(message).hexdigest().upper()


def verify(fields: Fields, key: str, algorithm: str) -> None:
    """按服务端配置校验完整签名，拒绝消息自行选择算法."""
    if fields.get("sign_type", algorithm) != algorithm or not hmac.compare_digest(
        sign(fields, key, algorithm).encode(), fields.get("sign", "").encode()
    ):
        raise SignatureError("Invalid V2 signature")


def encode_xml(fields: Fields) -> bytes:
    """限制 XML 字符和长度，保留签名涉及的回车及交易明细."""
    parts = ["<xml>"]
    for k, v in fields.items():
        if not NAME.fullmatch(k) or re.search(
            r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", v
        ):
            raise RequestError("Invalid XML field")
        text = escape(v, {"\r": "&#13;"})
        if k == "trades":
            text = "<![CDATA[" + v.replace("]]>", "]]]]><![CDATA[>") + "]]>"
        parts.append(f"<{k}>{text}</{k}>")
    raw = ("".join(parts) + "</xml>").encode()
    if len(raw) > XML_LIMIT:
        raise RequestError("V2 request body too large")
    return raw


def parse_xml(
    raw: bytes, root: str = "xml", *, allow_list: bool = False
) -> tuple[Fields, Optional[list[Fields]]]:
    """限制 XML 大小和层数，禁止 DTD、重复字段、属性和非约定结构."""
    if not isinstance(raw, bytes) or not 0 < len(raw) <= XML_LIMIT:
        raise ResponseError("Invalid XML length")
    try:
        text = raw.decode("utf-8-sig")
        text = re.sub(
            r"""^<\?xml\s+version=['"]1\.0['"](?:\s+encoding=['"]utf-?8['"])?(?:\s+standalone=['"](?:yes|no)['"])?\s*\?>""",
            "",
            text,
            flags=re.I,
        )
        if re.search(r"<\?|<!--|<!DOCTYPE|\sxmlns(?:\s*=|:)", text):
            raise ValueError
        element = ElementTree.fromstring(text, forbid_dtd=True)
        if element.tag != root or (element.text or "").strip():
            raise ValueError
        for index, item in enumerate(element.iter()):
            if (
                index >= 4096
                or item.attrib
                or not NAME.fullmatch(item.tag)
                or (item.tail or "").strip()
            ):
                raise ValueError

        def flat(container):
            values = {}
            for node in container:
                if len(node) or node.tag in values:
                    raise ValueError
                values[node.tag] = node.text or ""
            return values

        packets = None
        group = element.find("hblist")
        if group is not None:
            if (
                not allow_list
                or (group.text or "").strip()
                or len(element.findall("hblist")) != 1
            ):
                raise ValueError
            packets = []
            for item in group:
                if item.tag != "hbinfo" or (item.text or "").strip():
                    raise ValueError
                packets.append(flat(item))
            element.remove(group)
        data = flat(element)
        if not data or (packets is not None and "sign" in data):
            raise ValueError
        return data, packets
    except Exception:
        raise ResponseError("Malformed V2 XML") from None
