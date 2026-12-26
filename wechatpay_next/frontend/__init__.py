"""Create browser, mini-program and native app parameters without network I/O."""

from __future__ import annotations

import re
import secrets
import time
from typing import Optional

from ..core.crypto import Signer
from ..exceptions import ConfigurationError, RequestError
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


class Frontend:
    """Build client-side payment and transfer parameters from a bound merchant."""

    def __init__(
        self, signer: Signer, app_id: Optional[str], mch_id: str, role: str
    ) -> None:
        """Bind the same identities and merchant signing key used to create the order."""
        if role not in ("merchant", "partner") or (
            app_id is not None and not app_id_valid(app_id)
        ):
            raise ConfigurationError("Invalid launch role or AppID")
        if not isinstance(mch_id, str) or not re.fullmatch("[0-9]{1,32}", mch_id):
            raise ConfigurationError("Invalid launch merchant ID")
        self._signer = signer
        self._app_id = app_id
        self._mch_id = mch_id
        self._role = role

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
            sub_mchid: Required together with sub_appid for app launches only.

        Returns:
            The signed launch parameters. Verify payment separately on the server.

        Raises:
            RequestError: The channel, token or merchant combination is invalid.
            ConfigurationError: The client is missing its own AppID.
        """
        if self._app_id is None:
            raise ConfigurationError("Payment launch requires app_id")
        _channel(channel, platform)
        if not printable(prepay_id, 64):
            raise RequestError("Invalid payment prepay_id")
        if sub_appid is not None or sub_mchid is not None:
            if self._role != "partner" or not app_id_valid(sub_appid):
                raise RequestError("Invalid payment sub_appid")
            if channel == "app":
                if not isinstance(sub_mchid, str) or not re.fullmatch(
                    "[0-9]{1,32}", sub_mchid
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
