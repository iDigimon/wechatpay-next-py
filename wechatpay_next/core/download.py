"""Download files bound to this client's V3 responses, with bounded and verified output."""

import asyncio
import base64
import gzip
import io
import os
import re
import tempfile
import time
import weakref
import zlib
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass
from pathlib import Path
from threading import RLock
from typing import (
    Any,
    BinaryIO,
    Iterator,
    Literal,
    Optional,
    Protocol,
    Union,
    cast,
)
from urllib.parse import parse_qs, unquote, urlencode

import httpx
from cryptography.exceptions import InvalidTag, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from pydantic import BaseModel
from typing_extensions import TypedDict, Unpack

from ..exceptions import (
    APIError,
    ConfigurationError,
    RequestError,
    ResponseError,
    TransportError,
    WeChatPayError,
)
from .crypto import Authentication
from .pools import Pools


class _Owner(Protocol):
    """Minimal identity, lifecycle and connection required by a download."""

    _auth: Authentication

    @property
    def mch_id(self) -> str:
        """Return the signing merchant ID."""
        ...

    @property
    def _pools(self) -> Pools: ...

    def _check_open(self) -> None: ...


_ORIGIN = "https://api.mch.weixin.qq.com"
_INVOICE = "https://pay.wechatpay.cn/invoicing/fapiao/fapiao-file?token="
_BILLS = ("/v3/billdownload/file", "/v3/bill/downloadurl")
_PATHS = {
    "bill": _BILLS,
    "ecommerce_bill": _BILLS,
    "favor_flow": _BILLS,
    "receipt": (
        "/v3/transferbilldownload/file",
        "/v3/transferdownload/signfile",
        "/v3/transferdownload/elecvoucherfile",
    ),
    "batch_receipt": ("/v3/transferdownload/signfile", "/v3/billdownload/file"),
}
# Authorize only the operations that issue a supported file. Multiple products
# share both HTTP routes and response classes, including Bill and SubMerchantBill.
_DOWNLOAD_SOURCES = {
    "v3.bills.trade": "bill",
    "v3.bills.fundFlow": "bill",
    "v3.bills.profitSharing": "bill",
    "v3.partner.bills.trade": "bill",
    "v3.partner.bills.fundFlow": "bill",
    "v3.partner.bills.subMerchantFundFlow": "bill",
    "v3.partner.bills.profitSharing": "bill",
    "v3.partner.ecommerce.bills.trade": "ecommerce_bill",
    "v3.partner.ecommerce.bills.fundFlow": "ecommerce_bill",
    "v3.partner.ecommerce.bills.subMerchantFundFlow": "ecommerce_bill",
    "v3.partner.ecommerce.bills.profitSharing": "ecommerce_bill",
    "v3.partner.ecommerce.bills.withdrawalExceptions": "ecommerce_bill",
    "v3.partner.ecommerce.bills.overseas": "ecommerce_bill",
    "v3.transfers.receipts.getByOutBillNo": "receipt",
    "v3.transfers.receipts.getByTransferBillNo": "receipt",
    "v3.transferBatches.receipts.apply": "batch_receipt",
    "v3.transferBatches.receipts.get": "batch_receipt",
    "v3.transferBatches.receipts.applyDetail": "batch_receipt",
    "v3.transferBatches.receipts.getDetail": "batch_receipt",
    "v3.marketing.favor.flows.use": "favor_flow",
    "v3.marketing.favor.flows.refund": "favor_flow",
    "v3.partner.marketing.favor.flows.use": "favor_flow",
    "v3.partner.marketing.favor.flows.refund": "favor_flow",
    "v3.partner.invoice.files.get": "invoice",
}
_CHUNK = 128 * 1024
_MEMORY_LIMIT = 64 * 1024**2
_FILE_LIMIT = 64 * 1024**3
_DIGESTS = {"SHA1": hashes.SHA1, "SHA256": hashes.SHA256, "SM3": hashes.SM3}
_Path = Union[str, os.PathLike[str]]


