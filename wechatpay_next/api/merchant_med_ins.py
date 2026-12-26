"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import Executor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantMedInsOrdersAPI(Resource[Executor]):
    """merchant.med_ins.orders 资源."""

    def create(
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
        return self._client._execute("v3.medical.orders.create", fields)

    @overload
    def get(
        self, **fields: Unpack[req.MedicalOrderGetByMixTradeNoParams]
    ) -> res.MedicalOrder: ...
    @overload
    def get(
        self, **fields: Unpack[req.MedicalOrderGetByOutTradeNoParams]
    ) -> res.MedicalOrder: ...
    def get(self, **fields: Unpack[req.MedicalOrderGetParams]) -> res.MedicalOrder:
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
            return self._client._execute("v3.medical.orders.getByMixTradeNo", fields)
        return self._client._execute("v3.medical.orders.getByOutTradeNo", fields)


class MerchantMedInsRefundsAPI(Resource[Executor]):
    """merchant.med_ins.refunds 资源."""

    def notify(self, **fields: Unpack[req.MedicalRefundNotifyParams]) -> None:
        """医保退款成功后主动同步结果.

        POST /v3/med-ins/refunds/notify

        Args:
            **fields: MedicalRefundNotifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.medical.refunds.notify", fields)


class MerchantMedInsAPI(Resource[Executor]):
    """merchant.med_ins 资源."""

    @cached_property
    def orders(self) -> MerchantMedInsOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault("orders", MerchantMedInsOrdersAPI(self._client))

    @cached_property
    def refunds(self) -> MerchantMedInsRefundsAPI:
        """访问 refunds 资源."""
        return self.__dict__.setdefault(
            "refunds", MerchantMedInsRefundsAPI(self._client)
        )
