"""Framework-independent V3 callbacks and signed parking fee replies."""

from __future__ import annotations

import asyncio
import json
import re
import time
from copy import copy
from dataclasses import dataclass, field
from typing import (
    TYPE_CHECKING,
    Any,
    Awaitable,
    Callable,
    Generic,
    Mapping,
    Optional,
    TypeVar,
)
from urllib.parse import urlsplit

from pydantic import BaseModel, ValidationError

from ..core.crypto import Authentication, Signer, TrustStore
from ..exceptions import ConfigurationError, RequestError, ResponseError
from ..models import parse_response
from ._amounts import check_amounts
from ._envelope import decode_verified
from ._recipient import allows_sub, check_recipient

__all__ = ["Notification", "Notifications", "ParkingFeeResponder", "Reply"]


if TYPE_CHECKING:
    from .._generated.notifications import ParseNotification

_Plaintext = TypeVar("_Plaintext", bound=BaseModel, covariant=True)


@dataclass(frozen=True)
class Notification(Generic[_Plaintext]):
    """Authenticated notification with its original envelope and typed resource."""

    scenario: str
    id: str
    event_type: str
    create_time: str
    summary: Optional[str] = field(repr=False)
    plaintext: _Plaintext = field(repr=False)
    envelope: dict[str, Any] = field(repr=False)


@dataclass(frozen=True)
class Reply:
    """HTTP reply to send byte-for-byte after application processing."""

    status: int
    headers: dict[str, str] = field(repr=False)
    body: bytes = field(repr=False)


def _json(data: Mapping[str, Any]) -> bytes:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _merchant(value: str) -> bool:
    return isinstance(value, str) and bool(re.fullmatch("[0-9]{1,32}", value))