class DownloadLimits(TypedDict, total=False):
    """Limits across all parts of one download.

    Attributes:
        max_download_bytes: Cumulative transfer limit in bytes.
        max_output_bytes: Cumulative output limit after decryption and decompression.
    """

    max_download_bytes: int
    max_output_bytes: int


@dataclass(frozen=True, repr=False)
class _Part:
    url: str
    digest: str
    algorithm: str
    encrypted_key: str = ""
    nonce: str = ""


@dataclass(frozen=True, repr=False)
class _Grant:
    source: weakref.ReferenceType
    snapshot: dict
    kind: str
    expires: int
    compressed: bool
    cipher: str
    sub_mchid: str
    files: tuple[_Part, ...]


def _text(value: Any, limit: int) -> bool:
    return (
        isinstance(value, str)
        and 0 < len(value) <= limit
        and value.strip() == value
        and re.search(r"[\x00-\x1f\x7f-\x9f\ud800-\udfff]", value) is None
    )


def _url(value: str) -> None:
    # Reject any normalization before passing an unmodified query to the signer.
    if (
        not re.fullmatch("[!-~]+", value)
        or re.search(r"[#\\]|%(?![0-9a-fA-F]{2})", value)
        or str(httpx.URL(value)) != value
    ):
        raise ResponseError("invalid download URL")


def _part(kind: str, data: dict, encrypted: bool) -> _Part:
    url = data["url" if kind == "favor_flow" else "download_url"]
    _url(url)
    path, _, query = url.partition("?")
    tokens = parse_qs(query, keep_blank_values=True, errors="strict").get("token", [])
    if (
        path not in {_ORIGIN + p for p in _PATHS[kind]}
        or len(tokens) != 1
        or not _text(tokens[0], 3000)
    ):
        raise ResponseError("invalid download target")
    algorithm = data["hash_type"].upper()
    digest = data["hash_value"].lower()
    if (
        algorithm not in _DIGESTS
        or kind not in ("receipt", "batch_receipt")
        and algorithm != "SHA1"
        or not re.fullmatch(r"[a-f0-9]+", digest)
        or len(digest) != _DIGESTS[algorithm].digest_size * 2
    ):
        raise ResponseError("invalid download digest")
    if encrypted:
        key, nonce = data["encrypt_key"], data["nonce"]
        if len(base64.b64decode(key, validate=True)) != 256 or not re.fullmatch(
            "[!-~]{12,16}", nonce
        ):
            raise ResponseError("invalid encrypted bill metadata")
        return _Part(url, digest, algorithm, key, nonce)
    return _Part(url, digest, algorithm)


def _invoice_metadata(data: dict, params: dict, mch_id: str) -> None:
    ids: set[str] = set()
    tokens: set[str] = set()
    entries = data.get("fapiao_download_info_list", [])
    for item in [data, *entries]:
        for key, expected in (
            ("mchid", mch_id),
            ("sp_mchid", mch_id),
            ("sub_mchid", params["sub_mchid"]),
            ("fapiao_apply_id", params["fapiao_apply_id"]),
        ):
            if item.get(key, expected) != expected:
                raise ResponseError("invoice download identity mismatch")
        if (
            params.get("fapiao_id")
            and item.get("fapiao_id", params["fapiao_id"]) != params["fapiao_id"]
        ):
            raise ResponseError("invoice id mismatch")
    for item in entries:
        file_id = item.get("fapiao_id")
        if file_id is not None:
            if not _text(file_id, 32) or file_id in ids:
                raise ResponseError("invalid invoice id")
            ids.add(file_id)
        if "download_url" not in item:
            continue
        url = item["download_url"]
        _url(url)
        token = unquote(url[len(_INVOICE) :], errors="strict")
        if (
            not url.startswith(_INVOICE)
            or not file_id
            or item.get("status") not in ("ISSUED", "REVERSED")
            or re.search("[&;]", url)
            or not _text(token, 512)
            or token in tokens
        ):
            raise ResponseError("invalid invoice download information")
        tokens.add(token)


