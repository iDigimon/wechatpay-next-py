"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerServiceAPI", "ServiceAPI"]


class PartnerServiceAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.score.parking.service 业务接口."""

    _client_type = PartnerClient

    async def enter(
        self, **fields: Unpack[req.PartnerParkingEntryCreateParams]
    ) -> res.ParkingEntry:
        """创建支付分停车入场，留存返回的入场 ID.

        POST /v3/vehicle/parking/parkings

        Args:
            **fields: PartnerParkingEntryCreateParams 请求字段。

        Returns:
            res.ParkingEntry，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.parking.entries.create", fields)

    async def query(
        self, **fields: Unpack[req.PartnerParkingServiceFindParams]
    ) -> res.ParkingService:
        """按用户与车牌查询支付分停车开通状态.

        GET /v3/vehicle/parking/services/find

        Args:
            **fields: PartnerParkingServiceFindParams 请求字段。

        Returns:
            res.ParkingService，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.parking.services.find", fields)


class ServiceAPI(Resource[Client]):
    """普通商户的 pay.score.parking.service 业务接口."""

    _client_type = Client

    async def enter(
        self, **fields: Unpack[req.ParkingEntryCreateParams]
    ) -> res.ParkingEntry:
        """创建支付分停车入场，留存返回的入场 ID.

        POST /v3/vehicle/parking/parkings

        Args:
            **fields: ParkingEntryCreateParams 请求字段。

        Returns:
            res.ParkingEntry，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.parking.entries.create", fields)

    async def query(
        self, **fields: Unpack[req.ParkingServiceFindParams]
    ) -> res.ParkingService:
        """按用户与车牌查询支付分停车开通状态.

        GET /v3/vehicle/parking/services/find

        Args:
            **fields: ParkingServiceFindParams 请求字段。

        Returns:
            res.ParkingService，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.parking.services.find", fields)
