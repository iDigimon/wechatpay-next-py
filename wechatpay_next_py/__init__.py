"""WeChat Pay server SDK with independent synchronous and asynchronous clients."""

from typing import TYPE_CHECKING

from .exceptions import (
    APIError,
    ConfigurationError,
    RequestError,
    ResponseError,
    SignatureError,
    TransportError,
    WeChatPayError,
)

if TYPE_CHECKING:
    from .async_client import AsyncClient, AsyncPartnerClient
    from .client import Client, PartnerClient
    from .helpers import (
        complaint_image_id,
        is_known_refund_status,
        is_known_trade_state,
        is_paid_transaction,
        matches_refund_amount,
        medical_id_digest,
    )

__version__ = "0.1.0"
__all__ = [
    "Client",
    "PartnerClient",
    "AsyncClient",
    "AsyncPartnerClient",
    "complaint_image_id",
    "medical_id_digest",
    "is_paid_transaction",
    "matches_refund_amount",
    "is_known_trade_state",
    "is_known_refund_status",
    "WeChatPayError",
    "APIError",
    "ConfigurationError",
    "RequestError",
    "ResponseError",
    "SignatureError",
    "TransportError",
]


def __dir__() -> list[str]:
    """Expose lazy exports to interactive completion without loading clients."""
    return sorted(set(globals()).union(__all__))


if not TYPE_CHECKING:

    def __getattr__(name: str):
        """Import a declared name on first access and reuse it on later lookups."""
        if name not in __all__:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        if name in ("Client", "PartnerClient"):
            from . import client as module
        elif name in ("AsyncClient", "AsyncPartnerClient"):
            from . import async_client as module
        else:
            from . import helpers as module
        return globals().setdefault(name, getattr(module, name))
