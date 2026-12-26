"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMedInsOrdersAPI(Resource[AsyncExecutor]):
    """partner.med_ins.orders 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerMedicalOrderCreateByOpenidParams]
    ) -> res.PartnerMedicalOrder: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerMedicalOrderCreateBySubOpenidParams]
    ) -> res.PartnerMedicalOrder: ...
    async def create(
        self, **fields: Unpack[req.PartnerMedicalOrderCreateParams]
    ) -> res.PartnerMedicalOrder:
        """创建医保自费混合订单.

        POST /v3/med-ins/orders

        Args:
            **fields: PartnerMedicalOrderCreateParams 请求字段。

        Returns:
            res.PartnerMedicalOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.medical.orders.create", fields)

    @overload
    async def get(
        self, **fields: Unpack[req.PartnerMedicalOrderGetByMixTradeNoParams]
    ) -> res.PartnerMedicalOrder: ...
    @overload
    async def get(
        self, **fields: Unpack[req.PartnerMedicalOrderGetByOutTradeNoParams]
    ) -> res.PartnerMedicalOrder: ...
    async def get(
        self, **fields: Unpack[req.PartnerMedicalOrderGetParams]
    ) -> res.PartnerMedicalOrder:
        """按医保自费混合订单号查单或按下单方订单号查医保混合单.

        GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}
        GET /v3/med-ins/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: PartnerMedicalOrderGetParams 请求字段。

        Returns:
            res.PartnerMedicalOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "mix_trade_no" in fields:
            return await self._client._execute(
                "v3.partner.medical.orders.getByMixTradeNo", fields
            )
        return await self._client._execute(
            "v3.partner.medical.orders.getByOutTradeNo", fields
        )


class PartnerMedInsRefundsAPI(Resource[AsyncExecutor]):
    """partner.med_ins.refunds 资源."""

    async def notify(
        self, **fields: Unpack[req.PartnerMedicalRefundNotifyParams]
    ) -> None:
        """医保退款成功后主动同步结果.

        POST /v3/med-ins/refunds/notify

        Args:
            **fields: PartnerMedicalRefundNotifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.medical.refunds.notify", fields)


class PartnerMedInsAPI(Resource[AsyncExecutor]):
    """partner.med_ins 资源."""

    @cached_property
    def orders(self) -> PartnerMedInsOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault("orders", PartnerMedInsOrdersAPI(self._client))

    @cached_property
    def refunds(self) -> PartnerMedInsRefundsAPI:
        """访问 refunds 资源."""
        return self.__dict__.setdefault(
            "refunds", PartnerMedInsRefundsAPI(self._client)
        )
