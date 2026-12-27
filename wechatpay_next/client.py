"""V3 clients with a single identity for both API modes."""

import asyncio
import time
from typing import Any, Optional

import httpx

from .core.download import AsyncDownloadManager, DownloadManager
from .core.pools import Pools
from .core.protocol import body_limit, decode, prepare, snapshot
from .core.session import PartnerType, Session
from .credentials import V3Credentials
from .exceptions import APIError, ResponseError, TransportError


class _V3Client(Session):
    """Share credentials, authorization and retry policy across both modes."""

    def __init__(
        self,
        *,
        credentials: V3Credentials,
        partner_type: Optional[PartnerType] = None,
        timeout: float = 10,
        max_retries: int = 0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        transport: Optional[httpx.BaseTransport] = None,
        async_transport: Optional[httpx.AsyncBaseTransport] = None,
    ) -> None:
        """绑定一个合作伙伴的 V3 身份和连接池.

        Args:
            credentials: 合作伙伴自己的 V3 凭据。
            partner_type: 合作伙伴类别，默认普通服务商。
            timeout: SDK 自建连接池的超时秒数。
            max_retries: 明确允许重试的只读查询最多额外执行次数。
            http_client: 调用方负责关闭的同步 HTTPX 连接池。
            async_http_client: 调用方负责关闭的异步 HTTPX 连接池。
            transport: 同步传输对象，与 http_client 互斥。
            async_transport: 异步传输对象，与 async_http_client 互斥。

        Raises:
            ConfigurationError: 凭据、伙伴类别或连接配置无效。
        """
        self._configure(credentials, partner_type, max_retries)
        self._pools = Pools(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            transport=transport,
            async_transport=async_transport,
        )
        self._download = DownloadManager(self)
        self._adownload = AsyncDownloadManager(self, share=self._download)

    def _send(self, op, params, request):
        try:
            response = self._pools.sync().send(
                request, stream=True, follow_redirects=False, auth=None
            )
            try:
                limit = body_limit(op, response)
                raw = bytearray()
                for chunk in response.iter_bytes():
                    if len(raw) + len(chunk) > limit:
                        raise ResponseError("response too large")
                    raw.extend(chunk)
            finally:
                response.close()
        except (httpx.HTTPError, OSError):
            raise TransportError("V3 transport failure") from None
        return decode(self, op, params, response, bytes(raw))

    def _execute(self, operation: str, fields) -> Any:
        op, params = snapshot(self, operation, fields)
        attempt = 0
        while True:
            request = prepare(self, op, params)
            try:
                return self._send(op, params, request)
            except (TransportError, APIError) as error:
                if not self._can_retry(op, attempt, error):
                    raise
            time.sleep(min(2.0, 0.1 * 2 ** min(attempt, 5)))
            attempt += 1

    async def _asend(self, op, params, request):
        try:
            response = await self._pools.asynchronous().send(
                request, stream=True, follow_redirects=False, auth=None
            )
            try:
                limit = body_limit(op, response)
                raw = bytearray()
                async for chunk in response.aiter_bytes():
                    if len(raw) + len(chunk) > limit:
                        raise ResponseError("response too large")
                    raw.extend(chunk)
            finally:
                await response.aclose()
        except (httpx.HTTPError, OSError):
            raise TransportError("V3 transport failure") from None
        return decode(self, op, params, response, bytes(raw))

    async def _aexecute(self, operation: str, fields) -> Any:
        op, params = snapshot(self, operation, fields)
        attempt = 0
        while True:
            request = prepare(self, op, params)
            try:
                return await self._asend(op, params, request)
            except (TransportError, APIError) as error:
                if not self._can_retry(op, attempt, error):
                    raise
            await asyncio.sleep(min(2.0, 0.1 * 2 ** min(attempt, 5)))
            attempt += 1


class Client(_V3Client):
    """Direct merchant V3 client."""

    _role = "merchant"

    def __init__(
        self,
        *,
        credentials: V3Credentials,
        timeout: float = 10,
        max_retries: int = 0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        transport: Optional[httpx.BaseTransport] = None,
        async_transport: Optional[httpx.AsyncBaseTransport] = None,
    ) -> None:
        """绑定一个普通商户的 V3 身份和连接池.

        Args:
            credentials: 普通商户的 V3 凭据。
            timeout: SDK 自建连接池的超时秒数。
            max_retries: 明确允许重试的只读查询最多额外执行次数。
            http_client: 调用方负责关闭的同步 HTTPX 连接池。
            async_http_client: 调用方负责关闭的异步 HTTPX 连接池。
            transport: 同步传输对象，与 http_client 互斥。
            async_transport: 异步传输对象，与 async_http_client 互斥。

        Raises:
            ConfigurationError: 凭据或连接配置无效。
        """
        super().__init__(
            credentials=credentials,
            timeout=timeout,
            max_retries=max_retries,
            http_client=http_client,
            async_http_client=async_http_client,
            transport=transport,
            async_transport=async_transport,
        )


class PartnerClient(_V3Client):
    """V3 partner client with product-specific identity checks."""

    _role = "partner"
