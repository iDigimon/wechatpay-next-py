"""Shared V3 identity and retry policies independent of HTTP I/O."""

from threading import RLock
from types import MethodType
from typing import Callable, ClassVar, Literal, Optional

from ..credentials import V3Credentials
from ..exceptions import APIError, ConfigurationError, TransportError
from ..frontend import Frontend
from .crypto import Authentication, TrustStore
from .pools import PoolOwner
from .resource import Resource

PartnerType = Literal[
    "service_provider", "platform", "channel", "bank", "payment_institution", "clearing"
]


_API_PACKAGES = ("wechatpay_next.api.", "wechatpay_next.aio_api.")
_MODEL_LOCK = RLock()


class Session(PoolOwner):
    """Immutable public merchant configuration shared by each bound resource."""

    _role: ClassVar[str]

    def _configure(
        self,
        credentials: V3Credentials,
        partner_type: Optional[PartnerType],
        max_retries: int,
    ) -> None:
        if not isinstance(credentials, V3Credentials):
            raise ConfigurationError("expected V3Credentials")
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
        if type(max_retries) is not int or max_retries < 0:
            raise ConfigurationError("invalid max_retries")
        self._max_retries = max_retries
        self._partner_type: PartnerType = partner_type or "service_provider"
        self._credentials = credentials
        self._auth = Authentication(
            credentials.mch_id,
            credentials.merchant_serial_no,
            credentials._signer,
            TrustStore(credentials.platform_keys, credentials.active_platform_id),
        )
        self.frontend = Frontend(
            self._auth.signer,
            self.app_id,
            self.mch_id,
            self.role,
            partner_type=self.partner_type,
        )

    @property
    def credentials(self) -> V3Credentials:
        """Return the immutable V3 credentials bound to this client."""
        return self._credentials

    @property
    def role(self) -> str:
        """Return the identity selected by the client type."""
        return self._role

    @property
    def mch_id(self) -> str:
        """Return the merchant ID used for authentication."""
        return self._auth.mch_id

    @property
    def app_id(self) -> Optional[str]:
        """Return the configured application ID if supplied."""
        return self.credentials.app_id

    @property
    def partner_type(self) -> Optional[PartnerType]:
        """Return the partner category for partner requests."""
        return self._partner_type if self.role == "partner" else None

    def _allows(self, op: dict) -> bool:
        return op["role"] == self.role and (
            "partnerTypes" not in op or self.partner_type in op["partnerTypes"]
        )

    def _resource_name(self, method: Callable[..., object]) -> str:
        if not isinstance(method, MethodType):
            raise ConfigurationError("expected a bound V3 API method")
        owner = method.__self__
        function = method.__func__
        if (
            not isinstance(owner, Resource)
            or owner._client is not self
            or function is not getattr(type(owner), function.__name__, None)
            or not function.__module__.startswith(_API_PACKAGES)
        ):
            raise ConfigurationError("expected a V3 API method bound to this client")
        module = function.__module__.split(".", 2)[2]
        return f"{module}.{function.__qualname__}"

    def preload(self, *methods: Callable[..., object]) -> None:
        """预热本客户端业务方法的请求和响应模型，不发出网络请求.

        Args:
            *methods: 一个或多个已绑定的业务方法，如 orders.query、orders.jsapi。

        Returns:
            无返回值。模型在进程内复用，预热同步和异步方法均无需 await。

        Raises:
            ConfigurationError: 客户端已关闭，方法未绑定、归属错误或不可用。
        """
        from .._generated.operations import OPERATIONS
        from ..models import requests, responses

        self._check_open()
        if not methods:
            raise ConfigurationError("expected one or more V3 API methods")
        selected = {self._resource_name(method) for method in methods}
        matches = [
            op
            for op in OPERATIONS.values()
            if op["resource"] in selected and self._allows(op)
        ]
        if {op["resource"] for op in matches} != selected:
            raise ConfigurationError(
                "unknown or unavailable operation for this identity"
            )
        # Pydantic rebuilds deferred validators in place. Serialize first builds
        # across clients without keeping any bound method in the model cache.
        with _MODEL_LOCK:
            for op in matches:
                getattr(requests, op["params"])
                for name in op.get(
                    "requestTypes", [op.get("requestType", op["params"])]
                ):
                    getattr(requests, name)
                if op["result"] not in ("void", "Buffer"):
                    getattr(responses, op["result"]).model_rebuild()

    def _can_retry(self, op, attempt, error):
        if not op["retry"] or op["method"] != "GET" or attempt >= self._max_retries:
            return False
        return isinstance(error, TransportError) or (
            isinstance(error, APIError) and error.status in (502, 503, 504)
        )
