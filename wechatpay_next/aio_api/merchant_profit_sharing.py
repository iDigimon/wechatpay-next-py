"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantProfitSharingTransactionsAPI(Resource[AsyncExecutor]):
    """merchant.profit_sharing.transactions 资源."""

    async def amounts(
        self, **fields: Unpack[req.ProfitSharingRemainingParams]
    ) -> res.ProfitSharingRemaining:
        """查询订单剩余待分金额.

        GET /v3/profitsharing/transactions/{transaction_id}/amounts

        Args:
            **fields: ProfitSharingRemainingParams 请求字段。

        Returns:
            res.ProfitSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.remaining", fields)


class MerchantProfitSharingOrdersAPI(Resource[AsyncExecutor]):
    """merchant.profit_sharing.orders 资源."""

    async def get(
        self, **fields: Unpack[req.ProfitSharingGetParams]
    ) -> res.ProfitSharingOrder:
        """查询分账或解冻结果.

        GET /v3/profitsharing/orders/{out_order_no}

        Args:
            **fields: ProfitSharingGetParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.get", fields)

    async def create(
        self, **fields: Unpack[req.ProfitSharingCreateParams]
    ) -> res.ProfitSharingOrder:
        """按接收方明细请求分账.

        POST /v3/profitsharing/orders

        Args:
            **fields: ProfitSharingCreateParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.create", fields)

    async def unfreeze(
        self, **fields: Unpack[req.ProfitSharingUnfreezeParams]
    ) -> res.ProfitSharingOrder:
        """解冻订单剩余待分资金.

        POST /v3/profitsharing/orders/unfreeze

        Args:
            **fields: ProfitSharingUnfreezeParams 请求字段。

        Returns:
            res.ProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.unfreeze", fields)


class MerchantProfitSharingReceiversAPI(Resource[AsyncExecutor]):
    """merchant.profit_sharing.receivers 资源."""

    async def add(
        self, **fields: Unpack[req.ProfitSharingReceiverAddParams]
    ) -> res.ProfitSharingReceiverAddResponse:
        """添加分账接收方.

        POST /v3/profitsharing/receivers/add

        Args:
            **fields: ProfitSharingReceiverAddParams 请求字段。

        Returns:
            res.ProfitSharingReceiverAddResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.receivers.add", fields)

    async def delete(
        self, **fields: Unpack[req.ProfitSharingReceiverDeleteParams]
    ) -> res.ProfitSharingReceiverDeleteResponse:
        """删除分账接收方.

        POST /v3/profitsharing/receivers/delete

        Args:
            **fields: ProfitSharingReceiverDeleteParams 请求字段。

        Returns:
            res.ProfitSharingReceiverDeleteResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.receivers.delete", fields)


class MerchantProfitSharingReturnOrdersAPI(Resource[AsyncExecutor]):
    """merchant.profit_sharing.return_orders 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateByOrderIdParams]
    ) -> res.ProfitSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateByOutOrderNoParams]
    ) -> res.ProfitSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateParams]
    ) -> res.ProfitSharingReturn:
        """向商户号接收方申请分账回退.

        POST /v3/profitsharing/return-orders

        Args:
            **fields: ProfitSharingReturnCreateParams 请求字段。

        Returns:
            res.ProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.returns.create", fields)

    async def get(
        self, **fields: Unpack[req.ProfitSharingReturnGetParams]
    ) -> res.ProfitSharingReturn:
        """按商户回退单号和商户分账单号查询分账回退结果.

        GET /v3/profitsharing/return-orders/{out_return_no}

        Args:
            **fields: ProfitSharingReturnGetParams 请求字段。

        Returns:
            res.ProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.profitSharing.returns.get", fields)


class MerchantProfitSharingAPI(Resource[AsyncExecutor]):
    """merchant.profit_sharing 资源."""

    @cached_property
    def transactions(self) -> MerchantProfitSharingTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", MerchantProfitSharingTransactionsAPI(self._client)
        )

    @cached_property
    def orders(self) -> MerchantProfitSharingOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", MerchantProfitSharingOrdersAPI(self._client)
        )

    async def bills(
        self, **fields: Unpack[req.ProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，下载链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: ProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.bills.profitSharing", fields)

    @cached_property
    def receivers(self) -> MerchantProfitSharingReceiversAPI:
        """访问 receivers 资源."""
        return self.__dict__.setdefault(
            "receivers", MerchantProfitSharingReceiversAPI(self._client)
        )

    @cached_property
    def return_orders(self) -> MerchantProfitSharingReturnOrdersAPI:
        """访问 return_orders 资源."""
        return self.__dict__.setdefault(
            "return_orders", MerchantProfitSharingReturnOrdersAPI(self._client)
        )
