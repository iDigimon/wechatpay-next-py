"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI", "PartnerOrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 medical.order 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.MedicalOrderCreateParams]
    ) -> res.MedicalOrder:
        """创建医保自费混合订单.

        POST /v3/med-ins/orders

        Args:
            **fields: MedicalOrderCreateParams 请求字段。

        Returns:
            res.MedicalOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.medical.orders.create", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.MedicalOrderGetByMixTradeNoParams]
    ) -> res.MedicalOrder: ...
    @overload
    async def query(
        self, **fields: Unpack[req.MedicalOrderGetByOutTradeNoParams]
    ) -> res.MedicalOrder: ...
    async def query(
        self, **fields: Unpack[req.MedicalOrderGetParams]
    ) -> res.MedicalOrder:
        """按医保自费混合订单号查单或按下单方订单号查医保混合单.

        GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}
        GET /v3/med-ins/orders/out-trade-no/{out_trade_no}

        Args:
            **fields: MedicalOrderGetParams 请求字段。

        Returns:
            res.MedicalOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "mix_trade_no" in fields:
            return await self._client._aexecute(
                "v3.medical.orders.getByMixTradeNo", fields
            )
        return await self._client._aexecute("v3.medical.orders.getByOutTradeNo", fields)


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 medical.order 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute("v3.partner.medical.orders.create", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.PartnerMedicalOrderGetByMixTradeNoParams]
    ) -> res.PartnerMedicalOrder: ...
    @overload
    async def query(
        self, **fields: Unpack[req.PartnerMedicalOrderGetByOutTradeNoParams]
    ) -> res.PartnerMedicalOrder: ...
    async def query(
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
            return await self._client._aexecute(
                "v3.partner.medical.orders.getByMixTradeNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.medical.orders.getByOutTradeNo", fields
        )