def _invoice_file(
    grant: _Grant,
    mch_id: str,
    fapiao_id: str,
    openid: str,
    invoice_no: str,
    invoice_code: Optional[str],
    file_format: Optional[str],
) -> _Part:
    if (
        not _text(fapiao_id, 32)
        or not _text(openid, 32)
        or not _text(invoice_no, 20)
        or invoice_code is not None
        and not _text(invoice_code, 12)
        or file_format not in ("PDF", "XML", "OFD", None)
    ):
        raise RequestError("invalid invoice download parameters")
    for entry in grant.snapshot.get("fapiao_download_info_list", []):
        if (
            entry.get("fapiao_id") == fapiao_id
            and entry.get("status") == "ISSUED"
            and entry.get("download_url")
        ):
            query = {"mchid": mch_id, "sub_mchid": grant.sub_mchid, "openid": openid}
            if invoice_code:
                query["invoice_code"] = invoice_code
            query.update(invoice_no=invoice_no, fapiao_id=fapiao_id)
            if file_format:
                query["file_format"] = file_format
            return _Part(entry["download_url"] + "&" + urlencode(query), "", "SM3")
    raise RequestError("expected an issued invoice with an available download URL")


def _bill_parts(data: dict, kind: str, algorithm: str) -> tuple[_Part, ...]:
    entries = data.get("download_bill_list", [])
    count = len(entries)
    if (
        algorithm not in ("AEAD_AES_256_GCM", "SM4_GCM")
        or data["download_bill_count"] != count
        or {item["bill_sequence"] for item in entries} != set(range(1, count + 1))
        or len({item["download_url"] for item in entries}) != count
    ):
        raise ResponseError("invalid encrypted bill parts")
    return tuple(
        _part(kind, item, True)
        for item in sorted(entries, key=lambda item: item["bill_sequence"])
    )


def _decrypt(
    auth: Authentication, part: _Part, cipher: str, raw: BinaryIO, out: BinaryIO
) -> None:
    """Authenticate the final GCM tag before exposing plaintext to gzip."""
    key = auth.signer.decrypt_bytes(part.encrypted_key)
    if cipher == "AEAD_AES_256_GCM":
        algorithm = algorithms.AES256(key)
    elif cipher == "SM4_GCM":
        algorithm = algorithms.SM4(key)
    else:
        raise ResponseError("unsupported bill cipher")
    if raw.seek(0, os.SEEK_END) <= 16:
        raise ResponseError("truncated encrypted bill")
    length = raw.seek(-16, os.SEEK_END)
    decryptor = Cipher(
        algorithm, modes.GCM(part.nonce.encode(), raw.read(16))
    ).decryptor()
    raw.seek(0)
    while length:
        chunk = raw.read(min(length, _CHUNK))
        if not chunk:
            raise ResponseError("truncated encrypted bill")
        out.write(decryptor.update(chunk))
        length -= len(chunk)
    out.write(decryptor.finalize())
    out.seek(0)


def _spool(stack: ExitStack) -> BinaryIO:
    return cast(
        BinaryIO, stack.enter_context(tempfile.SpooledTemporaryFile(max_size=1024**2))
    )


