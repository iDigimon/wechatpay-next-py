"""SDK exceptions with no raw requests, response bodies or credentials."""


class WeChatPayError(Exception):
    """Base exception for WeChat Pay operations."""


class ConfigurationError(WeChatPayError):
    """A required credential or configuration is invalid."""


class RequestError(WeChatPayError):
    """A request failed local contract validation."""


class SignatureError(WeChatPayError):
    """An incoming signature was missing, expired or invalid."""


class ResponseError(WeChatPayError):
    """A response violated its protocol or failed decryption."""


class TransportError(WeChatPayError):
    """A network operation failed, possibly after reaching the server."""


class APIError(WeChatPayError):
    """A remote request failed with an HTTP status or verified error code."""

    def __init__(self, status: int, code: str, request_id: str = "") -> None:
        """Keep only sanitized identifiers from the platform."""
        self.status = status
        self.code = code
        self.request_id = request_id
        super().__init__(f"WeChat Pay HTTP {status} ({code})")
