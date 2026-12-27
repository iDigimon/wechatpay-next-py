"""独立于商户 API 的 SkillHub 开发者签名、预下单与凭证交付."""

import json
import re
import secrets
import time
from threading import Lock
from typing import Any, Literal, Optional
from weakref import WeakKeyDictionary

import httpx

from .._generated.x402 import ROUTE
from ..core.pools import PoolOwner, Pools
from ..exceptions import (
    APIError,
    ConfigurationError,
    RequestError,
    ResponseError,
    TransportError,
)
from ._request import preorder_body
from .credentials import Credentials
from .models import PaymentRequired

_MAX_RESPONSE = 16 * 1024


class X402APIError(APIError):
    """预下单服务通过 HTTPS 返回的业务错误，仅保留状态和错误码."""


class PreorderResult:
    """一次性凭证的引用，序列化时不包含支付码."""

    __slots__ = ("_issuer", "__weakref__")

    def __init__(self, issuer: "_Developer") -> None:
        """关联签发预下单结果的开发者客户端."""
        self._issuer = issuer

    @property
    def payment_code(self) -> str:
        """读取仍在有效期内且未交付的凭证.

        Returns:
            预下单支付码。请勿写入日志或作为支付成功的依据。

        Raises:
            RequestError: 凭证已交付、无效或过期。
        """
        return self._issuer._code(self, consume=False)

    def __reduce__(self) -> Any:
        """阻止序列化客户端和凭证."""
        raise TypeError("x402 预下单结果不可序列化")


def _check_response(response: httpx.Response) -> None:
    length = response.headers.get("content-length")
    if (
        response.status_code != ROUTE["status"]
        and not 400 <= response.status_code < 600
    ):
        raise X402APIError(response.status_code, "HTTP_ERROR")
    if (
        response.history
        or response.url != ROUTE["origin"] + ROUTE["path"]
        or response.headers.get("content-encoding", "identity").lower() != "identity"
        or length is not None
        and (not re.fullmatch("[0-9]{1,12}", length) or int(length) > _MAX_RESPONSE)
    ):
        raise ResponseError("x402 应答来源、长度或编码无效")


def _unique_fields(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def _parse(response: httpx.Response, raw: bytearray) -> str:
    length = response.headers.get("content-length")
    if length is not None and int(length) != len(raw):
        raise ResponseError("x402 应答不完整")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_fields)
    except (ValueError, RecursionError):
        data = None
    status = response.status_code
    if status != ROUTE["status"]:
        code = data.get("code") if isinstance(data, dict) else None
        if not (
            isinstance(data, dict)
            and isinstance(code, str)
            and re.fullmatch("[A-Z][A-Z0-9_]{0,31}", code)
            and (status < 500 or code == "SYSTEM_ERROR")
            and isinstance(data.get("message"), str)
            and 0 < len(data["message"]) <= 256
        ):
            code = "HTTP_ERROR"
        raise X402APIError(status, code)
    if isinstance(data, dict) and set(data) == {"payment_code"}:
        code = data["payment_code"]
        if (
            isinstance(code, str)
            and len(code) <= ROUTE["maxLength"]
            and re.fullmatch("[!-~]+", code)
        ):
            return code
    raise ResponseError("x402 支付凭证无效")