class _Job:
    """Keep unverified output private until every part has passed its checks."""

    def __init__(
        self,
        auth: Authentication,
        grant: _Grant,
        target: BinaryIO,
        limits: DownloadLimits,
        default: int,
    ):
        self.auth = auth
        self.grant = grant
        self.target = target
        if limits.keys() - {"max_download_bytes", "max_output_bytes"}:
            raise RequestError("unexpected download option")
        self.download_left = limits.get("max_download_bytes", default)
        self.output_left = limits.get("max_output_bytes", default)
        for limit in (self.download_left, self.output_left):
            if type(limit) is not int or limit < 1:
                raise RequestError("download limits must be positive byte counts")

    def request(self, part: _Part) -> httpx.Request:
        if time.time() >= self.grant.expires:
            raise RequestError("expired download URL")
        request = httpx.Request(
            "GET",
            part.url,
            headers={
                "Accept": "application/octet-stream",
                "Accept-Encoding": "identity",
            },
        )
        if self.grant.kind != "invoice":
            target = part.url[len(_ORIGIN) :]
            if request.url.raw_path != target.encode("ascii"):
                raise ResponseError("download URL changed before signing")
            headers = self.auth.authorize("GET", target, b"")
            request.headers["Authorization"] = headers["Authorization"]
        return request

    def check(self, response: httpx.Response, part: _Part) -> None:
        if response.status_code != 200:
            raise APIError(response.status_code, "DOWNLOAD_ERROR")
        length = response.headers.get("content-length")
        if (
            response.history
            or str(response.url) != part.url
            or response.headers.get("content-encoding", "identity").lower()
            != "identity"
            or length is not None
            and (
                not re.fullmatch("[0-9]{1,20}", length)
                or int(length) > self.download_left
            )
        ):
            raise ResponseError("unexpected download response")

    def receive(self, raw: BinaryIO, chunk: bytes) -> None:
        self.download_left -= len(chunk)
        if self.download_left < 0:
            raise ResponseError("download limit exceeded")
        raw.write(chunk)

    def verify(self, part: _Part, raw: BinaryIO, headers: httpx.Headers) -> None:
        size = raw.tell()
        if not size or int(headers.get("content-length", str(size))) != size:
            raise ResponseError("empty or truncated download")
        raw.seek(0)
        if any(
            key in headers
            for key in (
                "wechatpay-serial",
                "wechatpay-signature",
                "wechatpay-nonce",
                "wechatpay-timestamp",
                "wechatpay-signature-type",
            )
        ):
            if size > _MEMORY_LIMIT:
                raise ResponseError(
                    "unexpected signed download exceeds verification limit"
                )
            self.auth.trust.verify(headers, raw.read())
            raw.seek(0)
        digest = part.digest
        if self.grant.kind == "invoice":
            digest = headers.get("sm3-digest", "").lower()
            content_type = headers.get("content-type", "")
            if not re.fullmatch(
                "application/octet-stream(?:\\s*;[^,]*)?", content_type, re.I
            ) or not re.fullmatch("[0-9a-f]{64}", digest):
                raise ResponseError("invalid invoice response headers")
        with ExitStack() as stack:
            stream: Any = raw
            if self.grant.cipher:
                stream = _spool(stack)
                _decrypt(self.auth, part, self.grant.cipher, raw, stream)
            if self.grant.compressed:
                stream = stack.enter_context(gzip.GzipFile(fileobj=stream, mode="rb"))
            verifier = hashes.Hash(_DIGESTS[part.algorithm]())
            start = self.target.tell()
            while True:
                chunk = stream.read(min(self.output_left + 1, _CHUNK))
                if not chunk:
                    break
                self.output_left -= len(chunk)
                if self.output_left < 0:
                    raise ResponseError("output limit exceeded")
                verifier.update(chunk)
                self.target.write(chunk)
            if self.target.tell() == start or verifier.finalize().hex() != digest:
                raise ResponseError("download integrity check failed")


