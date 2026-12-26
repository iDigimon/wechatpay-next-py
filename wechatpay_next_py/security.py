"""Explicitly decrypt verified V3 platform certificates and security test echoes."""

import base64
import re
import weakref
from datetime import datetime, timezone
from threading import RLock
from typing import Optional, TypeVar, cast

from cryptography import x509
from cryptography.exceptions import InvalidTag, UnsupportedAlgorithm
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from pydantic import BaseModel

from .core.crypto import Signer, TrustStore
from .exceptions import ConfigurationError, ResponseError
from .models.responses import (
    PartnerSecurityNotificationData,
    PlatformCertificates,
    SecurityNotificationData,
)

__all__ = ["decrypt_platform_certificates", "decrypt_security_echo"]

_Model = TypeVar("_Model", bound=BaseModel)
# Models are mutable and unhashable. Keep an independent copy only while the
# authenticated object exists and check identity even if the runtime recycles IDs.
_verified: dict[int, tuple[weakref.ReferenceType, BaseModel]] = {}
_lock = RLock()


def _remember(model: BaseModel) -> None:
    key = id(model)

    def discard(ref: weakref.ReferenceType) -> None:
        with _lock:
            entry = _verified.get(key)
            if entry is not None and entry[0] is ref:
                del _verified[key]

    snapshot = model.model_copy(deep=True)
    with _lock:
        _verified[key] = weakref.ref(model, discard), snapshot


def _snapshot(model: _Model) -> _Model:
    with _lock:
        entry = _verified.get(id(model))
    if entry is None or entry[0]() is not model or entry[1] != model:
        raise ResponseError("expected an unchanged, authenticated V3 response")
    return cast(_Model, entry[1])


def _date(value: str) -> datetime:
    if not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
        r"(?:\.[0-9]+)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
        value,
    ):
        raise ValueError
    # Python 3.9 requires exactly 3 or 6 digits in the fractional part.
    value = re.sub(r"\.([0-9]+)", lambda m: "." + m[1][:6].ljust(6, "0"), value)
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def _ciphertext(value: str) -> bytes:
    if len(value) > 1048576:
        raise ResponseError("ciphertext too long")
    try:
        raw = base64.b64decode(value, validate=True)
    except ValueError:
        raise ResponseError("invalid ciphertext") from None
    if base64.b64encode(raw).decode("ascii") != value:
        raise ResponseError("invalid ciphertext")
    return raw


def _register_certificates(response: BaseModel) -> None:
    """Record the original list only after verification by the V3 response decoder."""
    if not isinstance(response, PlatformCertificates) or not response.data:
        raise ResponseError("expected a nonempty certificate list")
    serials: set[int] = set()
    try:
        for item in response.data:
            encrypted = item.encrypt_certificate
            if (
                not re.fullmatch("[0-9A-F]{1,64}", item.serial_no)
                or int(item.serial_no, 16) == 0
                or int(item.serial_no, 16) in serials
                or encrypted.algorithm != "AEAD_AES_256_GCM"
                or encrypted.associated_data not in ("certificate", None)
                or len(encrypted.nonce.encode()) != 12
                or len(_ciphertext(encrypted.ciphertext)) <= 16
            ):
                raise ValueError
            serials.add(int(item.serial_no, 16))
            start = (
                _date(item.effective_time) if item.effective_time is not None else None
            )
            end = _date(item.expire_time) if item.expire_time is not None else None
            if start is not None and end is not None and start >= end:
                raise ValueError
    except (ValueError, TypeError, OverflowError):
        raise ResponseError("invalid encrypted platform certificate metadata") from None
    _remember(response)


def decrypt_platform_certificates(
    response: PlatformCertificates, api_v3_key: bytes
) -> dict[str, bytes]:
    """解密已验签的平台证书列表，不自动更新任何客户端的信任配置.

    Args:
        response: 当前进程中由 certificates.list() 返回的原始对象。
        api_v3_key: 对应商户的 32 字节 API v3 密钥。

    Returns:
        平台证书序列号到 PEM 字节的映射，可显式用作新客户端的 platform_keys。
        轮换时需同时遵守平台指定的弃用时间和证书自身的有效期。

    Raises:
        ConfigurationError: API v3 密钥长度或类型错误。
        ResponseError: 输入未经验证、被修改，或任一证书的认证、序列号、
            密钥类型或有效期校验失败。
    """
    verified = _snapshot(response)
    if not isinstance(verified, PlatformCertificates):
        raise ResponseError("expected a platform certificate response")
    if not isinstance(api_v3_key, bytes) or len(api_v3_key) != 32:
        raise ConfigurationError("expected a 32-byte API v3 key")
    platform_keys: dict[str, bytes] = {}
    try:
        cipher = AESGCM(api_v3_key)
        now = datetime.now(timezone.utc)
        for item in verified.data:
            encrypted = item.encrypt_certificate
            pem = cipher.decrypt(
                encrypted.nonce.encode(),
                _ciphertext(encrypted.ciphertext),
                (encrypted.associated_data or "").encode(),
            )
            certs = x509.load_pem_x509_certificates(pem)
            if (
                len(certs) != 1
                or certs[0].serial_number != int(item.serial_no, 16)
                or (
                    item.effective_time is not None and now < _date(item.effective_time)
                )
                or (item.expire_time is not None and now >= _date(item.expire_time))
            ):
                raise ValueError
            platform_keys[item.serial_no] = certs[0].public_bytes(
                serialization.Encoding.PEM
            )
        # Reuse the client's RSA strength and X.509 validity checks, even when
        # platform activation and deprecation precede the PEM expiry dates.
        TrustStore(platform_keys)
    except (
        InvalidTag,
        ValueError,
        OverflowError,
        UnsupportedAlgorithm,
        ConfigurationError,
    ):
        raise ResponseError("invalid or inactive platform certificate") from None
    return platform_keys


def _register_security_echo(model: BaseModel) -> None:
    """Record security test plaintext after outer signature and GCM verification."""
    if not isinstance(
        model, (SecurityNotificationData, PartnerSecurityNotificationData)
    ):
        raise ResponseError("expected a security notification")
    encrypted = model.encrypt_echo_message
    if encrypted is not None and len(_ciphertext(encrypted)) != 256:
        raise ResponseError("invalid security echo ciphertext")
    _remember(model)


def decrypt_security_echo(
    data: BaseModel, merchant_private_key: bytes
) -> Optional[str]:
    """解密签名验签测试通知内的敏感回显字段.

    Args:
        data: Notifications.parse 解析 security 或 partner_security 后的原始 plaintext。
        merchant_private_key: 商户 API 证书对应的 RSA 2048 位 PEM 私钥。

    Returns:
        内层测试字段的明文，未返回该字段时为 None。

    Raises:
        ConfigurationError: 商户私钥无效。
        ResponseError: 通知未验签、被修改或密文解密失败。
    """
    verified = _snapshot(data)
    if not isinstance(
        verified, (SecurityNotificationData, PartnerSecurityNotificationData)
    ):
        raise ResponseError("expected a security notification")
    if verified.encrypt_echo_message is None:
        return None
    return Signer(merchant_private_key).decrypt(verified.encrypt_echo_message)
