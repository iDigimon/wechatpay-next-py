"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class EncryptedPlatformCertificate(Response):
    """EncryptedPlatformCertificate 响应字段.

    Attributes:
        algorithm: 平台证书密文使用的加密算法。必返。
        nonce: 解密平台证书所用的随机串。必返，最多 16 个字符。
        associated_data: 证书解密时参与认证的附加数据。可省略。
        ciphertext: 加密后的平台证书内容。必返，最多 1048576 个字符。
    """

    algorithm: Literal["AEAD_AES_256_GCM"]
    nonce: str
    associated_data: Optional[Literal["certificate"]] = None
    ciphertext: str


class PlatformCertificateEntry(Response):
    """PlatformCertificateEntry 响应字段.

    Attributes:
        serial_no: 微信支付平台证书序列号。必返，最多 64 个字符。
        effective_time: 平台证书的生效时间。可省略。
        expire_time: 微信支付平台证书的有效期截止时间。可省略。
        encrypt_certificate: 加密的平台证书及其解密参数。必返。
    """

    serial_no: str
    effective_time: Optional[str] = None
    expire_time: Optional[str] = None
    encrypt_certificate: EncryptedPlatformCertificate


class PlatformCertificates(Response):
    """PlatformCertificates 响应字段.

    Attributes:
        data: 已验签的加密证书，调用 decryptPlatformCertificates 解密和校验。必返。
    """

    data: list[PlatformCertificateEntry]


for _model in (
    EncryptedPlatformCertificate,
    PlatformCertificateEntry,
    PlatformCertificates,
):
    _model.__module__ = f"{__package__}.responses"