class _Manager:
    """Keep each authenticated response associated with its originating client."""

    def __init__(self, client: _Owner, *, share: Optional["_Manager"] = None):
        """Share grants and their lock only between managers of the same client."""
        if share is not None and share._client is not client:
            raise ConfigurationError("cannot share downloads between clients")
        self._client = client
        self._grants: dict[int, _Grant] = {} if share is None else share._grants
        self._lock = RLock() if share is None else share._lock

    def _register(
        self, op: dict, result: Any, params: dict, timestamp: Optional[str]
    ) -> None:
        kind = _DOWNLOAD_SOURCES.get(op["id"])
        if kind is None:
            return
        data = result.model_dump(by_alias=True, exclude_none=True)
        cipher = ""
        files: tuple[_Part, ...] = ()
        try:
            if kind == "invoice":
                _invoice_metadata(data, params, self._client.mch_id)
            elif op["result"] == "SubMerchantBill":
                cipher = params["algorithm"]
                files = _bill_parts(data, kind, cipher)
            else:
                if kind in ("receipt", "batch_receipt"):
                    status = data.get(
                        "state" if kind == "receipt" else "signature_status"
                    )
                    if status != "FINISHED":
                        if not any(
                            key in data
                            for key in ("download_url", "hash_type", "hash_value")
                        ):
                            return
                        if kind != "batch_receipt" or status != "ACCEPTED":
                            raise ResponseError("unexpected receipt metadata")
                        _part(kind, data, False)
                        return
                files = (_part(kind, data, False),)
            now = int(time.time())
            ttl = op.get("downloadTTL", 30 if kind == "invoice" else 300)
            expires = min(now, int(timestamp) if timestamp is not None else now) + ttl
        except (KeyError, ValueError, TypeError, httpx.InvalidURL):
            raise ResponseError("invalid file metadata") from None

        key = id(result)

        def discard(ref: weakref.ReferenceType) -> None:
            with self._lock:
                current = self._grants.get(key)
                if current is not None and current.source is ref:
                    del self._grants[key]

        grant = _Grant(
            weakref.ref(result, discard),
            data,
            kind,
            expires,
            params.get("tar_type") == "GZIP",
            cipher,
            params.get("sub_mchid", ""),
            files,
        )
        with self._lock:
            self._grants[key] = grant

    def _get(self, result: BaseModel, kind: Optional[str]) -> _Grant:
        self._client._check_open()
        with self._lock:
            grant = self._grants.get(id(result))
        if (
            grant is None
            or grant.source() is not result
            or (kind is not None and kind != grant.kind)
            or (kind is None and grant.kind == "invoice")
            or time.time() >= grant.expires
            or grant.snapshot
            != result.model_dump(by_alias=True, exclude_none=True, warnings=False)
        ):
            raise RequestError(
                "expected an unchanged, unexpired result from this client"
            )
        if grant.kind != "invoice" and not grant.files:
            raise RequestError("no bill parts available")
        return grant

    @contextmanager
    def _job(
        self, grant: _Grant, limits: DownloadLimits, path: Optional[_Path]
    ) -> Iterator[_Job]:
        try:
            with ExitStack() as stack:
                target: Any
                temporary = None
                destination = None
                if path is None:
                    target = io.BytesIO()
                else:
                    destination = Path(path).absolute()
                    if not destination.name or destination.exists():
                        raise RequestError("download destination exists or is invalid")
                    directory = stack.enter_context(
                        tempfile.TemporaryDirectory(
                            prefix=".wechatpay-", dir=destination.parent
                        )
                    )
                    temporary = Path(directory) / "output"
                    target = stack.enter_context(
                        open(
                            temporary,
                            "xb",
                            opener=lambda name, flags: os.open(name, flags, 0o600),
                        )
                    )
                job = _Job(
                    self._client._auth,
                    grant,
                    target,
                    limits,
                    _MEMORY_LIMIT if path is None else _FILE_LIMIT,
                )
                yield job
                if temporary is not None and destination is not None:
                    target.close()
                    os.link(temporary, destination)
        except httpx.HTTPError:
            raise TransportError("download transport failure") from None
        except UnsupportedAlgorithm:
            raise ConfigurationError(
                "download algorithm unsupported by crypto backend"
            ) from None
        except (ValueError, InvalidTag, EOFError, gzip.BadGzipFile, zlib.error):
            raise ResponseError("invalid encrypted or compressed download") from None
        except OSError:
            raise WeChatPayError(
                "cannot save download without overwriting existing files"
            ) from None


