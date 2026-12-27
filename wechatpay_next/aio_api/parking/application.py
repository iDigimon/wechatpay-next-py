"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerApplicationAPI"]


class PartnerApplicationAPI(Resource[PartnerClient]):
    """合作伙伴的 parking.application 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.applications.create", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.applications.list", fields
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
        return await self._client._aexecute(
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
        return await self._client._aexecute(
            "v3.partner.parking.reminders.applications.withdraw", fields
        )
