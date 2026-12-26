"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerVehicleParkingParkingsAPI(Resource[AsyncExecutor]):
    """partner.vehicle.parking.parkings 资源."""

    async def create(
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
        return await self._client._execute("v3.partner.parking.entries.create", fields)


class PartnerVehicleParkingServicesAPI(Resource[AsyncExecutor]):
    """partner.vehicle.parking.services 资源."""

    async def find(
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
        return await self._client._execute("v3.partner.parking.services.find", fields)


class PartnerVehicleParkingAPI(Resource[AsyncExecutor]):
    """partner.vehicle.parking 资源."""

    @cached_property
    def parkings(self) -> PartnerVehicleParkingParkingsAPI:
        """访问 parkings 资源."""
        return self.__dict__.setdefault(
            "parkings", PartnerVehicleParkingParkingsAPI(self._client)
        )

    @cached_property
    def services(self) -> PartnerVehicleParkingServicesAPI:
        """访问 services 资源."""
        return self.__dict__.setdefault(
            "services", PartnerVehicleParkingServicesAPI(self._client)
        )


class PartnerVehicleTransactionsAPI(Resource[AsyncExecutor]):
    """partner.vehicle.transactions 资源."""

    async def get(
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
        return await self._client._execute("v3.partner.parking.orders.get", fields)

    async def parking(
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
        return await self._client._execute("v3.partner.parking.orders.create", fields)


class PartnerVehicleAPI(Resource[AsyncExecutor]):
    """partner.vehicle 资源."""

    @cached_property
    def parking(self) -> PartnerVehicleParkingAPI:
        """访问 parking 资源."""
        return self.__dict__.setdefault(
            "parking", PartnerVehicleParkingAPI(self._client)
        )

    @cached_property
    def transactions(self) -> PartnerVehicleTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", PartnerVehicleTransactionsAPI(self._client)
        )
