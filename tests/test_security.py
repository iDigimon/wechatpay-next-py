"""Exercise explicit platform key rotation and signed security notifications."""

import asyncio
import base64
import json
import os
import time
from datetime import datetime, timedelta, timezone

import httpx
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.x509.oid import NameOID

from wechatpay_next import (
    Client,
    ConfigurationError,
    PartnerClient,
    ResponseError,
    SignatureError,
    V3Credentials,
)
from wechatpay_next.aio_api.security.platform import (
    PartnerPlatformAPI as AsyncPartnerPlatformAPI,
)
from wechatpay_next.api.security.platform import PlatformAPI
from wechatpay_next.callback import Notifications
from wechatpay_next.models.responses import PlatformCertificates
from wechatpay_next.security import (
    decrypt_platform_certificates,
    decrypt_security_echo,
)

_SERIAL = "PUB_KEY_ID_10101"
_MERCHANT = "1900000001"


def _pem(key):
    return key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )


@pytest.fixture(scope="module")
def keys():
    return [
        rsa.generate_private_key(public_exponent=65537, key_size=2048) for _ in range(3)
    ]


@pytest.fixture(scope="module")
def api_key():
    return os.urandom(32)


@pytest.fixture(scope="module")
def config(keys):
    return {
        "mch_id": _MERCHANT,
        "merchant_serial_no": "F12345",
        "merchant_private_key": _pem(keys[0]),
        "platform_keys": {
            _SERIAL: keys[1]
            .public_key()
            .public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            ),
        },
    }


def _sign(key, raw, serial=_SERIAL):
    stamp = str(int(time.time()))
    nonce = os.urandom(8).hex()
    sig = key.sign(
        f"{stamp}\n{nonce}\n".encode() + raw + b"\n",
        padding.PKCS1v15(),
        hashes.SHA256(),
    )
    return {
        "Wechatpay-Serial": serial,
        "Wechatpay-Timestamp": stamp,
        "Wechatpay-Nonce": nonce,
        "Wechatpay-Signature": base64.b64encode(sig).decode(),
    }


def _reply(data, key, serial=_SERIAL):
    raw = json.dumps({"data": data}).encode()
    return httpx.Response(200, headers=_sign(key, raw, serial), content=raw)


def _encrypted(key, content, associated_data="certificate"):
    nonce = os.urandom(6).hex()
    ciphertext = AESGCM(key).encrypt(nonce.encode(), content, associated_data.encode())
    return {
        "nonce": nonce,
        "algorithm": "AEAD_AES_256_GCM",
        "ciphertext": base64.b64encode(ciphertext).decode(),
        **({"associated_data": associated_data} if associated_data else {}),
    }


def _certificate(key, serial=0xABCDEF, start=-1, end=2):
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Synthetic platform")])
    now = datetime.now(timezone.utc)
    certificate = (
        x509.CertificateBuilder()
        .issuer_name(name)
        .subject_name(name)
        .serial_number(serial)
        .public_key(key.public_key())
        .not_valid_before(now + timedelta(days=start))
        .not_valid_after(now + timedelta(days=end))
        .sign(key, hashes.SHA256())
    )
    return certificate.public_bytes(serialization.Encoding.PEM)


def _entry(key, cert, serial="ABCDEF"):
    return {
        "serial_no": serial,
        "effective_time": (
            datetime.now(timezone.utc) - timedelta(hours=12)
        ).isoformat(),
        "expire_time": (datetime.now(timezone.utc) + timedelta(hours=3)).isoformat(),
        "encrypt_certificate": _encrypted(key, cert),
    }


def test_explicit_rotation(config, keys, api_key):
    pem = _certificate(keys[2])
    item = _entry(api_key, pem)
    serial = item["serial_no"]
    data = [item]
    responses = iter([_reply(data, keys[1]), _reply(data, keys[2], serial)])

    def handler(request):
        assert request.url.raw_path == b"/v3/certificates"
        return next(responses)

    with Client(
        credentials=V3Credentials(**config), transport=httpx.MockTransport(handler)
    ) as client:
        response = PlatformAPI(client).list_certificates()
        with pytest.raises(ConfigurationError):
            decrypt_platform_certificates(response, b"short")
        with pytest.raises(ResponseError):
            decrypt_platform_certificates(response, os.urandom(32))
        with pytest.raises(ResponseError):
            decrypt_platform_certificates(
                PlatformCertificates.model_validate({"data": data}), api_key
            )
        with pytest.raises(ResponseError):
            decrypt_platform_certificates(response.model_copy(), api_key)
        platform_keys = decrypt_platform_certificates(response, api_key)
        assert platform_keys == {serial: pem}
        response.data[0].serial_no = "0012"
        with pytest.raises(ResponseError):
            decrypt_platform_certificates(response, api_key)
        with pytest.raises(SignatureError):
            PlatformAPI(client).list_certificates()

    async def rotate():
        options = dict(config, platform_keys=platform_keys)
        transport = httpx.MockTransport(lambda request: _reply(data, keys[2], serial))
        async with PartnerClient(
            credentials=V3Credentials(**options), async_transport=transport
        ) as client:
            result = await AsyncPartnerPlatformAPI(client).list_certificates()
            assert decrypt_platform_certificates(result, api_key) == platform_keys

    asyncio.run(rotate())