class Notifications:
    """Receive V3 notifications without an outgoing client or merchant private key."""

    def __init__(
        self,
        *,
        mch_id: str,
        api_v3_key: bytes,
        platform_keys: Mapping[str, bytes],
        app_id: Optional[str] = None,
    ) -> None:
        """Bind the receiving merchant, APIv3 key bytes and trusted platform PEMs."""
        if (
            not _merchant(mch_id)
            or not isinstance(api_v3_key, bytes)
            or len(api_v3_key) != 32
        ):
            raise ConfigurationError("Invalid notification merchant ID or APIv3 key")
        if app_id is not None and (
            not isinstance(app_id, str)
            or not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", app_id)
        ):
            raise ConfigurationError("Invalid notification app_id")
        self._mch_id = mch_id
        self._app_id = app_id
        self._key = api_v3_key
        self._trust = TrustStore(platform_keys)
        self._sub: Optional[str] = None

    def for_sub_merchant(self, sub_mchid: str) -> Notifications:
        """Bind a trusted sub-merchant, raising ConfigurationError on invalid rebinding."""
        if self._sub is not None or not _merchant(sub_mchid):
            raise ConfigurationError("Invalid sub-merchant binding")
        bound = copy(self)
        bound._sub = sub_mchid
        return bound

    def _parse(
        self,
        scenario: str,
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[BaseModel]:
        """Authenticate the original bytes and decode the expected event.

        Args:
            scenario: Trusted endpoint scenario, e.g. payment or partner_payment.
            headers: Unmodified incoming headers including Wechatpay-* fields.
            raw_body: Exact bytes received before JSON parsing.
            sub_mchid: Optional trusted sub-merchant from local configuration.

        Returns:
            A verified notification. Reconcile ownership, amount, currency and
            order state locally and persist idempotently before acknowledging.

        Raises:
            RequestError: The input or sub-merchant binding is invalid.
            ConfigurationError: A scenario requires a missing AppID.
            SignatureError: Platform signature or timestamp validation failed.
            ResponseError: The envelope, ciphertext, recipient or event is invalid.
        """
        if (
            not isinstance(scenario, str)
            or not isinstance(raw_body, bytes)
            or not 0 < len(raw_body) <= 2 * 1024 * 1024
            or (sub_mchid is not None and self._sub is not None)
        ):
            raise RequestError("Invalid notification input")
        sub = self._sub if self._sub is not None else sub_mchid
        if sub is not None and (not allows_sub(scenario) or not _merchant(sub)):
            raise RequestError("Invalid notification sub-merchant")
        if (
            scenario
            in ("transfer_authorization", "medical_payment", "partner_medical_payment")
            and self._app_id is None
        ):
            raise ConfigurationError("This notification requires app_id")
        self._trust.verify(headers, raw_body)
        rule, envelope, value = decode_verified(scenario, raw_body, self._key)
        try:
            model = parse_response(rule["model"], value)
            check_recipient(rule, value, self._mch_id, sub, self._app_id)
            check_amounts(rule["scenario"], value)
            if rule["scenario"] in ("security", "partner_security"):
                from ..security import _register_security_echo

                _register_security_echo(model)
        except (
            ValidationError,
            TypeError,
            AttributeError,
            KeyError,
            ValueError,
            RecursionError,
        ):
            raise ResponseError("Invalid notification resource") from None
        return Notification(
            rule["scenario"],
            envelope["id"],
            rule["event"],
            envelope["create_time"],
            envelope.get("summary"),
            model,
            envelope,
        )

    if TYPE_CHECKING:
        parse: ParseNotification
    else:
        parse = _parse

    def parse_invoice(
        self,
        headers: Mapping[str, str],
        raw_body: bytes,
        *,
        sub_mchid: Optional[str] = None,
    ) -> Notification[BaseModel]:
        """Parse any of the five invoice callbacks using the same checks as parse."""
        return self.parse("partner_invoice", headers, raw_body, sub_mchid=sub_mchid)

    @staticmethod
    def acknowledge() -> Reply:
        """Return HTTP 204 for a successfully persisted ordinary notification."""
        return Reply(204, {}, b"")

    @staticmethod
    def acknowledge_business_circle() -> Reply:
        """Return the required HTTP 200 business-circle JSON acknowledgement."""
        return Reply(
            200,
            {"Content-Type": "application/json"},
            _json({"code": "SUCCESS", "message": "成功"}),
        )

    @staticmethod
    def reject() -> Reply:
        """Return a generic HTTP 500 reply that discloses no callback details."""
        return Reply(
            500,
            {"Content-Type": "application/json"},
            _json({"code": "FAIL", "message": "处理失败"}),
        )


def _parking_body(value: Mapping[str, Any]) -> bytes:
    required = {"total_amount", "parking_timestamp", "payable_amount", "paid_amount"}
    optional = {"allowed_exit_timestamp", "next_raise_price", "next_raise_timestamp"}
    if not isinstance(value, Mapping):
        raise RequestError("Invalid parking fee reply")
    data = dict(value)
    message = data.get("message")
    if (
        not isinstance(message, str)
        or len(message) > 254
        or re.search(r"[\ud800-\udfff]", message)
    ):
        raise RequestError("Invalid parking fee reply")
    if (
        data.get("code") == "FAIL"
        and set(data) == {"message", "code"}
        and message.strip()
    ):
        return _json(data)
    if (
        data.get("code") != "SUCCESS"
        or data.get("parking_state")
        not in ("PARKING_STATUS_PARKING", "PARKING_STATUS_NOT_PARKING")
        or data.get("pay_state") not in ("PAY_STATUS_UNPAID", "PAY_STATUS_PAID")
        or not required <= data.keys()
        or set(data)
        - (required | optional | {"message", "code", "parking_state", "pay_state"})
        or any(
            type(data[k]) is not int or not 0 <= data[k] <= 2**53 - 1
            for k in required | (optional & data.keys())
        )
    ):
        raise RequestError("Invalid parking fee reply")
    due = data["payable_amount"]
    if data["pay_state"] == "PAY_STATUS_PAID":
        valid = due == 0
    else:
        valid = 0 < due <= data["total_amount"] - data["paid_amount"]
    if not valid:
        raise RequestError("Invalid parking fee balance")
    return _json(data)


class ParkingFeeResponder:
    """Handle real-time parking fee queries using a trusted, registered HTTPS URL."""

    def __init__(
        self,
        *,
        parking_info_scv_url: str,
        mch_id: str,
        api_v3_key: bytes,
        platform_keys: Mapping[str, bytes],
        merchant_serial_no: str,
        merchant_private_key: bytes,
        active_platform_id: Optional[str] = None,
    ) -> None:
        """Validate the registered callback URL and bind the merchant signing key."""
        try:
            url = urlsplit(parking_info_scv_url)
            if (
                not re.fullmatch("[!-~]+", parking_info_scv_url)
                or url.scheme != "https"
                or not url.hostname
                or url.username is not None
                or "?" in parking_info_scv_url
                or "#" in parking_info_scv_url
                or "\\" in parking_info_scv_url
                or url.port == 0
            ):
                raise ValueError
        except (TypeError, ValueError, AttributeError):
            raise ConfigurationError("Invalid registered parking URL") from None
        self._path = url.path or "/"
        self._receiver = Notifications(
            mch_id=mch_id, api_v3_key=api_v3_key, platform_keys=platform_keys
        )
        self._auth = Authentication(
            mch_id,
            merchant_serial_no,
            Signer(merchant_private_key),
            TrustStore(platform_keys, active_platform_id),
        )

    def _reply(self, data: Mapping[str, Any], deadline: float) -> Reply:
        body = _parking_body(data)
        auth = self._auth.authorize("POST", self._path, body)
        if time.monotonic() >= deadline:
            raise TimeoutError("Parking fee lookup expired")
        return Reply(
            200,
            {
                "Content-Type": "application/json",
                "Authorization": auth["Authorization"],
            },
            body,
        )

    def _receive(
        self, headers: Mapping[str, str], raw_body: bytes, timeout_ms: int
    ) -> tuple[Notification, float]:
        if type(timeout_ms) is not int or not 1 <= timeout_ms <= 3000:
            raise RequestError("Invalid parking fee timeout")
        deadline = time.monotonic() + timeout_ms / 1000
        event = self._receiver.parse("partner_parking_fee", headers, raw_body)
        if time.monotonic() >= deadline:
            raise TimeoutError("Parking fee lookup expired")
        return event, deadline

    def respond(
        self,
        headers: Mapping[str, str],
        raw_body: bytes,
        lookup: Callable[[Notification], Mapping[str, Any]],
        *,
        timeout_ms: int = 2500,
    ) -> Reply:
        """Verify a query, call lookup and sign its reply within the time budget.

        The synchronous lookup must enforce its own I/O deadline. Late results
        raise TimeoutError. Parsing errors propagate and invalid results raise RequestError.
        """
        event, deadline = self._receive(headers, raw_body, timeout_ms)
        return self._reply(lookup(event), deadline)

    async def respond_async(
        self,
        headers: Mapping[str, str],
        raw_body: bytes,
        lookup: Callable[[Notification], Awaitable[Mapping[str, Any]]],
        *,
        timeout_ms: int = 2500,
    ) -> Reply:
        """Await the lookup within the remaining budget and return a signed reply."""
        event, deadline = self._receive(headers, raw_body, timeout_ms)
        data = await asyncio.wait_for(
            lookup(event), timeout=deadline - time.monotonic()
        )
        return self._reply(data, deadline)
