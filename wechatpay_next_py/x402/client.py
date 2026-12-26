"""独立于商户 API 的 SkillHub 开发者签名、预下单与凭证交付."""

import json
import math
import re
import secrets
import time
from threading import Lock
from typing import Any, Literal, Optional
from weakref import WeakKeyDictionary

import httpx
from typing_extensions import Self

from .._generated.x402 import ROUTE
from ..core.crypto import Signer
from ..exceptions import (
    APIError,
    ConfigurationError,
    RequestError,
    ResponseError,
    TransportError,
)
from .models import PaymentRequired, preorder_body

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


class _Developer:
    """仅允许向固定的预下单地址发送开发者签名."""

    def __init__(
        self,
        developer_id: str,
        pub_key_id: str,
        developer_private_key: bytes,
        timeout: float,
    ) -> None:
        for field in (developer_id, pub_key_id):
            if (
                not isinstance(field, str)
                or not re.fullmatch("[!-~]+", field)
                or re.search(r'[",\\]', field)
            ):
                raise ConfigurationError("x402 开发者或公钥标识无效")
        if (
            type(timeout) not in (int, float)
            or not math.isfinite(timeout)
            or timeout <= 0
        ):
            raise ConfigurationError("x402 超时秒数无效")
        try:
            self._signer = Signer(developer_private_key)
        except ConfigurationError:
            raise ConfigurationError("x402 开发者私钥无效") from None
        self._prefix = (
            f'{ROUTE["auth"]} developer_platform="{ROUTE["developerPlatform"]}",'
            f'developer_id="{developer_id}",pub_key_id="{pub_key_id}",'
        )
        self._lock = Lock()
        self._pending: WeakKeyDictionary[PreorderResult, tuple[str, int]] = (
            WeakKeyDictionary()
        )

    def _request(self, payment_required: PaymentRequired) -> tuple[httpx.Request, int]:
        timestamp = int(time.time())
        nonce = secrets.token_hex(16)
        body, expires = preorder_body(payment_required, timestamp)
        method, path = ROUTE["method"], ROUTE["path"]
        signed = f"{method}\n{path}\n{timestamp}\n{nonce}\n".encode() + body + b"\n"
        signature = self._signer.sign(signed)
        authorization = (
            self._prefix
            + f'nonce_str="{nonce}",timestamp="{timestamp}",signature="{signature}"'
        )
        request = httpx.Request(
            method,
            ROUTE["origin"] + path,
            content=body,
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

    def payment_required(
        self,
        result: PreorderResult,
        *,
        status: Literal[402, 200] = 402,
        include_body: bool = False,
    ) -> httpx.Response:
        """交付本客户端签发的有效凭证，每个结果仅能交付一次.

        Args:
            result: 当前客户端返回的原始预下单结果。
            status: 默认返回 402，网关限制时可使用 200。
            include_body: 同时在 JSON 正文返回同名字段。

        Returns:
            含 WeixinPay-Required 和 Cache-Control 的 HTTPX 响应。

        Raises:
            RequestError: 选项、归属或凭证状态无效。
        """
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
    """绑定单个 SkillHub 开发者的同步客户端."""

    def __init__(
        self,
        *,
        developer_id: str,
        pub_key_id: str,
        developer_private_key: bytes,
        timeout: float = 10.0,
        transport: Optional[httpx.BaseTransport] = None,
    ) -> None:
        """建立独立开发者会话.

        Args:
            developer_id: SkillHub 开发者标识。
            pub_key_id: 开发者公钥标识。
            developer_private_key: 开发者专用 RSA 2048 位 PEM 私钥。
            timeout: HTTPX 超时秒数。
            transport: 可信同步传输，供离线测试注入。

        Raises:
            ConfigurationError: 凭据或超时配置错误。
        """
        super().__init__(developer_id, pub_key_id, developer_private_key, timeout)
        self._http = httpx.Client(transport=transport, timeout=timeout, trust_env=False)

    def __enter__(self) -> Self:
        """进入同步会话."""
        self._http.__enter__()
        return self

    def __exit__(self, *args: Any) -> None:
        """退出同步会话."""
        self.close()

    def close(self) -> None:
        """释放客户端连接."""
        self._http.close()

    def preorder(self, *, payment_required: PaymentRequired) -> PreorderResult:
        """用普通下单已取得的支付信息申请一次性凭证.

        Args:
            payment_required: 包含技能信息、支付类型、模式、截止时间和商品列表。

        Returns:
            有效期内可由原客户端交付一次的预下单结果。

        Raises:
            RequestError: 参数无效或会话已关闭。
            X402APIError: 预下单接口返回错误。
            ResponseError: 应答或凭证无效。
            TransportError: 传输失败，不自动重试。
        """
        if self._http.is_closed:
            raise RequestError("x402 客户端已关闭")
        request, expires = self._request(payment_required)
        try:
            response = self._http.send(request, stream=True, follow_redirects=False)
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


class AsyncClient(_Developer):
    """绑定单个 SkillHub 开发者的异步客户端."""

    def __init__(
        self,
        *,
        developer_id: str,
        pub_key_id: str,
        developer_private_key: bytes,
        timeout: float = 10.0,
        transport: Optional[httpx.AsyncBaseTransport] = None,
    ) -> None:
        """建立独立开发者会话.

        Args:
            developer_id: SkillHub 开发者标识。
            pub_key_id: 开发者公钥标识。
            developer_private_key: 开发者专用 RSA 2048 位 PEM 私钥。
            timeout: HTTPX 超时秒数。
            transport: 可信异步传输，供离线测试注入。

        Raises:
            ConfigurationError: 凭据或超时配置错误。
        """
        super().__init__(developer_id, pub_key_id, developer_private_key, timeout)
        self._http = httpx.AsyncClient(
            transport=transport, timeout=timeout, trust_env=False
        )

    async def __aenter__(self) -> Self:
        """进入异步会话."""
        await self._http.__aenter__()
        return self

    async def __aexit__(self, *args: Any) -> None:
        """退出异步会话."""
        await self.aclose()

    async def aclose(self) -> None:
        """释放客户端连接."""
        await self._http.aclose()

    async def preorder(self, *, payment_required: PaymentRequired) -> PreorderResult:
        """用普通下单已取得的支付信息申请一次性凭证.

        Args:
            payment_required: 包含技能信息、支付类型、模式、截止时间和商品列表。

        Returns:
            有效期内可由原客户端交付一次的预下单结果。

        Raises:
            RequestError: 参数无效或会话已关闭。
            X402APIError: 预下单接口返回错误。
            ResponseError: 应答或凭证无效。
            TransportError: 传输失败，不自动重试。
        """
        if self._http.is_closed:
            raise RequestError("x402 客户端已关闭")
        request, expires = self._request(payment_required)
        try:
            response = await self._http.send(
                request, stream=True, follow_redirects=False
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