class _Developer(PoolOwner):
    """仅允许向固定的预下单地址发送开发者签名."""

    def __init__(
        self,
        *,
        credentials: Credentials,
        timeout: float = 10.0,
        transport: Optional[httpx.BaseTransport] = None,
        async_transport: Optional[httpx.AsyncBaseTransport] = None,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        """绑定开发者凭据，按需建立同步和异步连接.

        Args:
            credentials: 当前 SkillHub 开发者的 x402 凭据。
            timeout: HTTPX 请求超时秒数。
            transport: 同步传输，与 http_client 互斥。
            async_transport: 异步传输，与 async_http_client 互斥。
            http_client: 由调用方管理的同步 HTTPX 客户端。
            async_http_client: 由调用方管理的异步 HTTPX 客户端。

        Raises:
            ConfigurationError: 凭据、超时或连接配置错误。
        """
        if not isinstance(credentials, Credentials):
            raise ConfigurationError("x402 需要独立的开发者凭据")
        self._pools = Pools(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            transport=transport,
            async_transport=async_transport,
        )
        self._timeout = timeout
        self._credentials = credentials
        self._prefix = (
            f'{ROUTE["auth"]} developer_platform="{ROUTE["developerPlatform"]}",'
            f'developer_id="{credentials.developer_id}",'
            f'pub_key_id="{credentials.pub_key_id}",'
        )
        self._lock = Lock()
        self._pending: WeakKeyDictionary[PreorderResult, tuple[str, int]] = (
            WeakKeyDictionary()
        )

    @property
    def role(self) -> Literal["developer"]:
        """返回 x402 专用的开发者身份."""
        return "developer"

    @property
    def credentials(self) -> Credentials:
        """返回当前客户端绑定的只读开发者凭据."""
        return self._credentials

    def _request(
        self, operation: str, payment_required: PaymentRequired
    ) -> tuple[httpx.Request, int]:
        self._check_open()
        if operation != ROUTE["id"] or self.role != ROUTE["role"]:
            raise RequestError("x402 操作无效")
        timestamp = int(time.time())
        nonce = secrets.token_hex(16)
        body, expires = preorder_body(payment_required, timestamp)
        method, path = ROUTE["method"], ROUTE["path"]
        signed = f"{method}\n{path}\n{timestamp}\n{nonce}\n".encode() + body + b"\n"
        signature = self._credentials._signer.sign(signed)
        authorization = (
            self._prefix
            + f'nonce_str="{nonce}",timestamp="{timestamp}",signature="{signature}"'
        )
        request = httpx.Request(
            method,
            ROUTE["origin"] + path,
            content=body,
            extensions={"timeout": httpx.Timeout(self._timeout).as_dict()},
            headers={
                "Authorization": authorization,
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Accept-Encoding": "identity",
            },
        )
        return request, expires

    def _issue(self, code: str, expires: int) -> PreorderResult:
        if time.time() >= expires:
            raise ResponseError("x402 支付凭证已过期")
        result = PreorderResult(self)
        with self._lock:
            self._pending[result] = (code, expires)
        return result

    def _code(self, result: PreorderResult, consume: bool) -> str:
        if type(result) is PreorderResult:
            with self._lock:
                entry = self._pending.get(result)
                if entry:
                    code, expires = entry
                    valid = time.time() < expires
                    if consume or not valid:
                        del self._pending[result]
                    if valid:
                        return code
        raise RequestError("x402 支付凭证无效、已交付或已过期")

    def _payment_required(
        self,
        result: PreorderResult,
        *,
        status: Literal[402, 200],
        include_body: bool,
    ) -> httpx.Response:
        if (
            type(status) is not int
            or status not in (402, 200)
            or type(include_body) is not bool
        ):
            raise RequestError("x402 交付选项无效")
        header = {ROUTE["header"]: self._code(result, consume=True)}
        return httpx.Response(
            status,
            headers={**header, "Cache-Control": "no-store"},
            json=header if include_body else None,
        )


class Client(_Developer):
    """为同步和异步订单实体共享开发者身份与一次性交付记录."""

    def _execute(
        self, operation: str, payment_required: PaymentRequired
    ) -> PreorderResult:
        request, expires = self._request(operation, payment_required)
        http = self._pools.sync()
        try:
            response = http.send(
                request, stream=True, follow_redirects=False, auth=None
            )
            try:
                _check_response(response)
                raw = bytearray()
                for chunk in response.iter_bytes():
                    if len(raw) + len(chunk) > _MAX_RESPONSE:
                        raise ResponseError("x402 应答超出长度限制")
                    raw.extend(chunk)
            finally:
                response.close()
        except (httpx.HTTPError, OSError):
            raise TransportError("x402 预下单传输失败") from None
        return self._issue(_parse(response, raw), expires)

    async def _aexecute(
        self, operation: str, payment_required: PaymentRequired
    ) -> PreorderResult:
        request, expires = self._request(operation, payment_required)
        http = self._pools.asynchronous()
        try:
            response = await http.send(
                request, stream=True, follow_redirects=False, auth=None
            )
            try:
                _check_response(response)
                raw = bytearray()
                async for chunk in response.aiter_bytes():
                    if len(raw) + len(chunk) > _MAX_RESPONSE:
                        raise ResponseError("x402 应答超出长度限制")
                    raw.extend(chunk)
            finally:
                await response.aclose()
        except (httpx.HTTPError, OSError):
            raise TransportError("x402 预下单传输失败") from None
        return self._issue(_parse(response, raw), expires)
