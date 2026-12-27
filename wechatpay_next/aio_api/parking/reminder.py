"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerReminderAPI"]


class PartnerReminderAPI(Resource[PartnerClient]):
    """合作伙伴的 parking.reminder 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.entry", fields
        )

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
        return await self._client._aexecute("v3.partner.parking.reminders.exit", fields)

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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.extPayment", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.payment", fields
        )

    async def query_fee(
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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.queryFee", fields
        )

    async def query_parking_lot(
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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.getLot", fields
        )
