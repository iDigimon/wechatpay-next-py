"""Serialize V3 requests once and authenticate responses before interpretation."""

import hashlib
import json
import re
import secrets
from urllib.parse import quote, urlencode

import httpx
from cryptography.hazmat.primitives import hashes

from .. import __version__
from .._generated.operations import OPERATIONS
from ..exceptions import APIError, ConfigurationError, RequestError, ResponseError
from ..models import parse_response
from .fields import accept, bind_order, protect
from .validation import json_bytes, validate

ORIGIN = "https://api.mch.weixin.qq.com"
_FILES = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "bmp": "image/bmp",
    "pdf": "application/pdf",
}
_VIDEOS = {
    "avi": "video/x-msvideo",
    "wmv": "video/x-ms-wmv",
    "mpeg": "video/mpeg",
    "mp4": "video/mp4",
    "mov": "video/quicktime",
    "mkv": "video/x-matroska",
    "flv": "video/x-flv",
    "f4v": "video/x-f4v",
    "m4v": "video/x-m4v",
    "rmvb": "application/vnd.rn-realmedia-vbr",
}


def _upload(kind, fields):
    filename, raw = fields["filename"], fields["file"]
    name, _, extension = filename.rpartition(".")
    ext = extension.lower()
    types = _VIDEOS if kind == "video" else _FILES
    image = kind in {"marketing", "complaint", "legacyCancellation"}
    if (
        not name.strip()
        or re.search(r'["/\\\x00-\x1f\x7f]', filename)
        or ext not in types
        or (image and ext not in ("jpg", "png", "bmp"))
    ):
        raise RequestError("invalid filename or media type")
    limit = 2 if image or kind == "invoice" else 7.5 if ext == "pdf" else 5
    if not raw or len(raw) > limit * 1024 * 1024:
        raise RequestError("invalid upload size")
    if kind == "invoice":
        if ext != "pdf" or not raw.startswith(b"%PDF-"):
            raise RequestError("expected PDF invoice")
        digest = hashes.Hash(hashes.SM3())
        digest.update(raw)
        meta = {
            "sub_mchid": fields["sub_mchid"],
            "file_type": "PDF",
            "digest_alogrithm": "SM3",
            "digest": digest.finalize().hex(),
        }
    else:
        sha256 = hashlib.sha256(raw).hexdigest()
        meta = (
            {"file_name": filename, "file_digest": sha256}
            if kind == "legacyCancellation"
            else {"filename": filename, "sha256": sha256}
        )
    boundary = "wxpay-" + secrets.token_hex(24)
    meta_bytes = json_bytes(meta)
    body = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="meta"\r\nContent-Type: application/json\r\n\r\n'.encode()
        + meta_bytes
        + f'\r\n--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{filename}"\r\nContent-Type: {types[ext]}\r\n\r\n'.encode()
        + raw
        + f"\r\n--{boundary}--\r\n".encode()
    )
    return body, meta_bytes, f"multipart/form-data; boundary={boundary}"


def _query_value(value):
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, dict):
        return json_bytes(value).decode()
    return str(value)


def snapshot(client, operation: str, fields: dict):
    """Validate once and isolate all retry attempts from caller mutations."""
    client._check_open()
    op = OPERATIONS[operation]
    if not client._allows(op):
        raise RequestError("operation unavailable for this identity")
    params = validate(op["params"], fields)
    if "selector" in op and op["selector"] not in params:
        raise RequestError("incorrect routing identifier")
    bind_order(op, params, client)
    return op, params


def prepare(client, op: dict, params: dict) -> httpx.Request:
    """Encrypt and sign one attempt using the original validated parameters."""
    client._check_open()
    rest = protect(op, params, client._auth.trust)
    query = {}
    if op["params"] == "OpeningApplicationCancelParams":
        if "business_code" not in rest:
            rest["business_code"] = str(rest.pop("applyment_id"))
        elif "applyment_id" in rest:
            query["applyment_id"] = rest.pop("applyment_id")
    extra = {}
    if op.get("idempotencyKey"):
        key = rest.pop("idempotency_key")
        if not re.fullmatch("[A-Za-z0-9_|*-]+", key):
            raise RequestError("invalid idempotency key")
        extra["Idempotency-Key"] = key
    for dest, source in op["inject"].items():
        location, key = dest.split(".")
        value = {"appId": client.app_id, "mchId": client.mch_id}[source]
        if not value:
            raise ConfigurationError("missing app_id")
        if key in rest and rest[key] != value:
            raise RequestError("conflicting credential")
        (query if location == "query" else rest)[key] = value

    def segment(match):
        key = match.group(1)
        if key not in rest:
            raise RequestError("missing path field " + key)
        value = str(rest.pop(key))
        if not value or value in (".", "..") or re.search(r"[/\\\x00-\x1f\x7f]", value):
            raise RequestError("invalid path field " + key)
        return quote(value, safe="-_.!~*'()")

    path = re.sub(r"\{(\w+)\}", segment, op["path"])
    for key in op.get("queryFields", ()):
        query[key] = rest.pop(key)
    if op["method"] == "GET":
        query.update(rest)
        rest = {}
    if op.get("emptyBody") and rest:
        raise RequestError("unexpected request body")
    pairs = [
        (k, _query_value(item))
        for k, v in query.items()
        for item in (v if isinstance(v, list) else [v])
    ]
    encoded = urlencode(pairs, safe="*").replace("~", "%7E")
    target = path + ("?" + encoded if encoded else "")
    body = signed = b""
    if op.get("upload"):
        body, signed, extra["Content-Type"] = _upload(op["upload"], rest)
    elif op["method"] != "GET" and not op.get("emptyBody"):
        body = signed = json_bytes(rest)
        extra["Content-Type"] = "application/json"
    headers = {
        "Accept": "*/*" if op["verify"] == "imageStream" else "application/json",
        "User-Agent": f"wechatpay-next/{__version__}",
        "Accept-Encoding": "identity",
        **extra,
        **client._auth.authorize(op["method"], target, signed),
    }
    request = httpx.Request(
        op["method"], ORIGIN + target, headers=headers, content=body
    )
    if request.url.raw_path != target.encode("ascii"):
        raise RequestError("HTTP target was normalized after signing")
    return request


