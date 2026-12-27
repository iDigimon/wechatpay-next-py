"""Create browser, mini-program and native app parameters without network I/O."""

from __future__ import annotations

import json
import re
import secrets
import time
import weakref
from dataclasses import dataclass
from threading import RLock
from typing import Literal, Optional, Union

from ..core.crypto import Signer
from ..exceptions import ConfigurationError, RequestError
from ..models import responses as res
from ._launch import (
    app_id_valid,
    brand_member_attach,
    brand_member_launch,
    encoded,
    medical_payment_launch,
    pay_score_confirm_launch,
    printable,
    product_coupon_receive_launch,
    product_coupon_use_launch,
)
from ._traffic import (
    is_parking_repayment_due,
    mobile_plus_sign_launch,
    parking_repayment_launch,
    parking_service_launch,
)

__all__ = [
    "Frontend",
    "brand_member_attach",
    "brand_member_launch",
    "is_parking_repayment_due",
    "medical_payment_launch",
    "mobile_plus_sign_launch",
    "parking_repayment_launch",
    "parking_service_launch",
    "pay_score_confirm_launch",
    "product_coupon_receive_launch",
    "product_coupon_use_launch",
]


def _channel(channel: str, platform: Optional[str]) -> None:
    if channel == "app":
        if platform not in ("ios", "android", "harmony"):
            raise RequestError("Specify the native app platform")
    elif channel not in ("jsapi", "miniapp") or platform is not None:
        raise RequestError("Invalid launch channel or platform")


@dataclass(frozen=True, repr=False)
class _MedicalGrant:
    source: weakref.ReferenceType
    snapshot: Union[res.MedicalOrder, res.PartnerMedicalOrder]
    sub_appid: Optional[str]
    prepay_id: Optional[str]

    def matches(self, order: Union[res.MedicalOrder, res.PartnerMedicalOrder]) -> bool:
        """Check the source and preserve wire types even for equal Python numbers."""
        if self.source() is not order:
            return False
        try:
            # Pydantic's JSON serializer can turn True in an int field into 1.
            # Python mode retains the original type for the final comparison.
            return self.snapshot == order and json.dumps(
                self.snapshot.model_dump(exclude_unset=True, warnings="error")
            ) == json.dumps(order.model_dump(exclude_unset=True, warnings="error"))
        except (TypeError, ValueError, RecursionError):
            return False


