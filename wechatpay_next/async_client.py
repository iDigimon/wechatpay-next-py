"""Asynchronous WeChat Pay V3 clients."""

import asyncio
import math
from typing import Mapping, Optional

import httpx
from typing_extensions import Self

from .aio_api import MerchantResources, PartnerResources
from .core.download import AsyncDownloadManager
from .core.protocol import body_limit, decode, prepare, snapshot
from .core.session import PartnerType, Session
from .exceptions import APIError, ConfigurationError, ResponseError, TransportError


class _AsyncSession(Session[httpx.AsyncClient]):
    """Manage an asynchronous HTTPX connection pool."""

    def __init__(
        self,
        *,
        mch_id: str,
        merchant_serial_no: str,
        merchant_private_key: bytes,
        platform_keys: Mapping[str, bytes],
        app_id: Optional[str] = None,
        active_platform_id: Optional[str] = None,
        partner_type: Optional[PartnerType] = None,
        timeout: float = 10,
        max_retries: int = 0,
        http_client: Optional[httpx.AsyncClient] = None,
        transport: Optional[httpx.AsyncBaseTransport] = None,
    ):
        """Bind one signing merchant and its trusted platform keys.

        Args:
            mch_id: Merchant or partner signing ID.
            merchant_serial_no: Merchant API certificate serial number.
            merchant_private_key: RSA private key in PEM format.
            platform_keys: Mapping of platform public key IDs or certificate serials to PEM bytes.
            app_id: Application ID for operations requiring it.
            active_platform_id: Outgoing encryption key ID when rotating keys.
            partner_type: Partner category, only for partner clients.
            timeout: HTTPX timeout in seconds for SDK-owned sessions.
            max_retries: Extra attempts for explicitly retryable reads.
            http_client: Trusted external client, owned by the caller.
            transport: Transport for a new SDK-owned client.
        """
        if (
            type(timeout) not in (float, int)
            or timeout <= 0
            or not math.isfinite(timeout)
        ):
            raise ConfigurationError("invalid timeout")
        if http_client is not None and not isinstance(http_client, httpx.AsyncClient):
            raise ConfigurationError("incorrect HTTPX client type")
        if http_client is not None and transport is not None:
            raise ConfigurationError("cannot combine http_client with transport")
        self._configure(
            mch_id,
            app_id,
            merchant_serial_no,
            merchant_private_key,
            platform_keys,
            active_platform_id,
            partner_type,
            max_retries,
        )
        self._owned = http_client is None
        self._http = (
            http_client
            if http_client is not None
            else httpx.AsyncClient(
                transport=transport, timeout=timeout, trust_env=False
            )
        )
        self.download = AsyncDownloadManager(self)

    async def _send(self, op, params, request):
        try:
            response = await self._http.send(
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

    async def _execute(self, operation, fields):
        op, params = snapshot(self, operation, fields)
        attempt = 0
        while True:
            request = prepare(self, op, params)
            try:
                return await self._send(op, params, request)
            except (TransportError, APIError) as error:
                if not self._can_retry(op, attempt, error):
                    raise
            await asyncio.sleep(min(2.0, 0.1 * 2 ** min(attempt, 5)))
            attempt += 1

    async def aclose(self) -> None:
        """Close only SDK-owned connections and invalidate this client."""
        if self._owned and not self._closed:
            await self._http.aclose()
        self._closed = True

    async def __aenter__(self) -> Self:
        """Enter a client context."""
        self._check_open()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        """Release resources on context exit."""
        await self.aclose()


class AsyncClient(_AsyncSession, MerchantResources):
    """Direct merchant V3 client."""

    role = "merchant"


class AsyncPartnerClient(_AsyncSession, PartnerResources):
    """V3 partner client with product-specific identity checks."""

    role = "partner"
