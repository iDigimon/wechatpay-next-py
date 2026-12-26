"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerFundsToOverseaTransactionsAPI(Resource[AsyncExecutor]):
    """partner.funds_to_oversea.transactions 资源."""

    async def available_abroad_amounts(
        self, **fields: Unpack[req.EcommerceOverseasRemainingParams]
    ) -> res.EcommerceOverseasRemaining:
        """按二级商户和微信支付订单号查询剩余可出境金额.

        GET /v3/funds-to-oversea/transactions/{transaction_id}/available_abroad_amounts

        Args:
            **fields: EcommerceOverseasRemainingParams 请求字段。

        Returns:
            res.EcommerceOverseasRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.overseas.remaining", fields
        )


class PartnerFundsToOverseaOrdersAPI(Resource[AsyncExecutor]):
    """partner.funds_to_oversea.orders 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceOverseasCreateParams]
    ) -> res.EcommerceOverseasOrder:
        """申请资金出境，受理后用原商户出境单号查询结果.

        POST /v3/funds-to-oversea/orders

        Args:
            **fields: EcommerceOverseasCreateParams 请求字段。

        Returns:
            res.EcommerceOverseasOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.overseas.create", fields
        )

    async def get(
        self, **fields: Unpack[req.EcommerceOverseasGetParams]
    ) -> res.EcommerceOverseasOrder:
        """按原商户出境单号、二级商户和微信支付订单号查询出境结果.

        GET /v3/funds-to-oversea/orders/{out_order_id}

        Args:
            **fields: EcommerceOverseasGetParams 请求字段。

        Returns:
            res.EcommerceOverseasOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.ecommerce.overseas.get", fields)


class PartnerFundsToOverseaAPI(Resource[AsyncExecutor]):
    """partner.funds_to_oversea 资源."""

    async def bill_download_url(
        self, **fields: Unpack[req.EcommerceExchangeBillParams]
    ) -> res.Bill:
        """申请资金出境购付汇账单.

        GET /v3/funds-to-oversea/bill-download-url

        Args:
            **fields: EcommerceExchangeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.bills.overseas", fields
        )

    @cached_property
    def transactions(self) -> PartnerFundsToOverseaTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", PartnerFundsToOverseaTransactionsAPI(self._client)
        )

    @cached_property
    def orders(self) -> PartnerFundsToOverseaOrdersAPI:
        """访问 orders 资源."""
        return self.__dict__.setdefault(
            "orders", PartnerFundsToOverseaOrdersAPI(self._client)
        )
