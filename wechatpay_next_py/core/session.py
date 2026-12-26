"""Shared V3 identity and retry policies independent of HTTP I/O."""

import re
from operator import attrgetter
from typing import Generic, Literal, Mapping, Optional, TypeVar

import httpx

from ..exceptions import APIError, ConfigurationError, TransportError
from ..frontend import Frontend
from .crypto import Authentication, Signer, TrustStore

PartnerType = Literal[
    "service_provider", "platform", "channel", "bank", "payment_institution", "clearing"
]


_Http = TypeVar("_Http", httpx.Client, httpx.AsyncClient)


class Session(Generic[_Http]):
    """Immutable public merchant configuration shared by each bound resource."""

    role: str
    _http: _Http

    def _configure(
        self,
        mch_id: str,
        app_id: Optional[str],
        merchant_serial_no: str,
        merchant_private_key: bytes,
        platform_keys: Mapping[str, bytes],
        active_platform_id: Optional[str],
        partner_type: Optional[PartnerType],
        max_retries: int,
    ) -> None:
        if self.role == "merchant" and partner_type is not None:
            raise ConfigurationError("use PartnerClient for partner operations")
        if partner_type is not None and partner_type not in (
            "service_provider",
            "platform",
            "channel",
            "bank",
            "payment_institution",
            "clearing",
        ):
            raise ConfigurationError("unknown partner_type")
        if app_id is not None and (
            not isinstance(app_id, str)
            or not re.fullmatch("[A-Za-z0-9_-]{1,32}", app_id)
        ):
            raise ConfigurationError("invalid app_id")
        if type(max_retries) is not int or max_retries < 0:
            raise ConfigurationError("invalid max_retries")
        self._max_retries = max_retries
        self._partner_type: PartnerType = partner_type or "service_provider"
        self._app_id = app_id
        self._auth = Authentication(
            mch_id,
            merchant_serial_no,
            Signer(merchant_private_key),
            TrustStore(platform_keys, active_platform_id),
        )
        self.frontend = Frontend(self._auth.signer, app_id, mch_id, self.role)
        self._closed = False

    @property
    def mch_id(self) -> str:
        """Return the merchant ID used for authentication."""
        return self._auth.mch_id

    @property
    def app_id(self) -> Optional[str]:
        """Return the configured application ID if supplied."""
        return self._app_id

    @property
    def partner_type(self) -> Optional[PartnerType]:
        """Return the partner category for partner requests."""
        return self._partner_type if self.role == "partner" else None

    def _check_open(self) -> None:
        if self._closed:
            raise ConfigurationError("client has been closed")

        if self._http.is_closed:
            raise ConfigurationError("HTTPX connection pool has been closed")

    def preload(self, *resources: str) -> None:
        """预热当前身份可用的操作及其模型，不发出网络请求.

        Args:
            *resources: 一个或多个完整操作路径，如 pay.transactions.jsapi。

        Returns:
            无返回值。资源缓存在当前客户端，模型在进程内复用。

        Raises:
            ConfigurationError: 客户端或连接池已关闭，或操作名称、身份不匹配。
        """
        from .._generated.operations import OPERATIONS
        from ..models import requests, responses

        self._check_open()
        if not resources or not all(isinstance(path, str) for path in resources):
            raise ConfigurationError("expected one or more operation paths")
        selected = set(resources)
        matches = [
            op
            for op in OPERATIONS.values()
            if op["resource"] in selected
            and op["role"] == self.role
            and ("partnerTypes" not in op or self.partner_type in op["partnerTypes"])
        ]
        if {op["resource"] for op in matches} != selected:
            raise ConfigurationError(
                "unknown or unavailable operation for this identity"
            )
        for op in matches:
            attrgetter(op["resource"])(self)
            getattr(requests, op["params"])
            for name in op.get("requestTypes", [op.get("requestType", op["params"])]):
                getattr(requests, name)
            if op["result"] not in ("void", "Buffer"):
                getattr(responses, op["result"]).model_rebuild()

    def _can_retry(self, op, attempt, error):
        if not op["retry"] or op["method"] != "GET" or attempt >= self._max_retries:
            return False
        return isinstance(error, TransportError) or (
            isinstance(error, APIError) and error.status in (502, 503, 504)
        )
