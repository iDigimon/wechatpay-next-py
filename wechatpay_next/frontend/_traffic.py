"""Local highway and parking mini-program launch parameters."""

from __future__ import annotations

import re
from typing import Any, Mapping, Optional, Union
from urllib.parse import urlencode

from pydantic import BaseModel

from ..exceptions import RequestError
from ._launch import app_id_valid, printable


def _query(params: dict[str, str]) -> str:
    # URLSearchParams percent-encodes "~" and preserves "*".
    return urlencode(params, safe="*").replace("~", "%7E")


def _merchant(role: str, mchid: str, sub_mchid: Optional[str]) -> dict[str, str]:
    if not isinstance(mchid, str) or not re.fullmatch("[0-9]{1,32}", mchid):
        raise RequestError("Invalid parking merchant ID")
    if role == "merchant" and sub_mchid is None:
        return {"mchid": mchid}
    if (
        role == "partner"
        and isinstance(sub_mchid, str)
        and sub_mchid != mchid
        and re.fullmatch("[0-9]{1,32}", sub_mchid)
    ):
        return {"mchid": mchid, "sub_mchid": sub_mchid}
    raise RequestError("Invalid parking merchant combination")


def mobile_plus_sign_launch(*, pre_sign_token: str, from_: str) -> dict[str, str]:
    """Build the highway signing jump or raise RequestError for an invalid token or source."""
    if (
        not printable(pre_sign_token, 64)
        or not isinstance(from_, str)
        or not re.fullmatch("[A-Za-z]+", from_)
    ):
        raise RequestError("Invalid highway pre-sign token or source")
    query = _query(
        {"pre_sign_token": pre_sign_token, "from": from_, "product": "phoneplus"}
    )
    return {"appId": "wx10529bd59e1364f3", "path": "pages/index/index?" + query}


def parking_service_launch(
    *,
    role: str,
    mchid: str,
    platform: str,
    openid: str,
    plate_number: str,
    plate_color: str,
    sub_mchid: Optional[str] = None,
) -> dict[str, Any]:
    """Build a parking enrollment jump for miniapp, h5 or app.

    Supply the trusted role and merchant IDs, payer OpenID and plate details.
    Unsupported combinations or malformed fields raise RequestError.
    """
    data = _merchant(role, mchid, sub_mchid)
    if (
        not printable(openid, 32)
        or not isinstance(plate_number, str)
        or len(plate_number) > 32
        or not re.fullmatch(
            "[京津冀晋蒙辽吉黑沪苏浙皖闽赣鲁豫鄂湘粤桂琼渝川贵云藏陕甘青宁新][A-Z][A-Z0-9]+[港澳警学挂领试超使]?",
            plate_number,
        )
        or plate_color not in ("BLUE", "YELLOW", "BLACK", "WHITE", "GREEN", "LIMEGREEN")
    ):
        raise RequestError("Invalid parking account or license plate")
    data.update(
        openid=openid,
        plate_number=plate_number,
        plate_color=plate_color,
        trade_scene="PARKING",
    )
    path = "/pages/auth-creditpay/auth-creditpay"
    if platform == "miniapp":
        return {"appId": "wxbcad394b3d99dac9", "path": path, "extraData": data}
    if platform in ("h5", "app"):
        return {
            "username" if platform == "h5" else "userName": "gh_518c42c65952",
            "path": path + "?" + _query(data),
        }
    raise RequestError("Invalid parking launch platform")


def is_parking_repayment_due(order: Union[Mapping[str, Any], BaseModel]) -> bool:
    """Check BPA repayment status after verifying order ownership, amount and currency."""
    data = order.model_dump(by_alias=True) if isinstance(order, BaseModel) else order
    return (
        data.get("trade_state") == "SUCCESS"
        and data.get("bank_type") == "BPA"
        and data.get("user_repaid") == "N"
    )


def parking_repayment_launch(
    *,
    role: str,
    mchid: str,
    platform: str,
    nonce_str: str,
    sub_mchid: Optional[str] = None,
    appid: Optional[str] = None,
    openid: Optional[str] = None,
    sub_appid: Optional[str] = None,
    sub_openid: Optional[str] = None,
) -> dict[str, Any]:
    """Prepare an eligible parking repayment jump with a fresh nonce.

    Native app launches require appid. Partners may pass sub_openid with
    sub_appid in place of openid. Invalid combinations raise RequestError.
    """
    data = _merchant(role, mchid, sub_mchid)
    if sub_mchid is not None:
        data["sub_mch_id"] = data.pop("sub_mchid")
    if not printable(nonce_str, 32):
        raise RequestError("Invalid parking repayment nonce")
    data["nonce_str"] = nonce_str
    if sub_appid is not None:
        if not sub_mchid or not app_id_valid(sub_appid):
            raise RequestError("Invalid parking repayment sub_appid")
        data["sub_appid"] = sub_appid
    if sub_openid is None and openid is not None and printable(openid, 32):
        data["openid"] = openid
    elif (
        openid is None
        and sub_appid
        and sub_openid is not None
        and printable(sub_openid, 32)
    ):
        data["sub_openid"] = sub_openid
    else:
        raise RequestError("Invalid repayment account combination")
    path = "pages/invest_list/invest_list"
    if platform == "miniapp" and appid is None:
        return {
            "appId": "wx5e73c65404eee268",
            "path": path,
            "extraData": {"appid": "wx5e73c65404eee268", **data},
        }
    if platform == "app" and appid is not None and app_id_valid(appid):
        return {
            "userName": "gh_5e259b7a73b1",
            "path": path + "?" + _query({"appid": appid, **data}),
        }
    raise RequestError("Invalid parking repayment platform or AppID")
