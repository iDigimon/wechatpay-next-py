"""本地生成微信支付 V2 调起参数，不执行浏览器跳转或发起交易."""

import re
import secrets
import time
from typing import Any, Literal, Optional, Union
from urllib.parse import quote

from ._protocol import Credentials, Fields, Grants, Result, sign, verify
from ._request import check, query, validate
from ._rules import ENTRUST
from .models import (
    ContractOrderResponse,
    PreEntrustWebResponse,
    SendMiniProgramHbResponse,
)

PaymentChannel = Literal["app", "jsapi", "miniapp"]


def _encode(value):
    return quote(value, safe="~()*!.'-")


def _checked(c: Credentials, result: Result, algorithm: str) -> Fields:
    check(isinstance(result, Result))
    d = result.model_dump()
    check(all(isinstance(v, str) for v in d.values()))
    verify(d, c.key, algorithm)
    check(
        d.get("appid") == c.app_id
        and d.get("mch_id") == c.mch_id
        and d.get("return_code") == d.get("result_code") == "SUCCESS"
        and 0 < len(d.get("nonce_str", "").strip()) <= 32
        and "sub_appid" not in d
        and "sub_mch_id" not in d
    )
    return d


class Papay:
    """委托代扣纯签约调起."""

    def __init__(self, config: Credentials):
        """绑定商户配置."""
        self._config = config

    def _entrust(self, fields, jsapi):
        c = self._config
        extra = (
            {"plan_id": "int32", "return_web?": "one"} if jsapi else {"outerid?": 65535}
        )
        data = validate({**ENTRUST, **extra}, fields)
        check(all(not re.search(r"[\U00010000-\U0010ffff]", v) for v in data.values()))
        data.update(appid=c.app_id, mch_id=c.mch_id, timestamp=str(int(time.time())))
        if jsapi:
            data["version"] = "1.0"
        data["sign"] = sign(data, c.key)
        return data

    def jsapi(
        self,
        *,
        plan_id: int,
        contract_code: str,
        request_serial: Union[int, str],
        contract_display_account: str,
        notify_url: str,
        return_web: Optional[Literal[1]] = None,
    ) -> str:
        """用模板 ID、协议号、流水号、账户和通知地址生成公众号纯签约 URL."""
        d = dict(
            plan_id=plan_id,
            contract_code=contract_code,
            request_serial=request_serial,
            contract_display_account=contract_display_account,
            notify_url=notify_url,
        )
        if return_web is not None:
            d["return_web"] = return_web
        return "https://api.mch.weixin.qq.com/papay/entrustweb?" + query(
            self._entrust(d, True)
        )

    def miniapp(
        self,
        *,
        plan_id: str,
        contract_code: str,
        request_serial: Union[int, str],
        contract_display_account: str,
        notify_url: str,
        outerid: Optional[str] = None,
    ) -> dict[str, Any]:
        """生成小程序签约调起参数，签名后对通知 URL 编码一次."""
        d = dict(
            plan_id=plan_id,
            contract_code=contract_code,
            request_serial=request_serial,
            contract_display_account=contract_display_account,
            notify_url=notify_url,
        )
        if outerid is not None:
            d["outerid"] = outerid
        data = self._entrust(d, False)
        serial = int(data["request_serial"])
        return {
            "appId": "wxbd687630cd02ce1d",
            "path": "pages/index/index",
            "extraData": {
                **data,
                "timestamp": int(data["timestamp"]),
                "notify_url": _encode(notify_url),
                "request_serial": serial if serial < 2**53 else str(serial),
            },
        }

    def _ticket(self, result):
        d = _checked(self._config, result, self._config.sign_type or "MD5")
        check(0 < len(d.get("pre_entrustweb_id", "").strip()) <= 128)
        return d

    def app(self, result: PreEntrustWebResponse) -> dict[str, Any]:
        """复核预签约响应并生成 WXLaunchMiniProgram 调起参数."""
        d = self._ticket(result)
        check(
            0 < len(d.get("miniprogram_username", "").strip()) <= 32
            and 0 < len(d.get("miniprogram_path", "").strip()) <= 256
        )
        return {
            "userName": d["miniprogram_username"],
            "path": d["miniprogram_path"],
            "miniprogramType": 0,
        }

    def legacy_app(
        self, result: PreEntrustWebResponse, platform: Literal["ios", "android"]
    ) -> dict[str, Any]:
        """生成存量 OpenBusinessWebview 调起参数，按平台返回票据字段."""
        check(platform in ("ios", "android"))
        return {
            "businessType": 12,
            "queryInfoDic" if platform == "ios" else "queryInfo": {
                "pre_entrustweb_id": self._ticket(result)["pre_entrustweb_id"]
            },
        }


