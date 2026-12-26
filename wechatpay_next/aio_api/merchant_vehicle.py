"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantVehicleParkingParkingsAPI(Resource[AsyncExecutor]):
    """merchant.vehicle.parking.parkings 资源."""

    async def create(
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
        return await self._client._execute("v3.parking.entries.create", fields)


class MerchantVehicleParkingServicesAPI(Resource[AsyncExecutor]):
    """merchant.vehicle.parking.services 资源."""

    async def find(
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
        return await self._client._execute("v3.parking.services.find", fields)


class MerchantVehicleParkingAPI(Resource[AsyncExecutor]):
    """merchant.vehicle.parking 资源."""

    @cached_property
    def parkings(self) -> MerchantVehicleParkingParkingsAPI:
        """访问 parkings 资源."""
        return self.__dict__.setdefault(
            "parkings", MerchantVehicleParkingParkingsAPI(self._client)
        )

    @cached_property
    def services(self) -> MerchantVehicleParkingServicesAPI:
        """访问 services 资源."""
        return self.__dict__.setdefault(
            "services", MerchantVehicleParkingServicesAPI(self._client)
        )


class MerchantVehicleTransactionsAPI(Resource[AsyncExecutor]):
    """merchant.vehicle.transactions 资源."""

    async def get(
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
        return await self._client._execute("v3.parking.orders.get", fields)

    async def parking(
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
        return await self._client._execute("v3.parking.orders.create", fields)


class MerchantVehicleAPI(Resource[AsyncExecutor]):
    """merchant.vehicle 资源."""

    @cached_property
    def parking(self) -> MerchantVehicleParkingAPI:
        """访问 parking 资源."""
        return self.__dict__.setdefault(
            "parking", MerchantVehicleParkingAPI(self._client)
        )

    @cached_property
    def transactions(self) -> MerchantVehicleTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", MerchantVehicleTransactionsAPI(self._client)
        )