def _strict_dict(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def _invalid_number(_):
    raise ValueError


def _image(raw, headers):
    types = {
        b"\x89PNG\r\n\x1a\n": "image/png",
        b"\xff\xd8\xff": "image/jpeg",
        b"BM": "image/bmp",
        b"GIF87a": "image/gif",
        b"GIF89a": "image/gif",
    }
    kind = next((v for k, v in types.items() if raw.startswith(k)), None)
    if raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
        kind = "image/webp"
    declared = headers.get("content-type", "").partition(";")[0].lower().strip()
    if (
        not kind
        or "content-range" in headers
        or declared.replace("image/jpg", "image/jpeg")
        not in ("", "application/octet-stream", kind)
    ):
        raise ResponseError("invalid complaint image")
    return raw


def decode(client, op, params, response, raw):
    """Authenticate the original bytes and check the declared success contract."""
    status = response.status_code
    headers = response.headers
    if "content-length" in headers and int(headers["content-length"]) != len(raw):
        raise ResponseError("incomplete response body")
    request_id = headers.get("request-id", "")
    if not re.fullmatch(r"[\w.-]{1,128}", request_id, flags=re.ASCII):
        request_id = ""
    if 300 <= status < 400:
        raise APIError(status, "REDIRECT", request_id)
    signed = any(k.lower().startswith("wechatpay-") for k in headers)
    if not signed and not response.is_success:
        raise APIError(status, "HTTP_ERROR", request_id)
    if signed or status != 200 or op["verify"] not in ("imageStream", "favorFlow"):
        client._auth.trust.verify(headers, raw)
    if status == 200 and op["verify"] == "imageStream":
        return _image(raw, headers)
    try:
        data = (
            json.loads(
                raw.decode(),
                object_pairs_hook=_strict_dict,
                parse_constant=_invalid_number,
            )
            if raw
            else None
        )
    except (ValueError, RecursionError):
        if response.is_success:
            raise ResponseError("invalid JSON response") from None
        data = None
    if status != op["status"]:
        code = (
            data.get("code")
            if isinstance(data, dict) and not response.is_success
            else None
        )
        if not isinstance(code, str) or not re.fullmatch("[A-Z][A-Z0-9_]{0,63}", code):
            code = "HTTP_ERROR"
        raise APIError(status, code, request_id)
    if op["result"] == "void":
        if raw:
            raise ResponseError("expected an empty response")
        return None
    if not isinstance(data, dict):
        raise ResponseError("expected a JSON object")
    model = parse_response(op["result"], data)
    if (
        "code" in data
        and "message" in data
        and not set(type(model).model_fields).intersection(data)
    ):
        raise ResponseError("error payload with success status")
    checked = accept(op, data, params, client)
    if checked is not data:
        model = parse_response(op["result"], checked)
    if op["result"] == "PlatformCertificates":
        from ..security import _register_certificates

        _register_certificates(model)
    if op["id"] in ("v3.medical.orders.create", "v3.partner.medical.orders.create"):
        client.frontend._register_medical(model, params)
    client._download._register(op, model, params, headers.get("Wechatpay-Timestamp"))
    return model


def body_limit(op, response):
    """Reject compressed or oversized bodies before reading untrusted data."""
    limit = (10 if op["verify"] == "imageStream" else 2) * 1024 * 1024
    length = response.headers.get("content-length", "0")
    if (
        not re.fullmatch("[0-9]{1,16}", length)
        or int(length) > limit
        or response.headers.get("content-encoding", "identity").lower() != "identity"
    ):
        raise ResponseError("invalid response length or encoding")
    return limit
