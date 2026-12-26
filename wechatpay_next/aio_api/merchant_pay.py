"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import Union, overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantPayTransactionsAPI(Resource[AsyncExecutor]):
    """merchant.pay.transactions 资源."""

    @overload
    async def __call__(
        self, **fields: Unpack[req.TransactionGetByOutTradeNoParams]
    ) -> res.Transaction: ...
    @overload
    async def __call__(
        self, **fields: Unpack[req.TransactionGetByTransactionIdParams]
    ) -> res.TransactionById: ...
    async def __call__(
        self, **fields: Unpack[req.TransactionGetParams]
    ) -> Union[res.Transaction, res.TransactionById]:
        """按商户订单号查单或按微信支付订单号查单.

        GET /v3/pay/transactions/out-trade-no/{out_trade_no}
        GET /v3/pay/transactions/id/{transaction_id}

        Args:
            **fields: TransactionGetParams 请求字段。

        Returns:
            Union[res.Transaction, res.TransactionById]，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_trade_no" in fields:
            return await self._client._execute(
                "v3.transactions.getByOutTradeNo", fields
            )
        return await self._client._execute("v3.transactions.getByTransactionId", fields)

    async def close(self, **fields: Unpack[req.TransactionCloseParams]) -> None:
        """关闭未支付订单.

        POST /v3/pay/transactions/out-trade-no/{out_trade_no}/close

        Args:
            **fields: TransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transactions.close", fields)

    async def native(
        self, **fields: Unpack[req.NativePrepayParams]
    ) -> res.NativePrepayResponse:
        """Native 下单，获取二维码链接.

        POST /v3/pay/transactions/native

        Args:
            **fields: NativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transaction.native", fields)

    async def jsapi(
        self, **fields: Unpack[req.JsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """JSAPI 或小程序下单，获取预支付标识.

        POST /v3/pay/transactions/jsapi

        Args:
            **fields: JsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transaction.jsapi", fields)

    async def app(self, **fields: Unpack[req.AppPrepayParams]) -> res.AppPrepayResponse:
        """APP 下单，获取预支付标识.

        POST /v3/pay/transactions/app

        Args:
            **fields: AppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transaction.app", fields)

    async def h5(self, **fields: Unpack[req.H5PrepayParams]) -> res.H5PrepayResponse:
        """H5 下单，获取收银台跳转链接.

        POST /v3/pay/transactions/h5

        Args:
            **fields: H5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transaction.h5", fields)


class MerchantPayAPI(Resource[AsyncExecutor]):
    """merchant.pay 资源."""

    @cached_property
    def transactions(self) -> MerchantPayTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", MerchantPayTransactionsAPI(self._client)
        )
