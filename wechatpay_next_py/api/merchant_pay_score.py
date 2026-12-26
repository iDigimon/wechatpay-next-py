"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import Executor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantPayScoreServiceOrderAPI(Resource[Executor]):
    """merchant.pay_score.service_order 资源."""

    def create(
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
        return self._client._execute("v3.payScore.orders.create", fields)

    @overload
    def get(
        self, **fields: Unpack[req.PayScoreOrderGetByOutOrderNoParams]
    ) -> res.PayScoreOrderDetail: ...
    @overload
    def get(
        self, **fields: Unpack[req.PayScoreOrderGetByQueryIdParams]
    ) -> res.PayScoreOrderDetail: ...
    def get(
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
        return self._client._execute("v3.payScore.orders.get", fields)

    def cancel(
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
        return self._client._execute("v3.payScore.orders.cancel", fields)

    def complete(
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
        return self._client._execute("v3.payScore.orders.complete", fields)

    def modify(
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
        return self._client._execute("v3.payScore.orders.modify", fields)

    def sync(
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
        return self._client._execute("v3.payScore.orders.sync", fields)


class MerchantPayScoreAPI(Resource[Executor]):
    """merchant.pay_score 资源."""

    @cached_property
    def service_order(self) -> MerchantPayScoreServiceOrderAPI:
        """访问 service_order 资源."""
        return self.__dict__.setdefault(
            "service_order", MerchantPayScoreServiceOrderAPI(self._client)
        )