@pytest.mark.parametrize(
    "change", ["duplicate", "empty", "nonce", "dates", "encoding", "digest"]
)
def test_reject_invalid_metadata(config, keys, api_key, change):
    entry = _entry(api_key, _certificate(keys[2]))
    rows = [entry]
    if change == "duplicate":
        rows.append(dict(entry, serial_no="0ABCDEF"))
    elif change == "empty":
        rows = []
    elif change == "nonce":
        entry["encrypt_certificate"]["nonce"] = "short"
    elif change == "dates":
        entry["expire_time"] = entry["effective_time"]
    elif change == "encoding":
        entry["encrypt_certificate"]["ciphertext"] = "invalid#base64"
    elif change == "digest":
        entry["encrypt_certificate"]["algorithm"] = "unknown"
    transport = httpx.MockTransport(lambda request: _reply(rows, keys[1]))
    with (
        Client(credentials=V3Credentials(**config), transport=transport) as client,
        pytest.raises(ResponseError),
    ):
        PlatformAPI(client).list_certificates()


@pytest.mark.parametrize(
    "change",
    [
        "old",
        "future",
        "serial",
        "tag",
        "inactive",
        "retired",
        "bundle",
        "wrong_key_type",
    ],
)
def test_reject_invalid_certificates(config, keys, api_key, change):
    pem = _certificate(keys[2])
    entry = _entry(api_key, pem)
    if change == "old":
        entry["encrypt_certificate"] = _encrypted(
            api_key, _certificate(keys[2], start=-3, end=-1)
        )
    elif change == "future":
        entry["encrypt_certificate"] = _encrypted(
            api_key, _certificate(keys[2], start=1)
        )
    elif change == "serial":
        entry["serial_no"] = "FEDC"
    elif change == "tag":
        envelope = entry["encrypt_certificate"]
        raw = base64.b64decode(envelope["ciphertext"])
        envelope["ciphertext"] = base64.b64encode(
            raw[:-1] + bytes([raw[-1] ^ 1])
        ).decode()
    elif change == "inactive":
        entry["effective_time"] = (
            datetime.now(timezone.utc) + timedelta(hours=1)
        ).isoformat()
    elif change == "retired":
        entry["expire_time"] = (
            datetime.now(timezone.utc) - timedelta(hours=1)
        ).isoformat()
    elif change == "bundle":
        entry["encrypt_certificate"] = _encrypted(api_key, pem + pem)
    elif change == "wrong_key_type":
        from cryptography.hazmat.primitives.asymmetric import ec

        entry["encrypt_certificate"] = _encrypted(
            api_key, _certificate(ec.generate_private_key(ec.SECP256R1()))
        )
    first = _entry(api_key, _certificate(keys[2], serial=0x88), "88")
    first["encrypt_certificate"] = _encrypted(
        api_key, _certificate(keys[2], serial=0x88), ""
    )
    transport = httpx.MockTransport(lambda request: _reply([first, entry], keys[1]))
    with Client(credentials=V3Credentials(**config), transport=transport) as client:
        response = PlatformAPI(client).list_certificates()
        with pytest.raises(ResponseError):
            decrypt_platform_certificates(response, api_key)


@pytest.mark.parametrize("scenario", ["security", "partner_security"])
def test_verified_security_echo(config, keys, api_key, scenario):
    text = "模拟回显"
    plaintext = {"echo_message": "echo"}
    if scenario == "partner_security":
        encrypted = (
            keys[0]
            .public_key()
            .encrypt(
                text.encode(),
                padding.OAEP(
                    mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
                ),
            )
        )
        plaintext["encrypt_echo_message"] = base64.b64encode(encrypted).decode()
    resource = _encrypted(api_key, json.dumps(plaintext).encode(), "")
    raw = json.dumps(
        {
            "id": "test-echo",
            "event_type": "SECURITY_ECHO.SUCCESS",
            "create_time": "2026-01-01T00:00:00Z",
            "summary": "security echo",
            "resource_type": "encrypt-resource",
            "resource": {"original_type": "security", **resource},
        }
    ).encode()
    receiver = Notifications(
        mch_id=_MERCHANT, platform_keys=config["platform_keys"], api_v3_key=api_key
    )
    result = receiver.parse(scenario, _sign(keys[1], raw), raw)
    assert decrypt_security_echo(result.plaintext, _pem(keys[0])) == (
        text if scenario == "partner_security" else None
    )
    with pytest.raises(ResponseError):
        decrypt_security_echo(result.plaintext.model_copy(), _pem(keys[0]))
    if scenario == "partner_security":
        with pytest.raises(ResponseError):
            decrypt_security_echo(result.plaintext, _pem(keys[2]))
    result.plaintext.echo_message = "changed"
    with pytest.raises(ResponseError):
        decrypt_security_echo(result.plaintext, _pem(keys[0]))
