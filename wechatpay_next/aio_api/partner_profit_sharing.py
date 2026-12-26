"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerProfitSharingTransactionsAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing.transactions 资源."""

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
        return await self._client._execute("v3.partner.profitSharing.remaining", fields)


class PartnerProfitSharingOrdersAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing.orders 资源."""

    async def get(
        self, **fields: Unpack[req.PartnerProfitSharingGetParams]
    ) -> res.PartnerProfitSharingOrder:
        """查询分账或解冻结果.

        GET /v3/profitsharing/orders/{out_order_no}

        Args:
            **fields: PartnerProfitSharingGetParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.profitSharing.get", fields)

    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingCreateParams]
    ) -> res.PartnerProfitSharingOrder:
        """按接收方明细请求分账.

        POST /v3/profitsharing/orders

        Args:
            **fields: PartnerProfitSharingCreateParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.profitSharing.create", fields)

    async def unfreeze(
        self, **fields: Unpack[req.PartnerProfitSharingUnfreezeParams]
    ) -> res.PartnerProfitSharingOrder:
        """解冻订单剩余待分资金.

        POST /v3/profitsharing/orders/unfreeze

        Args:
            **fields: PartnerProfitSharingUnfreezeParams 请求字段。

        Returns:
            res.PartnerProfitSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.profitSharing.unfreeze", fields)


class PartnerProfitSharingBillsAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing.bills 资源."""

    async def __call__(
        self, **fields: Unpack[req.PartnerProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，下载链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: PartnerProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.bills.profitSharing", fields)

    async def ecommerce(
        self, **fields: Unpack[req.PartnerProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，限普通服务商，链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: PartnerProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.bills.profitSharing", fields
        )


class PartnerProfitSharingReceiversAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing.receivers 资源."""

    async def add(
        self, **fields: Unpack[req.PartnerProfitSharingReceiverAddParams]
    ) -> res.PartnerProfitSharingReceiverAddResponse:
        """为特约商户添加分账接收方.

        POST /v3/profitsharing/receivers/add

        Args:
            **fields: PartnerProfitSharingReceiverAddParams 请求字段。

        Returns:
            res.PartnerProfitSharingReceiverAddResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.profitSharing.receivers.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.PartnerProfitSharingReceiverDeleteParams]
    ) -> res.PartnerProfitSharingReceiverDeleteResponse:
        """为特约商户删除分账接收方.

        POST /v3/profitsharing/receivers/delete

        Args:
            **fields: PartnerProfitSharingReceiverDeleteParams 请求字段。

        Returns:
            res.PartnerProfitSharingReceiverDeleteResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.profitSharing.receivers.delete", fields
        )


class PartnerProfitSharingReturnOrdersAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing.return_orders 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateByOrderIdParams]
    ) -> res.PartnerProfitSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateByOutOrderNoParams]
    ) -> res.PartnerProfitSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateParams]
    ) -> res.PartnerProfitSharingReturn:
        """代特约商户向商户号接收方申请分账回退.

        POST /v3/profitsharing/return-orders

        Args:
            **fields: PartnerProfitSharingReturnCreateParams 请求字段。

        Returns:
            res.PartnerProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.profitSharing.returns.create", fields
        )

    async def get(
        self, **fields: Unpack[req.PartnerProfitSharingReturnGetParams]
    ) -> res.PartnerProfitSharingReturn:
        """按特约商户号及原商户单号查询分账回退结果.

        GET /v3/profitsharing/return-orders/{out_return_no}

        Args:
            **fields: PartnerProfitSharingReturnGetParams 请求字段。

        Returns:
            res.PartnerProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.profitSharing.returns.get", fields
        )


class PartnerProfitSharingAPI(Resource[AsyncExecutor]):
    """partner.profit_sharing 资源."""

    @cached_property
    def transactions(self) -> PartnerProfitSharingTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", PartnerProfitSharingTransactionsAPI(self._client)
        )

    async def merchant_configs(
        self, **fields: Unpack[req.ProfitSharingMaxRatioParams]
    ) -> res.ProfitSharingMaxRatio:
        """查询特约商户最大分账比例.

        GET /v3/profitsharing/merchant-configs/{sub_mchid}

        Args:
            **fields: ProfitSharingMaxRatioParams 请求字段。

        Returns:
            res.ProfitSharingMaxRatio，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.profitSharing.maxRatio", fields)

    @cached_property
    def orders(self) -> PartnerProfitSharingOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", PartnerProfitSharingOrdersAPI(self._client)
        )

    @cached_property
    def bills(self) -> PartnerProfitSharingBillsAPI:
        """访问 bills 资源."""
        return self.__dict__.setdefault(
            "bills", PartnerProfitSharingBillsAPI(self._client)
        )

    @cached_property
    def receivers(self) -> PartnerProfitSharingReceiversAPI:
        """访问 receivers 资源."""
        return self.__dict__.setdefault(
            "receivers", PartnerProfitSharingReceiversAPI(self._client)
        )

    @cached_property
    def return_orders(self) -> PartnerProfitSharingReturnOrdersAPI:
        """访问 return_orders 资源."""
        return self.__dict__.setdefault(
            "return_orders", PartnerProfitSharingReturnOrdersAPI(self._client)
        )
