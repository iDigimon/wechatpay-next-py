"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI", "PartnerOrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 pay.score.parking.order 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.ParkingOrderCreateParams]
    ) -> res.ParkingOrderAcceptance:
        """提交异步停车扣费，核对原入场 ID 与受理状态.

        POST /v3/vehicle/transactions/parking

        Args:
            **fields: ParkingOrderCreateParams 请求字段。

        Returns:
            res.ParkingOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.parking.orders.create", fields)

    async def query(
        self, **fields: Unpack[req.ParkingOrderGetParams]
    ) -> res.ParkingOrder:
        """按商户订单号查停车扣费与垫资还款状态.

        GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}

        Args:
            **fields: ParkingOrderGetParams 请求字段。

        Returns:
            res.ParkingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.parking.orders.get", fields)


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.score.parking.order 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PartnerParkingOrderCreateParams]
    ) -> res.PartnerParkingOrderAcceptance:
        """提交异步停车扣费，核对原入场 ID 与受理状态.

        POST /v3/vehicle/transactions/parking

        Args:
            **fields: PartnerParkingOrderCreateParams 请求字段。

        Returns:
            res.PartnerParkingOrderAcceptance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.parking.orders.create", fields)

    async def query(
        self, **fields: Unpack[req.PartnerParkingOrderGetParams]
    ) -> res.PartnerParkingOrder:
        """按商户订单号查停车扣费与垫资还款状态.

        GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}

        Args:
            **fields: PartnerParkingOrderGetParams 请求字段。

        Returns:
            res.PartnerParkingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.parking.orders.get", fields)
