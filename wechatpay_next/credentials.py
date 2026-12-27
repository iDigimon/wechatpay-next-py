"""Immutable signing and trust settings for WeChat Pay V3."""

import re
from dataclasses import InitVar, dataclass, field
from types import MappingProxyType
from typing import Mapping, Optional

from .core.crypto import Signer, _check_merchant_identity
from .exceptions import ConfigurationError


@dataclass(frozen=True, repr=False, eq=False)
class V3Credentials:
    """保存一个 V3 签名商户的身份和平台信任材料.

    凭据对象解析商户私钥后不保存 PEM 原文。平台公钥映射会复制为只读快照，
    创建客户端时解析平台密钥并校验证书。
    更换密钥时，请用新的凭据对象创建客户端。

    Args:
        mch_id: 普通商户或合作伙伴自己的商户号。
        merchant_serial_no: 商户 API 证书序列号。
        merchant_private_key: 与商户证书对应的 PEM 私钥字节。
        platform_keys: 平台公钥 ID 或证书序列号到 PEM 字节的映射。
        app_id: 需要从客户端注入的应用 ID。
        active_platform_id: 同时信任多个平台密钥时，指定出站加密所用的密钥。

    Raises:
        ConfigurationError: 身份、密钥类型或平台密钥映射无效。
    """

    mch_id: str
    merchant_serial_no: str
    merchant_private_key: InitVar[bytes]
    platform_keys: Mapping[str, bytes]
    app_id: Optional[str] = None
    active_platform_id: Optional[str] = None
    _signer: Signer = field(init=False)

    def __post_init__(self, merchant_private_key: bytes) -> None:
        """Reject mutable key material and isolate the caller's trust mapping."""
        _check_merchant_identity(self.mch_id, self.merchant_serial_no)
        if self.app_id is not None and (
            not isinstance(self.app_id, str)
            or not re.fullmatch("[A-Za-z0-9_-]{1,32}", self.app_id)
        ):
            raise ConfigurationError("invalid app_id")
        if not isinstance(merchant_private_key, bytes):
            raise ConfigurationError("invalid merchant private key")
        if not isinstance(self.platform_keys, Mapping):
            raise ConfigurationError("invalid platform key mapping")
        keys = dict(self.platform_keys)
        if not keys or any(
            not isinstance(key, str) or not key or not isinstance(pem, bytes) or not pem
            for key, pem in keys.items()
        ):
            raise ConfigurationError("invalid platform key or certificate")
        if self.active_platform_id is not None and (
            not isinstance(self.active_platform_id, str)
            or self.active_platform_id not in keys
        ):
            raise ConfigurationError("missing or unknown platform key")
        object.__setattr__(self, "platform_keys", MappingProxyType(keys))
        object.__setattr__(self, "_signer", Signer(merchant_private_key))