class Frontend:
    """Build client-side payment and transfer parameters from a bound merchant."""

    def __init__(
        self,
        signer: Signer,
        app_id: Optional[str],
        mch_id: str,
        role: str,
        *,
        partner_type: Optional[str] = None,
    ) -> None:
        """Bind the order's signing identity for local payment launches.

        Args:
            signer: Merchant signer used to create the order.
            app_id: Application ID bound to the signing merchant, if configured.
            mch_id: Signing merchant ID.
            role: Either merchant or partner.
            partner_type: Partner category. Omit for a direct merchant or the
                default service provider.

        Raises:
            ConfigurationError: Invalid merchant identity or conflicting role.
        """
        if role not in ("merchant", "partner") or (
            app_id is not None and not app_id_valid(app_id)
        ):
            raise ConfigurationError("Invalid launch role or AppID")
        if not isinstance(mch_id, str) or not re.fullmatch("[0-9]{1,32}", mch_id):
            raise ConfigurationError("Invalid launch merchant ID")
        if role == "merchant" and partner_type is not None:
            raise ConfigurationError("Unexpected launch partner type")
        self._signer = signer
        self._app_id = app_id
        self._mch_id = mch_id
        self._role = role
        self._partner_type = partner_type
        self._orders: dict[int, _MedicalGrant] = {}
        self._lock = RLock()

    def payment(
        self,
        *,
        channel: str,
        prepay_id: str,
        platform: Optional[str] = None,
        sub_appid: Optional[str] = None,
        sub_mchid: Optional[str] = None,
    ) -> dict[str, str]:
        """Sign the payment launch using the original prepay ID.

        Args:
            channel: jsapi, miniapp or app.
            prepay_id: Unmodified prepay_id from the verified order response.
            platform: ios, android or harmony for an app launch.
            sub_appid: Partner order's sub-merchant AppID, if applicable.
            sub_mchid: Required with sub_appid for app launches only. Must differ
                from the signing partner's own merchant ID.

        Returns:
            The signed launch parameters. Verify payment separately on the server.

        Raises:
            RequestError: The channel, token or merchant combination is invalid,
                or the partner type cannot initiate payments.
            ConfigurationError: The client is missing its own AppID.
        """
        if self._partner_type not in (None, "service_provider", "platform"):
            raise RequestError("Payment launch unavailable for this partner type")
        return self._payment(channel, prepay_id, platform, sub_appid, sub_mchid)

    def _payment(
        self,
        channel: str,
        prepay_id: str,
        platform: Optional[str],
        sub_appid: Optional[str],
        sub_mchid: Optional[str],
    ) -> dict[str, str]:
        if self._app_id is None:
            raise ConfigurationError("Payment launch requires app_id")
        _channel(channel, platform)
        if not printable(prepay_id, 64):
            raise RequestError("Invalid payment prepay_id")
        if sub_appid is not None or sub_mchid is not None:
            if self._role != "partner" or not app_id_valid(sub_appid):
                raise RequestError("Invalid payment sub_appid")
            if channel == "app":
                if (
                    not isinstance(sub_mchid, str)
                    or not re.fullmatch("[0-9]{1,32}", sub_mchid)
                    or sub_mchid == self._mch_id
                ):
                    raise RequestError("Invalid payment sub_mchid")
            elif sub_mchid is not None:
                raise RequestError("Unexpected payment sub_mchid")
        app = sub_appid or self._app_id
        package = prepay_id if channel == "app" else f"prepay_id={prepay_id}"
        stamp, nonce = str(int(time.time())), secrets.token_hex(16)
        signature = self._signer.sign(
            f"{app}\n{stamp}\n{nonce}\n{package}\n".encode("ascii")
        )
        result = {"timeStamp": stamp, "nonceStr": nonce}
        if channel == "app":
            return {
                **result,
                "appId": app,
                "partnerId": sub_mchid or self._mch_id,
                "prepayId": package,
                "sign": signature,
                "package" if platform == "ios" else "packageValue": "Sign=WXPay",
            }
        if channel == "jsapi":
            result["appId"] = app
        return {**result, "package": package, "signType": "RSA", "paySign": signature}

    def _register_medical(
        self, order: Union[res.MedicalOrder, res.PartnerMedicalOrder], params: dict
    ) -> None:
        """Remember a verified, pending creation result for this frontend only."""
        cash = params["mix_pay_type"] != "INSURANCE_ONLY"
        insured = params["mix_pay_type"] != "CASH_ONLY"
        if (
            order.mix_pay_type != params["mix_pay_type"]
            or not printable(order.mix_trade_no, 32)
            or order.mix_pay_status != "MIX_PAY_CREATED"
            or order.self_pay_status != ("SELF_PAY_CREATED" if cash else "NO_SELF_PAY")
            or order.med_ins_pay_status
            != ("MED_INS_PAY_CREATED" if insured else "NO_MED_INS_PAY")
            or order.appid != self._app_id
            or order.prepay_id not in (None, params.get("prepay_id"))
        ):
            return
        for field in ("sub_mchid", "sub_appid", "openid", "sub_openid"):
            actual = getattr(order, field, None)
            if actual is not None and actual != params.get(field):
                return
        key = id(order)

        def discard(ref: weakref.ReferenceType) -> None:
            with self._lock:
                current = self._orders.get(key)
                if current is not None and current.source is ref:
                    del self._orders[key]

        # The response may omit prepay_id or the payer. Use only values from
        # the original validated request and sign from a private snapshot.
        sub_appid = params["sub_appid"] if "sub_openid" in params else None
        snapshot = order.model_copy(deep=True)
        with self._lock:
            self._orders[key] = _MedicalGrant(
                weakref.ref(order, discard),
                snapshot,
                sub_appid,
                params.get("prepay_id"),
            )

    def medical_payment(
        self,
        order: Union[res.MedicalOrder, res.PartnerMedicalOrder],
        *,
        channel: Literal["jsapi", "miniapp"],
    ) -> dict[str, str]:
        """Build requestMedicalInsurancePay parameters for a verified medical order.

        Args:
            order: Unmodified original result of this client's medical order creation.
            channel: jsapi for a public account or miniapp for a mini-program.

        Returns:
            Launch fields, including the cash payment signature when applicable.
            Verify the final mixed order status separately.

        Raises:
            RequestError: Invalid channel, foreign, copied, modified or non-pending
                order, or invalid launch fields.
            ConfigurationError: The client is missing its own AppID.
        """
        with self._lock:
            grant = self._orders.get(id(order))
        if (
            channel not in ("jsapi", "miniapp")
            or grant is None
            or not grant.matches(order)
        ):
            raise RequestError("Expected this client's verified pending medical order")
        appid = grant.sub_appid or self._app_id
        signed = None
        if grant.prepay_id is not None:
            signed = self._payment(
                channel, grant.prepay_id, None, grant.sub_appid, None
            )
        return medical_payment_launch(
            channel=channel,
            mix_trade_no=grant.snapshot.mix_trade_no,
            mix_pay_type=grant.snapshot.mix_pay_type,
            appid=appid if channel == "jsapi" else None,
            payment=signed,
        )

    def choose_wx_pay(
        self, *, prepay_id: str, sub_appid: Optional[str] = None
    ) -> dict[str, str]:
        """Sign a prepay_id for wx.chooseWXPay with the same checks as payment."""
        result = self.payment(channel="jsapi", prepay_id=prepay_id, sub_appid=sub_appid)
        result.pop("appId")
        result["timestamp"] = result.pop("timeStamp")
        return result

    def transfer(
        self, *, channel: str, package_info: str, platform: Optional[str] = None
    ) -> dict[str, str]:
        """Prepare direct merchant transfer collection or authorization parameters.

        Supply the original package_info. The app query is already percent-encoded.
        Invalid channels or roles raise RequestError. Missing AppID raises ConfigurationError.
        """
        if self._app_id is None:
            raise ConfigurationError("Transfer launch requires app_id")
        _channel(channel, platform)
        if self._role != "merchant" or not printable(package_info, 1024):
            raise RequestError("Invalid transfer launch")
        if channel == "app":
            return {
                "businessType": "requestMerchantTransfer",
                "query": f"mchId={self._mch_id}&appId={self._app_id}&package={encoded(package_info)}",
            }
        return {"mchId": self._mch_id, "appId": self._app_id, "package": package_info}
