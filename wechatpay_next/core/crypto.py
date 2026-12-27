"""V3 merchant authentication, pinned platform keys and notification verification."""

import base64
import re
import secrets
import time
from typing import Mapping, Optional

from cryptography import x509
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from ..exceptions import ConfigurationError, RequestError, ResponseError, SignatureError

SCHEME = "WECHATPAY2-SHA256-RSA2048"
# WeChat Pay specifies RSAES-OAEP with SHA-1 for sensitive fields only.
_OAEP = padding.OAEP(padding.MGF1(hashes.SHA1()), hashes.SHA1(), label=None)


class Signer:
    """Hold the merchant private key without exposing its PEM representation."""

    def __init__(self, private_key: bytes):
        """Load an unencrypted merchant RSA-2048 private key."""
        try:
            key = serialization.load_pem_private_key(private_key, password=None)
            if not isinstance(key, rsa.RSAPrivateKey) or key.key_size != 2048:
                raise ValueError
        except (ValueError, TypeError, UnsupportedAlgorithm):
            raise ConfigurationError("invalid merchant private key") from None
        self._key = key

    def sign(self, body: bytes) -> str:
        """Return the Base64 RSA-SHA256 signature over the given bytes."""
        raw = self._key.sign(body, padding.PKCS1v15(), hashes.SHA256())
        return base64.b64encode(raw).decode("ascii")

    def decrypt_bytes(self, value: str) -> bytes:
        """Decrypt a Base64-encoded field after platform authentication."""
        try:
            return self._key.decrypt(base64.b64decode(value, validate=True), _OAEP)
        except (ValueError, TypeError):
            raise ResponseError("invalid encrypted field") from None

    def decrypt(self, value: str) -> str:
        """Decode a decrypted text field as strict UTF-8."""
        try:
            return self.decrypt_bytes(value).decode("utf-8")
        except UnicodeDecodeError:
            raise ResponseError("invalid text in encrypted field") from None


class TrustStore:
    """Select a pinned platform public key or certificate by ID."""

    def __init__(
        self,
        platform_keys: Mapping[str, bytes],
        active_platform_id: Optional[str] = None,
    ):
        """Load trusted PEM data and validate certificate identities."""
        self._keys: dict[str, rsa.RSAPublicKey] = {}
        self._certificates: dict[str, x509.Certificate] = {}
        try:
            for serial, pem in platform_keys.items():
                if re.fullmatch(r"PUB_KEY_ID_[0-9]{1,64}", serial):
                    key = serialization.load_pem_public_key(pem)
                else:
                    cert = x509.load_pem_x509_certificate(pem)
                    if (
                        not re.fullmatch(r"[A-F0-9]{1,64}", serial)
                        or int(serial, 16) != cert.serial_number
                    ):
                        raise ValueError
                    self._certificates[serial] = cert
                    key = cert.public_key()
                if (
                    not isinstance(key, rsa.RSAPublicKey)
                    or key.key_size < 2048
                    or not self._valid(serial, time.time())
                ):
                    raise ValueError
                self._keys[serial] = key
        except (AttributeError, ValueError, TypeError, UnsupportedAlgorithm):
            raise ConfigurationError("invalid platform key or certificate") from None
        if not self._keys or (
            active_platform_id is not None and active_platform_id not in self._keys
        ):
            raise ConfigurationError("missing or unknown platform key")
        self._active = active_platform_id
        if self._active is None and len(self._keys) == 1:
            self._active = next(iter(self._keys))

    def _valid(self, serial: str, now: float) -> bool:
        cert = self._certificates.get(serial)
        return (
            cert is None
            or cert.not_valid_before_utc.timestamp()
            <= now
            <= cert.not_valid_after_utc.timestamp()
        )

    @property
    def active_id(self) -> str:
        """Return the configured outgoing key, checking expiry on each use."""
        if self._active is None or not self._valid(self._active, time.time()):
            raise ConfigurationError("select an active platform key")
        return self._active

    def encrypt(self, value: str) -> str:
        """Encrypt one sensitive request field under the active platform key."""
        try:
            raw = self._keys[self.active_id].encrypt(value.encode("utf-8"), _OAEP)
            return base64.b64encode(raw).decode("ascii")
        except (ValueError, AttributeError):
            raise RequestError("invalid sensitive field or excessive length") from None

    def verify(
        self, headers: Mapping[str, str], body: bytes, now: Optional[int] = None
    ) -> None:
        """Verify the unmodified signed bytes and reject duplicate signature headers.

        Args:
            headers: Original HTTP headers.
            body: Exact response or notification payload.
            now: Unix time in seconds for a deterministic verification clock.

        Raises:
            SignatureError: Missing, stale or invalid signature.
        """
        current = int(time.time()) if now is None else now
        fields: dict[str, str] = {}
        try:
            for name, value in headers.items():
                name = name.lower()
                if name.startswith("wechatpay-"):
                    if name in fields or not isinstance(value, str) or "," in value:
                        raise ValueError
                    fields[name] = value
            serial = fields["wechatpay-serial"]
            nonce = fields["wechatpay-nonce"]
            stamp = fields["wechatpay-timestamp"]
            signature = fields["wechatpay-signature"]
            if (
                fields.get("wechatpay-signature-type", SCHEME) != SCHEME
                or not re.fullmatch(r"[!-~]{1,128}", nonce)
                or not re.fullmatch(r"[0-9]{1,12}", stamp)
                or abs(int(stamp) - current) > 300
                or not self._valid(serial, current)
                or len(signature) > 2048
            ):
                raise ValueError
            raw = base64.b64decode(signature, validate=True)
            if base64.b64encode(raw).decode("ascii") != signature:
                raise ValueError
            data = f"{stamp}\n{nonce}\n".encode("ascii") + body + b"\n"
            self._keys[serial].verify(raw, data, padding.PKCS1v15(), hashes.SHA256())
        except (KeyError, ValueError, TypeError, InvalidSignature, AttributeError):
            raise SignatureError("invalid platform signature") from None


def _check_merchant_identity(mch_id: str, merchant_serial_no: str) -> None:
    if not isinstance(mch_id, str) or not re.fullmatch("[0-9]{1,32}", mch_id):
        raise ConfigurationError("invalid mch_id")
    if not isinstance(merchant_serial_no, str) or not re.fullmatch(
        "[0-9A-F]{1,64}", merchant_serial_no
    ):
        raise ConfigurationError("invalid merchant_serial_no")


class Authentication:
    """Bind a signing identity to the platform keys for one client."""

    def __init__(
        self, mch_id: str, merchant_serial_no: str, signer: Signer, trust: TrustStore
    ):
        """Validate fields included in the Authorization header."""
        _check_merchant_identity(mch_id, merchant_serial_no)
        self.mch_id = mch_id
        self.serial = merchant_serial_no
        self.signer = signer
        self.trust = trust
        self.platform_id = trust.active_id

    def authorize(self, method: str, target: str, body: bytes) -> dict[str, str]:
        """Sign the encoded path with query and the exact payload or upload meta."""
        ts, nonce = int(time.time()), secrets.token_hex(16)
        data = f"{method}\n{target}\n{ts}\n{nonce}\n".encode("ascii") + body + b"\n"
        signature = self.signer.sign(data)
        return {
            "Wechatpay-Serial": self.trust.active_id,
            "Authorization": (
                f'{SCHEME} mchid="{self.mch_id}",nonce_str="{nonce}",'
                f'timestamp="{ts}",serial_no="{self.serial}",signature="{signature}"'
            ),
        }
