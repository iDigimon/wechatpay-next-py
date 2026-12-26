"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerPayScorePartnerServiceOrderAPI(Resource[AsyncExecutor]):
    """partner.pay_score.partner.service_order 资源."""

    async def create(
        self, **fields: Unpack[req.PartnerPayScoreOrderCreateParams]
    ) -> res.PartnerPayScoreOrderCreated:
        """创建支付分订单并获取确认页凭证.

        POST /v3/payscore/partner/serviceorder

        Args:
            **fields: PartnerPayScoreOrderCreateParams 请求字段。

        Returns:
            res.PartnerPayScoreOrderCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.orders.create", fields)

    @overload
    async def get(
        self, **fields: Unpack[req.PartnerPayScoreOrderGetByOutOrderNoParams]
    ) -> res.PartnerPayScoreOrderDetail: ...
    @overload
    async def get(
        self, **fields: Unpack[req.PartnerPayScoreOrderGetByQueryIdParams]
    ) -> res.PartnerPayScoreOrderDetail: ...
    async def get(
        self, **fields: Unpack[req.PartnerPayScoreOrderGetParams]
    ) -> res.PartnerPayScoreOrderDetail:
        """按商户服务订单号或确认页查单 ID 查询支付分订单.

        GET /v3/payscore/partner/serviceorder

        Args:
            **fields: PartnerPayScoreOrderGetParams 请求字段。

        Returns:
            res.PartnerPayScoreOrderDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.orders.get", fields)

    async def cancel(
        self, **fields: Unpack[req.PartnerPayScoreOrderCancelParams]
    ) -> None:
        """取消未完成的支付分订单.

        POST /v3/payscore/partner/serviceorder/{out_order_no}/cancel

        Args:
            **fields: PartnerPayScoreOrderCancelParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.orders.cancel", fields)

    async def complete(
        self, **fields: Unpack[req.PartnerPayScoreOrderCompleteParams]
    ) -> None:
        """完结支付分订单并按实际明细收款.

        POST /v3/payscore/partner/serviceorder/{out_order_no}/complete

        Args:
            **fields: PartnerPayScoreOrderCompleteParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.payScore.orders.complete", fields
        )

    async def modify(
        self, **fields: Unpack[req.PartnerPayScoreOrderModifyParams]
    ) -> None:
        """下调待支付的支付分订单金额.

        POST /v3/payscore/partner/serviceorder/{out_order_no}/modify

        Args:
            **fields: PartnerPayScoreOrderModifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.orders.modify", fields)

    async def sync(self, **fields: Unpack[req.PartnerPayScoreOrderSyncParams]) -> None:
        """同步已在其他渠道收款的支付分订单.

        POST /v3/payscore/partner/serviceorder/{out_order_no}/sync

        Args:
            **fields: PartnerPayScoreOrderSyncParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.orders.sync", fields)


class PartnerPayScorePartnerAPI(Resource[AsyncExecutor]):
    """partner.pay_score.partner 资源."""

    @cached_property
    def service_order(self) -> PartnerPayScorePartnerServiceOrderAPI:
        """访问 service_order 资源."""
        return self.__dict__.setdefault(
            "service_order", PartnerPayScorePartnerServiceOrderAPI(self._client)
        )


class PartnerPayScoreAPI(Resource[AsyncExecutor]):
    """partner.pay_score 资源."""

    @cached_property
    def partner(self) -> PartnerPayScorePartnerAPI:
        """访问 partner 资源."""
        return self.__dict__.setdefault(
            "partner", PartnerPayScorePartnerAPI(self._client)
        )
