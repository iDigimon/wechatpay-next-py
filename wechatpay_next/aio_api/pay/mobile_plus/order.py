"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI", "PartnerOrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 pay.mobile_plus.order 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.MobilePlusOrderCreateParams]
    ) -> res.MobilePlusOrderAcceptance:
        """提交高速手机+异步代扣，受理后用原单号查证.

        POST /v3/mobileplus/orders

        Args:
            **fields: MobilePlusOrderCreateParams 请求字段。

        Returns:
            res.MobilePlusOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.orders.create", fields)

    async def query(
        self, **fields: Unpack[req.MobilePlusOrderGetParams]
    ) -> res.MobilePlusOrder:
        """按商户订单号查询高速手机+代扣结果.

        GET /v3/mobileplus/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: MobilePlusOrderGetParams 请求字段。

        Returns:
            res.MobilePlusOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.orders.get", fields)


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.mobile_plus.order 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PartnerMobilePlusOrderCreateParams]
    ) -> res.PartnerMobilePlusOrderAcceptance:
        """提交高速手机+异步代扣，受理后用原单号查证.

        POST /v3/mobileplus/orders

        Args:
            **fields: PartnerMobilePlusOrderCreateParams 请求字段。

        Returns:
            res.PartnerMobilePlusOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.orders.create", fields
        )

    async def query(
        self, **fields: Unpack[req.PartnerMobilePlusOrderGetParams]
    ) -> res.PartnerMobilePlusOrder:
        """按商户订单号查询高速手机+代扣结果.

        GET /v3/mobileplus/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: PartnerMobilePlusOrderGetParams 请求字段。

        Returns:
            res.PartnerMobilePlusOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.mobilePlus.orders.get", fields)