class Frontend:
    """V2 普通支付、支付分、商家券、签约和红包调起."""

    def __init__(self, config: Credentials, grants: Grants):
        """绑定商户身份及当前客户端的红包凭据."""
        self._config = config
        self._grants = grants
        self.papay = Papay(config)

    def _payment(self, channel, prepay, app_id, mch_id, algorithm):
        check(channel in ("app", "jsapi", "miniapp"))
        validate({"prepay_id": "prepay"}, {"prepay_id": prepay})
        timestamp = str(int(time.time()))
        nonce = secrets.token_hex(16)
        if channel == "app":
            d = {
                "appid": app_id,
                "partnerid": mch_id,
                "prepayid": prepay,
                "package": "Sign=WXPay",
                "noncestr": nonce,
                "timestamp": timestamp,
            }
            return {**d, "sign": sign(d, self._config.key, algorithm)}
        d = {
            "appId": app_id,
            "timeStamp": timestamp,
            "nonceStr": nonce,
            "package": "prepay_id=" + prepay,
            "signType": algorithm,
        }
        d["paySign"] = sign(d, self._config.key, algorithm)
        if channel == "miniapp":
            del d["appId"]
        return d

    def payment(
        self,
        *,
        channel: PaymentChannel,
        prepay_id: str,
        sub_appid: Optional[str] = None,
        sub_mch_id: Optional[str] = None,
    ) -> Fields:
        """使用统一下单的预支付标识调起支付，服务商 APP 调起可传子商户号."""
        c = self._config
        if sub_appid is not None:
            validate({"app": "app"}, {"app": sub_appid})
            check(channel != "app" or sub_mch_id is not None)
        if sub_mch_id is not None:
            check(channel == "app")
            validate({"mch": "merchant"}, {"mch": sub_mch_id})
        return self._payment(
            channel,
            prepay_id,
            sub_appid or c.app_id,
            sub_mch_id or c.mch_id,
            c.sign_type or "MD5",
        )

    def contract_payment(
        self, *, channel: PaymentChannel, order: ContractOrderResponse
    ) -> Fields:
        """按固定算法复核完整签约订单，签约受理成功后生成匹配渠道的参数."""
        c = self._config
        d = _checked(c, order, "MD5")
        check(
            d.get("contract_result_code") == "SUCCESS"
            and d.get("trade_type") == ("APP" if channel == "app" else "JSAPI")
            and d.get("out_trade_no")
            and d.get("contract_appid", c.app_id) == c.app_id
            and d.get("contract_mchid", c.mch_id) == c.mch_id
        )
        return self._payment(channel, d.get("prepay_id"), c.app_id, c.mch_id, "MD5")

    def red_packet(self, result: SendMiniProgramHbResponse) -> Fields:
        """由本客户端的原始小程序红包发放响应生成领取参数."""
        c = self._config
        package = self._grants.get(result, "package")
        d = {
            "timeStamp": str(int(time.time())),
            "nonceStr": secrets.token_hex(16),
            "package": _encode(package),
        }
        return {
            **d,
            "signType": "MD5",
            "paySign": sign({"appId": c.app_id, **d}, c.key).lower(),
        }

    def score_detail(
        self,
        *,
        channel: Literal["jsapi", "app", "miniapp", "miniapp_legacy"],
        service_id: str,
        out_order_no: str,
    ) -> dict[str, Any]:
        """用服务 ID 和商户服务订单号生成支付分详情页调起参数."""
        check(channel in ("jsapi", "app", "miniapp", "miniapp_legacy"))
        c = self._config
        data = validate(
            {"service_id": "service", "out_order_no": "pap_order"},
            {"service_id": service_id, "out_order_no": out_order_no},
        )
        d = {
            "mch_id": c.mch_id,
            **data,
            "timestamp": str(int(time.time())),
            "nonce_str": secrets.token_hex(16),
            "sign_type": "HMAC-SHA256",
        }
        d["sign"] = sign(d, c.key, "HMAC-SHA256")
        if channel == "miniapp_legacy":
            return {
                "appId": "wxd8f3793ea3b935b8",
                "path": "pages/record/detail",
                "extraData": d,
            }
        business = {"businessType": "wxpayScoreDetail"}
        if channel == "miniapp":
            return {**business, "extraData": d}
        url = "&".join(k + "=" + _encode(v) for k, v in d.items())
        if channel == "app":
            return {**business, "query": url, "extInfo": '{"miniProgramType":0}'}
        return {**business, "queryString": url}

    def coupon_plugin(self, *, coupons: list[Fields]) -> dict[str, Any]:
        """生成至多十张商家券的小程序发券插件参数，拒绝重复请求."""
        c = self._config
        check(
            len(c.mch_id) <= 15
            and isinstance(coupons, list)
            and 1 <= len(coupons) <= 10
        )
        data = []
        seen = set()
        fields = {"send_coupon_merchant": c.mch_id}
        for i, row in enumerate(coupons):
            d = validate(
                {
                    "stock_id": 20,
                    "out_request_no": 64,
                    "coupon_code?": 128,
                    "customize_send_time?": "iso",
                    "create_coupon_merchant?": "merchant",
                },
                row,
            )
            key = (d["stock_id"], d["out_request_no"])
            check(
                key not in seen
                and re.fullmatch("[A-Za-z0-9_|*-]+", key[1])
                and len(d.get("create_coupon_merchant", "")) <= 15
            )
            seen.add(key)
            data.append(d)
            fields.update({k + str(i): v for k, v in d.items()})
        return {
            "send_coupon_merchant": c.mch_id,
            "send_coupon_params": data,
            "sign": sign(fields, c.key, "HMAC-SHA256"),
        }

    def coupon_url(
        self,
        *,
        stock_id: str,
        out_request_no: str,
        open_id: str,
        coupon_code: Optional[str] = None,
        customize_send_time: Optional[str] = None,
    ) -> str:
        """生成商家券 H5 领取链接，领取时间仅参与 URL 拼装."""
        c = self._config
        check(len(c.mch_id) <= 15)
        data = validate(
            {"stock_id": 20, "out_request_no": "code", "open_id": 128},
            {
                "stock_id": stock_id,
                "out_request_no": out_request_no,
                "open_id": open_id,
            },
        )
        if coupon_code is not None:
            data.update(validate({"coupon_code": 128}, {"coupon_code": coupon_code}))
        data["send_coupon_merchant"] = c.mch_id
        data["sign"] = sign(data, c.key, "HMAC-SHA256")
        if customize_send_time is not None:
            data.update(
                validate(
                    {"customize_send_time0": "iso"},
                    {"customize_send_time0": customize_send_time},
                )
            )
        return (
            "https://action.weixin.qq.com/busifavor/getcouponinfo?"
            + "&".join(k + "=" + _encode(v) for k, v in data.items())
            + "#wechat_pay&wechat_redirect"
        )
