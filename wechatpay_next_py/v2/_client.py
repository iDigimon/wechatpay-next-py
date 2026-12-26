"""V2 同步、异步和独立仿真会话."""

import asyncio
import math
import re
import ssl
from contextlib import contextmanager
from functools import cached_property
from threading import Lock
from typing import Any, Generic, Iterator, Literal, Mapping, Optional, TypeVar

import httpx
from cryptography.exceptions import UnsupportedAlgorithm
from typing_extensions import Self

from ..exceptions import (
    ConfigurationError,
    ResponseError,
    TransportError,
    WeChatPayError,
)
from ._bills import LIMIT
from ._details import require
from ._protocol import XML_LIMIT, Credentials, Grants, V2APIError, parse_xml, verify
from ._request import prepare
from ._response import decode
from ._routes import NEGATIVE_TESTS, ROUTES
from .frontend import Frontend
from .notifications import Notifications

_HTTP = TypeVar("_HTTP", httpx.Client, httpx.AsyncClient)
_OPEN = "xdc.apiV2GetSignKey.sign.getSignKey"
_SANDBOX = "xdc.apiV2Sandbox."
_HOST = "https://api.mch.weixin.qq.com"


def _key(raw, config):
    fields, _ = parse_xml(raw)
    if "sign" in fields or "sign_type" in fields:
        verify(fields, config.key, "MD5")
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
        and key != config.key
    )
    return key


class _Base(Generic[_HTTP]):
    _sandbox = False
    _http_type: Any

    def __init__(
        self,
        *,
        app_id: str,
        mch_id: str,
        api_v2_key: str,
        sign_type: Optional[Literal["MD5", "HMAC-SHA256"]] = None,
        work_secret: Optional[str] = None,
        timeout: float = 10.0,
        http_client: Optional[_HTTP] = None,
        certificate: Optional[tuple[str, str]] = None,
        certificate_client: Optional[_HTTP] = None,
        negative_test: Optional[str] = None,
    ):
        """配置独立的 APIv2 身份和传输.

        Args:
            app_id: 应用 ID。
            mch_id: 商户号。
            api_v2_key: 32 字节的 APIv2 密钥。
            sign_type: 可选签名接口的算法，H5 签约默认 HMAC-SHA256，其他默认 MD5。
            work_secret: 发放企业红包或向员工付款所用的企业应用密钥。
            timeout: HTTPX 超时秒数。
            http_client: 由调用方管理的常规连接池。
            certificate: PEM 格式商户证书和私钥的文件路径。
            certificate_client: 已配置双向 TLS 的专用连接池，不能同时指定 certificate。
            negative_test: 仿真客户端专用的异常测试场景。
        """
        self._config = Credentials(app_id, mch_id, api_v2_key, sign_type, work_secret)
        if (
            type(timeout) not in (float, int)
            or not math.isfinite(timeout)
            or timeout <= 0
        ):
            raise ConfigurationError("Invalid timeout")
        if negative_test is not None and (
            not self._sandbox or negative_test not in NEGATIVE_TESTS
        ):
            raise ConfigurationError("Invalid V2 sandbox test")
        self._negative = negative_test
        if any(
            x is not None and not isinstance(x, self._http_type)
            for x in (http_client, certificate_client)
        ):
            raise ConfigurationError("Wrong HTTPX client type")
        if certificate_client is not None and (
            certificate or certificate_client is http_client
        ):
            raise ConfigurationError("Use separate V2 certificate transport")
        self._owned = []
        self._timeout = timeout
        self._cert = certificate_client
        if certificate is not None:
            try:
                if not isinstance(certificate, tuple) or len(certificate) != 2:
                    raise ValueError
                context = ssl.create_default_context()
                context.load_cert_chain(*certificate, password=b"")
                self._cert = self._http_type(verify=context, trust_env=False)
                self._owned.append(self._cert)
            except (TypeError, ValueError, OSError):
                raise ConfigurationError("Invalid V2 merchant certificate") from None
        self._http = http_client
        if self._http is None:
            self._http = self._http_type(trust_env=False)
            self._owned.append(self._http)
        self._grants = Grants()
        self._key = None if self._sandbox else api_v2_key
        if self._sandbox:
            self._key_lock = Lock()
        self._closed = False

    @contextmanager
    def _sandbox_request(self, operation: str) -> Iterator[None]:
        """获取密钥时立即拒绝同一会话的并发获取，失败或取消后允许重试."""
        if operation != _OPEN:
            yield
            return
        if not self._key_lock.acquire(blocking=False):
            raise ConfigurationError("Sandbox get_sign_key already in progress")
        try:
            yield
        finally:
            self._key_lock.release()

    def _build(
        self, operation, fields
    ) -> tuple[_HTTP, httpx.Request, int, tuple[str, dict, dict, str, str]]:
        if self._closed:
            raise ConfigurationError("V2 client is closed")
        route = ROUTES[operation]
        if route["sandbox"] != self._sandbox or (
            self._sandbox and (operation == _OPEN) != (self._key is None)
        ):
            raise ConfigurationError("Call get_sign_key once before sandbox operations")
        http = self._cert if route["cert"] else self._http
        if http is None:
            raise ConfigurationError("V2 merchant certificate required")
        if http.is_closed:
            raise ConfigurationError("V2 HTTP client is closed")
        name = "getSignKey" if operation == _OPEN else operation.removeprefix(_SANDBOX)
        key = self._key if self._key is not None else self._config.key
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
        return http, request, limit, (name, route, sent, key, algorithm)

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
            self._key = _key(raw, self._config)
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


