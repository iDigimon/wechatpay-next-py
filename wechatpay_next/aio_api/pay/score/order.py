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
    """普通商户的 pay.score.order 业务接口."""

    _client_type = Client

    async def cancel(
        self, **fields: Unpack[req.PayScoreOrderCancelParams]
    ) -> res.PayScoreOrderCanceled:
        """取消未完成的支付分订单.

        POST /v3/payscore/serviceorder/{out_order_no}/cancel

        Args:
            **fields: PayScoreOrderCancelParams 请求字段。

        Returns:
            res.PayScoreOrderCanceled，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.cancel", fields)

    async def complete(
        self, **fields: Unpack[req.PayScoreOrderCompleteParams]
    ) -> res.PayScoreOrderCompleted:
        """完结支付分订单并按实际明细收款.

        POST /v3/payscore/serviceorder/{out_order_no}/complete

        Args:
            **fields: PayScoreOrderCompleteParams 请求字段。

        Returns:
            res.PayScoreOrderCompleted，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.complete", fields)

    async def create(
        self, **fields: Unpack[req.PayScoreOrderCreateParams]
    ) -> res.PayScoreOrderCreated:
        """创建支付分订单并获取确认页凭证.

        POST /v3/payscore/serviceorder

        Args:
            **fields: PayScoreOrderCreateParams 请求字段。

        Returns:
            res.PayScoreOrderCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.create", fields)

    async def modify(
        self, **fields: Unpack[req.PayScoreOrderModifyParams]
    ) -> res.PayScoreOrderModified:
        """下调待支付的支付分订单金额.

        POST /v3/payscore/serviceorder/{out_order_no}/modify

        Args:
            **fields: PayScoreOrderModifyParams 请求字段。

        Returns:
            res.PayScoreOrderModified，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.modify", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.PayScoreOrderGetByOutOrderNoParams]
    ) -> res.PayScoreOrderDetail: ...
    @overload
    async def query(
        self, **fields: Unpack[req.PayScoreOrderGetByQueryIdParams]
    ) -> res.PayScoreOrderDetail: ...
    async def query(
        self, **fields: Unpack[req.PayScoreOrderGetParams]
    ) -> res.PayScoreOrderDetail:
        """按商户服务订单号或确认页查单 ID 查询支付分订单.

        GET /v3/payscore/serviceorder

        Args:
            **fields: PayScoreOrderGetParams 请求字段。

        Returns:
            res.PayScoreOrderDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.get", fields)

    async def sync(
        self, **fields: Unpack[req.PayScoreOrderSyncParams]
    ) -> res.PayScoreOrderSynced:
        """同步已在其他渠道收款的支付分订单.

        POST /v3/payscore/serviceorder/{out_order_no}/sync

        Args:
            **fields: PayScoreOrderSyncParams 请求字段。

        Returns:
            res.PayScoreOrderSynced，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.orders.sync", fields)


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.score.order 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute("v3.partner.payScore.orders.cancel", fields)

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
        return await self._client._aexecute(
            "v3.partner.payScore.orders.complete", fields
        )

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
        return await self._client._aexecute("v3.partner.payScore.orders.create", fields)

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
        return await self._client._aexecute("v3.partner.payScore.orders.modify", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.PartnerPayScoreOrderGetByOutOrderNoParams]
    ) -> res.PartnerPayScoreOrderDetail: ...
    @overload
    async def query(
        self, **fields: Unpack[req.PartnerPayScoreOrderGetByQueryIdParams]
    ) -> res.PartnerPayScoreOrderDetail: ...
    async def query(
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
        return await self._client._aexecute("v3.partner.payScore.orders.get", fields)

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
        return await self._client._aexecute("v3.partner.payScore.orders.sync", fields)