class DownloadManager(_Manager):
    """Synchronously download files authorized by this client's verified responses."""

    def _run(
        self,
        grant: _Grant,
        files: tuple[_Part, ...],
        limits: DownloadLimits,
        path: Optional[_Path] = None,
    ) -> Union[bytes, int]:
        with self._job(grant, limits, path) as job:
            for part in files:
                with ExitStack() as stack:
                    raw = _spool(stack)
                    response = self._client._pools.sync().send(
                        job.request(part),
                        stream=True,
                        auth=None,
                        follow_redirects=False,
                    )
                    stack.callback(response.close)
                    job.check(response, part)
                    for chunk in response.iter_bytes(_CHUNK):
                        job.receive(raw, chunk)
                    job.verify(part, raw, response.headers)
            return (
                job.target.tell()
                if path is not None
                else cast(io.BytesIO, job.target).getvalue()
            )

    def bill(self, result: BaseModel, **limits: Unpack[DownloadLimits]) -> bytes:
        """下载交易、资金或分账账单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "bill")
        return cast(bytes, self._run(grant, grant.files, limits))

    def ecommerce_bill(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载平台收付通账单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "ecommerce_bill")
        return cast(bytes, self._run(grant, grant.files, limits))

    def receipt(self, result: BaseModel, **limits: Unpack[DownloadLimits]) -> bytes:
        """下载已完成的商家转账电子回单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "receipt")
        return cast(bytes, self._run(grant, grant.files, limits))

    def batch_receipt(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载已完成的存量转账批次或明细电子回单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "batch_receipt")
        return cast(bytes, self._run(grant, grant.files, limits))

    def favor_flow(self, result: BaseModel, **limits: Unpack[DownloadLimits]) -> bytes:
        """下载代金券核销或退款明细.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "favor_flow")
        return cast(bytes, self._run(grant, grant.files, limits))

    def invoice(
        self,
        result: BaseModel,
        *,
        fapiao_id: str,
        openid: str,
        invoice_no: str,
        invoice_code: Optional[str] = None,
        file_format: Optional[Literal["PDF", "XML", "OFD"]] = None,
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """根据普通服务商查询的下载信息获取已开具的发票.

        Args:
            result: 本客户端取得的发票下载信息。
            fapiao_id: 列表中唯一的商户发票单号。
            openid: 原始查单返回的 card_openid。
            invoice_no: 蓝字发票号码，保留前导零。
            invoice_code: 蓝字发票代码，数电发票可省略。
            file_format: 文件格式，平台默认为 PDF。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已通过 SM3 摘要校验的发票文件。

        Raises:
            RequestError: 文件未开具、链接过期或参数无效。
            WeChatPayError: 传输或文件校验失败。
        """
        grant = self._get(result, "invoice")
        part = _invoice_file(
            grant,
            self._client.mch_id,
            fapiao_id,
            openid,
            invoice_no,
            invoice_code,
            file_format,
        )
        return cast(bytes, self._run(grant, (part,), limits))

    def to_file(
        self, result: BaseModel, path: _Path, **limits: Unpack[DownloadLimits]
    ) -> int:
        """将账单、回单或代金券明细校验后原子写入新文件.

        Args:
            result: 本客户端取得的账单、回单或明细下载信息。
            path: 尚不存在的目标文件路径，父目录须支持硬链接。
            **limits: DownloadLimits 传输与输出上限，默认各 64 GiB。

        Returns:
            校验后写入的文件字节数。

        Raises:
            RequestError: 凭据、选项或目标路径无效。
            WeChatPayError: 传输、文件校验或写入失败。
        """
        return self._to_file(None, result, path, **limits)

    def _to_file(
        self,
        kind: Optional[str],
        result: BaseModel,
        path: _Path,
        **limits: Unpack[DownloadLimits],
    ) -> int:
        if not isinstance(path, (str, os.PathLike)):
            raise RequestError("invalid download path")
        grant = self._get(result, kind)
        return cast(int, self._run(grant, grant.files, limits, path))


async def _in_thread(function: Any, *args: Any) -> None:
    """Finish pending file I/O before cancellation closes the private file."""
    worker = asyncio.create_task(asyncio.to_thread(function, *args))
    try:
        await asyncio.shield(worker)
    except asyncio.CancelledError:
        await worker
        raise


class AsyncDownloadManager(_Manager):
    """Asynchronously download files authorized by this client's verified responses."""

    async def _run(
        self,
        grant: _Grant,
        files: tuple[_Part, ...],
        limits: DownloadLimits,
        path: Optional[_Path] = None,
    ) -> Union[bytes, int]:
        with self._job(grant, limits, path) as job:
            for part in files:
                with ExitStack() as stack:
                    raw = _spool(stack)
                    response = await self._client._pools.asynchronous().send(
                        job.request(part),
                        stream=True,
                        auth=None,
                        follow_redirects=False,
                    )
                    try:
                        job.check(response, part)
                        async for chunk in response.aiter_bytes(_CHUNK):
                            await _in_thread(job.receive, raw, chunk)
                        await _in_thread(job.verify, part, raw, response.headers)
                    finally:
                        await response.aclose()
            return (
                job.target.tell()
                if path is not None
                else cast(io.BytesIO, job.target).getvalue()
            )

    async def bill(self, result: BaseModel, **limits: Unpack[DownloadLimits]) -> bytes:
        """下载交易、资金或分账账单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "bill")
        return cast(bytes, await self._run(grant, grant.files, limits))

    async def ecommerce_bill(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载平台收付通账单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "ecommerce_bill")
        return cast(bytes, await self._run(grant, grant.files, limits))

    async def receipt(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载已完成的商家转账电子回单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "receipt")
        return cast(bytes, await self._run(grant, grant.files, limits))

    async def batch_receipt(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载已完成的存量转账批次或明细电子回单.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "batch_receipt")
        return cast(bytes, await self._run(grant, grant.files, limits))

    async def favor_flow(
        self, result: BaseModel, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载代金券核销或退款明细.

        Args:
            result: 本客户端返回的原始应答模型。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已校验的文件字节。

        Raises:
            RequestError: 类型、来源、有效期或选项无效。
            WeChatPayError: 传输、解密或完整性检查失败。
        """
        grant = self._get(result, "favor_flow")
        return cast(bytes, await self._run(grant, grant.files, limits))

    async def invoice(
        self,
        result: BaseModel,
        *,
        fapiao_id: str,
        openid: str,
        invoice_no: str,
        invoice_code: Optional[str] = None,
        file_format: Optional[Literal["PDF", "XML", "OFD"]] = None,
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """根据普通服务商查询的下载信息获取已开具的发票.

        Args:
            result: 本客户端取得的发票下载信息。
            fapiao_id: 列表中唯一的商户发票单号。
            openid: 原始查单返回的 card_openid。
            invoice_no: 蓝字发票号码，保留前导零。
            invoice_code: 蓝字发票代码，数电发票可省略。
            file_format: 文件格式，平台默认为 PDF。
            **limits: DownloadLimits 传输与输出上限，默认各 64 MiB。

        Returns:
            已通过 SM3 摘要校验的发票文件。

        Raises:
            RequestError: 文件未开具、链接过期或参数无效。
            WeChatPayError: 传输或文件校验失败。
        """
        grant = self._get(result, "invoice")
        part = _invoice_file(
            grant,
            self._client.mch_id,
            fapiao_id,
            openid,
            invoice_no,
            invoice_code,
            file_format,
        )
        return cast(bytes, await self._run(grant, (part,), limits))

    async def to_file(
        self, result: BaseModel, path: _Path, **limits: Unpack[DownloadLimits]
    ) -> int:
        """将账单、回单或代金券明细校验后原子写入新文件.

        Args:
            result: 本客户端取得的账单、回单或明细下载信息。
            path: 尚不存在的目标文件路径，父目录须支持硬链接。
            **limits: DownloadLimits 传输与输出上限，默认各 64 GiB。

        Returns:
            校验后写入的文件字节数。

        Raises:
            RequestError: 凭据、选项或目标路径无效。
            WeChatPayError: 传输、文件校验或写入失败。
        """
        return await self._to_file(None, result, path, **limits)

    async def _to_file(
        self,
        kind: Optional[str],
        result: BaseModel,
        path: _Path,
        **limits: Unpack[DownloadLimits],
    ) -> int:
        if not isinstance(path, (str, os.PathLike)):
            raise RequestError("invalid download path")
        grant = self._get(result, kind)
        return cast(int, await self._run(grant, grant.files, limits, path))