class _Sync(_Base[httpx.Client]):
    _http_type = httpx.Client

    def __enter__(self) -> Self:
        if self._closed:
            raise ConfigurationError("V2 client is closed")
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self) -> None:
        """释放 SDK 创建的同步连接池."""
        self._closed = True
        for http in self._owned:
            http.close()

    def _invoke(self, operation: str, fields: Mapping[str, Any], model: Any) -> Any:
        http, request, limit, context = self._build(operation, fields)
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
        return self._parse(context, bytes(raw), response.headers.get("digest"), model)


class _Async(_Base[httpx.AsyncClient]):
    _http_type = httpx.AsyncClient

    async def __aenter__(self) -> Self:
        if self._closed:
            raise ConfigurationError("V2 client is closed")
        return self

    async def __aexit__(self, *exc):
        await self.aclose()

    async def aclose(self) -> None:
        """释放 SDK 创建的异步连接池."""
        self._closed = True
        for http in self._owned:
            await http.aclose()

    async def _invoke(
        self, operation: str, fields: Mapping[str, Any], model: Any
    ) -> Any:
        http, request, limit, context = self._build(operation, fields)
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


class _Local:
    _config: Credentials
    _grants: Grants

    @cached_property
    def frontend(self) -> Frontend:
        """生成当前商户的客户端调起参数."""
        return Frontend(self._config, self._grants)

    @cached_property
    def notifications(self) -> Notifications:
        """核验当前商户的 XML 通知."""
        c = self._config
        return Notifications(
            app_id=c.app_id, mch_id=c.mch_id, api_v2_key=c.key, sign_type=c.sign_type
        )


class Session(_Sync, _Local):
    """正式环境同步客户端基类."""


class AsyncSession(_Async, _Local):
    """正式环境异步客户端基类."""


class SandboxSession(_Sync):
    """仅允许四条仿真路径的同步会话."""

    _sandbox = True

    def _invoke(self, operation: str, fields: Mapping[str, Any], model: Any) -> Any:
        with self._sandbox_request(operation):
            return super()._invoke(operation, fields, model)


class AsyncSandboxSession(_Async):
    """仅允许四条仿真路径的异步会话."""

    _sandbox = True

    async def _invoke(
        self, operation: str, fields: Mapping[str, Any], model: Any
    ) -> Any:
        with self._sandbox_request(operation):
            return await super()._invoke(operation, fields, model)


class Resource:
    """同步业务资源."""

    def __init__(self, session: _Sync):
        """绑定到现有同步会话."""
        self._session = session


class AsyncResource:
    """异步业务资源."""

    def __init__(self, session: _Async):
        """绑定到现有异步会话."""
        self._session = session
