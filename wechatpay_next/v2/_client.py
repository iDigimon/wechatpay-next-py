"""V2 同步、异步和独立仿真会话."""

import asyncio
import re
import ssl
from contextlib import contextmanager
from functools import cached_property
from threading import Lock
from typing import Any, Generic, Iterator, Mapping, Optional, TypeVar

import httpx
from cryptography.exceptions import UnsupportedAlgorithm

from ..core.pools import PoolOwner, Pools
from ..exceptions import (
    ConfigurationError,
    ResponseError,
    TransportError,
    WeChatPayError,
)
from ._bills import LIMIT
from ._details import require
from ._protocol import XML_LIMIT, Grants, V2APIError, parse_xml, verify
from ._request import prepare
from ._response import decode
from ._routes import NEGATIVE_TESTS, PARTNER_ROUTES, ROUTES
from .credentials import Credentials
from .frontend import Frontend, PartnerFrontend
from .notifications import Notifications

_OPEN = "xdc.apiV2GetSignKey.sign.getSignKey"
_SANDBOX = "xdc.apiV2Sandbox."
_HOST = "https://api.mch.weixin.qq.com"


def _key(raw, config):
    fields, _ = parse_xml(raw)
    if "sign" in fields or "sign_type" in fields:
        verify(fields, config.api_v2_key, "MD5")
    if fields.get("return_code") == "FAIL":
        raise V2APIError("return_code", fields)
    key = fields.get("sandbox_signkey", "")
    require(
        fields.get("return_code") == "SUCCESS"
        and fields.get("result_code", "SUCCESS") == "SUCCESS"
        and fields.get("mch_id") == config.mch_id
        and fields.get("appid", config.app_id) == config.app_id
        and not {"sub_mch_id", "sub_appid"}.intersection(fields)
        and re.fullmatch("[!-~]{1,32}", key)
        and key != config.api_v2_key
    )
    return key


