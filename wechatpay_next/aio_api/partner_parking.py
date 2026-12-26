"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerParkingRemindersApplicationAPI(Resource[AsyncExecutor]):
    """partner.parking.reminders.application 资源."""

    async def create(
        self, **fields: Unpack[req.ParkingReminderCreateParams]
    ) -> res.ParkingReminderCreated:
        """提交停车场进件申请.

        POST /v3/parking/reminders/application

        Args:
            **fields: ParkingReminderCreateParams 请求字段。

        Returns:
            res.ParkingReminderCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.applications.create", fields
        )

    async def query(
        self, **fields: Unpack[req.ParkingReminderGetParams]
    ) -> res.ParkingReminderDetail:
        """按审核单号和商户停车场编号查询申请.

        GET /v3/parking/reminders/application/query

        Args:
            **fields: ParkingReminderGetParams 请求字段。

        Returns:
            res.ParkingReminderDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.applications.get", fields
        )

    async def withdraw(
        self, **fields: Unpack[req.ParkingReminderWithdrawParams]
    ) -> res.ParkingReminderAccepted:
        """撤回停车场进件申请.

        POST /v3/parking/reminders/application/withdraw

        Args:
            **fields: ParkingReminderWithdrawParams 请求字段。

        Returns:
            res.ParkingReminderAccepted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.applications.withdraw", fields
        )


class PartnerParkingRemindersApplicationsAPI(Resource[AsyncExecutor]):
    """partner.parking.reminders.applications 资源."""

    async def list(
        self, **fields: Unpack[req.ParkingReminderListParams]
    ) -> res.ParkingReminderPage:
        """按商户停车场编号查询进件记录.

        GET /v3/parking/reminders/applications

        Args:
            **fields: ParkingReminderListParams 请求字段。

        Returns:
            res.ParkingReminderPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.applications.list", fields
        )


class PartnerParkingRemindersAPI(Resource[AsyncExecutor]):
    """partner.parking.reminders 资源."""

    @cached_property
    def application(self) -> PartnerParkingRemindersApplicationAPI:
        """访问 application 资源."""
        return self.__dict__.setdefault(
            "application", PartnerParkingRemindersApplicationAPI(self._client)
        )

    @cached_property
    def applications(self) -> PartnerParkingRemindersApplicationsAPI:
        """访问 applications 资源."""
        return self.__dict__.setdefault(
            "applications", PartnerParkingRemindersApplicationsAPI(self._client)
        )

    async def entry(
        self, **fields: Unpack[req.ParkingReminderEntryParams]
    ) -> res.ParkingReminderEntered:
        """同步车辆入场并获取微信停车单号.

        POST /v3/parking/reminders/entry

        Args:
            **fields: ParkingReminderEntryParams 请求字段。

        Returns:
            res.ParkingReminderEntered，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.parking.reminders.entry", fields)

    async def exit(
        self, **fields: Unpack[req.ParkingReminderExitParams]
    ) -> res.ParkingReminderAccepted:
        """同步车辆离场，可一并同步微信支付结果.

        POST /v3/parking/reminders/exit

        Args:
            **fields: ParkingReminderExitParams 请求字段。

        Returns:
            res.ParkingReminderAccepted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.parking.reminders.exit", fields)

    async def payment(
        self, **fields: Unpack[req.ParkingReminderPaymentParams]
    ) -> res.ParkingReminderAccepted:
        """同步微信支付缴费结果.

        POST /v3/parking/reminders/payment

        Args:
            **fields: ParkingReminderPaymentParams 请求字段。

        Returns:
            res.ParkingReminderAccepted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.payment", fields
        )

    async def ext_payment(
        self, **fields: Unpack[req.ParkingReminderExtPaymentParams]
    ) -> res.ParkingReminderAccepted:
        """同步月卡等非临停费用.

        POST /v3/parking/reminders/ext-payment

        Args:
            **fields: ParkingReminderExtPaymentParams 请求字段。

        Returns:
            res.ParkingReminderAccepted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.extPayment", fields
        )

    async def parking_lot(
        self, **fields: Unpack[req.ParkingReminderLotGetParams]
    ) -> res.ParkingReminderLotDetail:
        """按商户或微信停车场编号查询启用情况.

        GET /v3/parking/reminders/parking-lot

        Args:
            **fields: ParkingReminderLotGetParams 请求字段。

        Returns:
            res.ParkingReminderLotDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.getLot", fields
        )

    async def parking_fee(
        self, **fields: Unpack[req.ParkingReminderFeeParams]
    ) -> res.ParkingReminderFee:
        """主动查询停车费用和当前状态.

        POST /v3/parking/reminders/parking-fee

        Args:
            **fields: ParkingReminderFeeParams 请求字段。

        Returns:
            res.ParkingReminderFee，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.parking.reminders.queryFee", fields
        )


class PartnerParkingAPI(Resource[AsyncExecutor]):
    """partner.parking 资源."""

    @cached_property
    def reminders(self) -> PartnerParkingRemindersAPI:
        """访问 reminders 资源."""
        return self.__dict__.setdefault(
            "reminders", PartnerParkingRemindersAPI(self._client)
        )
