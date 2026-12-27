"""Lazy, separately owned HTTPX connections for one SDK client."""

import asyncio
import math
import ssl
from contextlib import AsyncExitStack, ExitStack
from threading import Lock
from typing import Optional, Union

import httpx
from typing_extensions import Self

from ..exceptions import ConfigurationError


class Pools:
    """Select a pool by API mode and, for V2, the route's certificate policy."""

    def __init__(
        self,
        *,
        timeout: float,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        transport: Optional[httpx.BaseTransport] = None,
        async_transport: Optional[httpx.AsyncBaseTransport] = None,
        certificate_client: Optional[httpx.Client] = None,
        async_certificate_client: Optional[httpx.AsyncClient] = None,
        certificate_context: Optional[ssl.SSLContext] = None,
    ) -> None:
        """Validate both configurations without opening a connection."""
        if (
            type(timeout) not in (float, int)
            or timeout <= 0
            or not math.isfinite(timeout)
        ):
            raise ConfigurationError("invalid timeout")
        for regular, cert, handler, pool_type, transport_type in (
            (
                http_client,
                certificate_client,
                transport,
                httpx.Client,
                httpx.BaseTransport,
            ),
            (
                async_http_client,
                async_certificate_client,
                async_transport,
                httpx.AsyncClient,
                httpx.AsyncBaseTransport,
            ),
        ):
            if any(
                pool is not None and not isinstance(pool, pool_type)
                for pool in (regular, cert)
            ):
                raise ConfigurationError("incorrect HTTPX client type")
            if handler is not None:
                if not isinstance(handler, transport_type):
                    raise ConfigurationError("incorrect HTTPX transport type")
                if regular is not None:
                    raise ConfigurationError(
                        "cannot combine HTTPX client with transport"
                    )
            if cert is not None and (
                cert is regular or certificate_context is not None
            ):
                raise ConfigurationError("use a separate certificate connection")
        self._timeout = timeout
        self._transport = transport
        self._async_transport = async_transport
        self._certificate = certificate_context
        self._sync = {False: http_client, True: certificate_client}
        self._async = {False: async_http_client, True: async_certificate_client}
        self._owned = ExitStack()
        self._async_owned = AsyncExitStack()
        self._loop: Optional[asyncio.AbstractEventLoop] = None
        self._closed = False
        self._sync_context = False
        self._lock = Lock()

    def check_open(self) -> None:
        """Reject further operations after the SDK session has ended."""
        if self._closed:
            raise ConfigurationError("client has been closed")

    def _verify(self, certificate: bool) -> Union[ssl.SSLContext, bool]:
        if not certificate:
            return True
        if self._certificate is None:
            raise ConfigurationError("A dedicated certificate connection is required")
        return self._certificate

    def sync(self, *, certificate: bool = False) -> httpx.Client:
        """Get or create just the synchronous pool selected for this request."""
        with self._lock:
            self.check_open()
            pool = self._sync[certificate]
            if pool is None:
                pool = httpx.Client(
                    timeout=self._timeout,
                    verify=self._verify(certificate),
                    transport=None if certificate else self._transport,
                    trust_env=False,
                )
                self._owned.callback(pool.close)
                self._sync[certificate] = pool
            if pool.is_closed:
                raise ConfigurationError("HTTPX connection pool has been closed")
            return pool

    def asynchronous(self, *, certificate: bool = False) -> httpx.AsyncClient:
        """Get the asynchronous pool on its owning event loop."""
        with self._lock:
            self.check_open()
            if self._sync_context:
                raise ConfigurationError("use async with for asynchronous requests")
            loop = asyncio.get_running_loop()
            if self._loop is not None and loop is not self._loop:
                raise ConfigurationError(
                    "use the same event loop for asynchronous requests"
                )
            pool = self._async[certificate]
            if pool is None:
                pool = httpx.AsyncClient(
                    timeout=self._timeout,
                    verify=self._verify(certificate),
                    transport=None if certificate else self._async_transport,
                    trust_env=False,
                )
                self._async_owned.push_async_callback(pool.aclose)
                self._async[certificate] = pool
            if pool.is_closed:
                raise ConfigurationError("HTTPX connection pool has been closed")
            self._loop = loop
            return pool

    def _check_sync_only(self) -> None:
        if self._loop is not None:
            raise ConfigurationError(
                "use await client.aclose() after asynchronous requests"
            )

    def enter_sync(self) -> None:
        """Prevent creating asynchronous resources in a synchronous context."""
        with self._lock:
            self.check_open()
            self._check_sync_only()
            self._sync_context = True

    def close(self) -> None:
        """Close a synchronous session, rejecting an incomplete cleanup."""
        with self._lock:
            if self._closed:
                return
            self._check_sync_only()
            self._closed = True
        self._owned.close()

    async def aclose(self) -> None:
        """Close all SDK-owned pools without holding a lock across I/O."""
        with self._lock:
            if self._closed:
                return
            if self._loop is not None and self._loop is not asyncio.get_running_loop():
                raise ConfigurationError("call aclose() on the same event loop")
            self._closed = True
        try:
            await self._async_owned.aclose()
        finally:
            self._owned.close()


class PoolOwner:
    """Common context management for all SDK clients."""

    _pools: Pools

    def _check_open(self) -> None:
        self._pools.check_open()

    def close(self) -> None:
        """结束纯同步会话，仅释放 SDK 创建的连接，可重复调用.

        Raises:
            ConfigurationError: 已使用异步请求，需要改用 await client.aclose()。
        """
        self._pools.close()

    async def aclose(self) -> None:
        """结束会话，释放 SDK 创建的同步及异步连接，可重复调用.

        Raises:
            ConfigurationError: 调用方未使用原异步请求所在的事件循环。
        """
        await self._pools.aclose()

    def __enter__(self) -> Self:
        """Enter a synchronous-only scope."""
        self._pools.enter_sync()
        return self

    def __exit__(self, *exc: object) -> None:
        """Release synchronous connections at scope exit."""
        self.close()

    async def __aenter__(self) -> Self:
        """Enter a scope supporting both kinds of API."""
        self._check_open()
        return self

    async def __aexit__(self, *exc: object) -> None:
        """Release both kinds of connections at scope exit."""
        await self.aclose()