class _Base(PoolOwner):
    _role: str
    _sandbox = False

    def __init__(
        self,
        *,
        credentials: Credentials,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        certificate: Optional[tuple[str, str]] = None,
        certificate_client: Optional[httpx.Client] = None,
        async_certificate_client: Optional[httpx.AsyncClient] = None,
        negative_test: Optional[str] = None,
    ):
        """配置独立的 APIv2 身份和传输.

        Args:
            credentials: 本协议的商户身份和签名配置。
            timeout: HTTPX 超时秒数。
            http_client: 由调用方管理的常规同步连接池。
            async_http_client: 由调用方管理的常规异步连接池。
            certificate: 两端共用的 PEM 格式商户证书和私钥路径。
            certificate_client: 已配置双向 TLS 的专用同步连接池。
            async_certificate_client: 已配置双向 TLS 的专用异步连接池。
            negative_test: 仿真客户端专用的异常测试场景。

        Raises:
            ConfigurationError: 凭据、证书或连接配置错误。传入证书路径时不能注入证书连接。
        """
        if not isinstance(credentials, Credentials):
            raise ConfigurationError("Expected V2 credentials")
        self._config = credentials
        if negative_test is not None and (
            not self._sandbox or negative_test not in NEGATIVE_TESTS
        ):
            raise ConfigurationError("Invalid V2 sandbox test")
        self._negative = negative_test
        self._timeout = timeout
        context = None
        if certificate is not None:
            if certificate_client is not None or async_certificate_client is not None:
                raise ConfigurationError(
                    "Use either certificate files or dedicated pools"
                )
            try:
                if not isinstance(certificate, tuple) or len(certificate) != 2:
                    raise ValueError
                context = ssl.create_default_context()
                context.load_cert_chain(*certificate, password=b"")
            except (TypeError, ValueError, OSError):
                raise ConfigurationError("Invalid V2 merchant certificate") from None
        self._pools = Pools(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            certificate_client=certificate_client,
            async_certificate_client=async_certificate_client,
            certificate_context=context,
        )
        self._grants = Grants()
        self._key = None if self._sandbox else credentials.api_v2_key
        if self._sandbox:
            self._key_lock = Lock()
            self._initializing = False

    @property
    def role(self) -> str:
        """返回客户端绑定的商户、服务商或仿真身份."""
        return self._role

    @property
    def credentials(self) -> Credentials:
        """返回同步和异步业务类共用的 V2 凭据."""
        return self._config

    @contextmanager
    def _sandbox_request(self, operation: str) -> Iterator[None]:
        """获取密钥时立即拒绝同一会话的并发获取，失败或取消后允许重试."""
        if not self._sandbox or operation != _OPEN:
            yield
            return
        with self._key_lock:
            if self._initializing:
                raise ConfigurationError(
                    "Sandbox sign key initialization already in progress"
                )
            self._initializing = True
        try:
            yield
        finally:
            with self._key_lock:
                self._initializing = False

    def _build(
        self, operation, fields
    ) -> tuple[httpx.Request, int, tuple[str, dict, dict, str, str]]:
        self._check_open()
        routes = PARTNER_ROUTES if self._role == "partner" else ROUTES
        route = routes.get(operation)
        if route is None or route["role"] != self._role:
            raise ConfigurationError("V2 operation unavailable for this client")
        if self._sandbox:
            with self._key_lock:
                key = self._key
        else:
            key = self._key
        if route["sandbox"] != self._sandbox or (
            self._sandbox and (operation == _OPEN) != (key is None)
        ):
            raise ConfigurationError("Initialize the sandbox sign key exactly once")
        name = "getSignKey" if operation == _OPEN else operation.removeprefix(_SANDBOX)
        if key is None:
            key = self._config.api_v2_key
        sent, algorithm, suffix, body = prepare(
            name, fields, route, self._config, key, self._grants
        )
        headers = {"Accept-Encoding": "identity"}
        if route["method"] == "GET":
            headers["Accept"] = "text/xml"
        else:
            headers["Content-Type"] = "text/xml; charset=utf-8"
        if self._negative and name in ("pay.microPay", "pay.orderQuery"):
            headers["Wechatpay-Negative-Test"] = self._negative
        origin = (
            "https://payapp.weixin.qq.com"
            if route["profile"] == "face"
            else route.get("origin", _HOST)
        )
        url = origin + route["path"] + suffix
        request = httpx.Request(
            route["method"],
            url,
            headers=headers,
            content=body,
            extensions={"timeout": httpx.Timeout(self._timeout).as_dict()},
        )
        limit = LIMIT if route["response"] == "bill" else XML_LIMIT
        return request, limit, (name, route, sent, key, algorithm)

    def _read(self, response, limit, raw):
        if response.status_code != 200 or response.history:
            raise TransportError(f"Unexpected V2 HTTP {response.status_code}")
        if (
            response.headers.get("content-encoding", "identity").lower() != "identity"
            or len(raw) > limit
        ):
            raise ResponseError("Invalid V2 body encoding or size")

    def _parse(self, context: tuple[str, dict, dict, str, str], raw, digest, model):
        if context[0] == "getSignKey":
            value = _key(raw, self._config)
            with self._key_lock:
                self._key = value
            return None
        try:
            return decode(*context, raw, digest, model, self._grants)
        except WeChatPayError:
            raise
        except (
            ValueError,
            TypeError,
            KeyError,
            OverflowError,
            RecursionError,
            UnsupportedAlgorithm,
        ):
            raise ResponseError("Malformed V2 result") from None

    def _invoke(self, operation: str, fields: Mapping[str, Any], model: Any) -> Any:
        with self._sandbox_request(operation):
            request, limit, context = self._build(operation, fields)
            http = self._pools.sync(certificate=context[1]["cert"])
            raw = bytearray()
            try:
                response = http.send(
                    request, follow_redirects=False, auth=None, stream=True
                )
                try:
                    self._read(response, limit, raw)
                    for chunk in response.iter_bytes():
                        raw.extend(chunk)
                        self._read(response, limit, raw)
                finally:
                    response.close()
            except (httpx.HTTPError, OSError):
                raise TransportError("V2 transport failed") from None
            return self._parse(
                context, bytes(raw), response.headers.get("digest"), model
            )

    async def _ainvoke(
        self, operation: str, fields: Mapping[str, Any], model: Any
    ) -> Any:
        with self._sandbox_request(operation):
            request, limit, context = self._build(operation, fields)
            http = self._pools.asynchronous(certificate=context[1]["cert"])
            raw = bytearray()
            try:
                response = await http.send(
                    request, follow_redirects=False, auth=None, stream=True
                )
                try:
                    self._read(response, limit, raw)
                    async for chunk in response.aiter_bytes():
                        raw.extend(chunk)
                        self._read(response, limit, raw)
                finally:
                    await response.aclose()
            except (httpx.HTTPError, OSError):
                raise TransportError("V2 transport failed") from None
            args = (context, bytes(raw), response.headers.get("digest"), model)
            if limit == LIMIT:
                return await asyncio.to_thread(self._parse, *args)
            return self._parse(*args)


class _Local(_Base):
    @cached_property
    def notifications(self) -> Notifications:
        """核验当前商户的 XML 通知."""
        return Notifications._for_client(self._config, self._role)


class Session(_Local):
    """普通商户同步和异步业务类共用的会话."""

    @cached_property
    def frontend(self) -> Frontend:
        """生成普通商户的客户端调起参数."""
        return Frontend(self._config, self._grants)


class PartnerSession(_Local):
    """服务商同步和异步业务类共用的会话."""

    @cached_property
    def frontend(self) -> PartnerFrontend:
        """生成服务商的客户端调起参数."""
        return PartnerFrontend(self._config)


class SandboxSession(_Base):
    """只允许四条仿真路径，双端共享初始化状态和密钥."""

    _sandbox = True


_Client = TypeVar("_Client", bound=_Base)


class Resource(Generic[_Client]):
    """按协议、身份和环境绑定业务类，复用原客户端的连接和授权."""

    _client_type: type[_Client]

    def __init__(self, client: _Client) -> None:
        """绑定与当前角色和交易环境对应的 V2 客户端.

        Args:
            client: 已配置 V2 凭据的客户端。

        Raises:
            ConfigurationError: 客户端类型或环境不匹配。
        """
        if not isinstance(client, self._client_type):
            raise ConfigurationError("Incorrect V2 client for this API")
        self._client: _Client = client
