"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantCombineTransactionsAPI(Resource[AsyncExecutor]):
    """merchant.combine_transactions 资源."""

    async def __call__(
        self, **fields: Unpack[req.CombineTransactionGetParams]
    ) -> res.CombineTransaction:
        """按合单商户订单号查询合单.

        GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}

        Args:
            **fields: CombineTransactionGetParams 请求字段。

        Returns:
            res.CombineTransaction，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransactions.get", fields)

    async def jsapi(
        self, **fields: Unpack[req.CombineJsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """JSAPI 或小程序合单下单.

        POST /v3/combine-transactions/jsapi

        Args:
            **fields: CombineJsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransaction.jsapi", fields)

    async def app(
        self, **fields: Unpack[req.CombineAppPrepayParams]
    ) -> res.AppPrepayResponse:
        """APP 合单下单.

        POST /v3/combine-transactions/app

        Args:
            **fields: CombineAppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransaction.app", fields)

    async def native(
        self, **fields: Unpack[req.CombineNativePrepayParams]
    ) -> res.NativePrepayResponse:
        """Native 合单下单.

        POST /v3/combine-transactions/native

        Args:
            **fields: CombineNativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransaction.native", fields)

    async def h5(
        self, **fields: Unpack[req.CombineH5PrepayParams]
    ) -> res.H5PrepayResponse:
        """H5 合单下单.

        POST /v3/combine-transactions/h5

        Args:
            **fields: CombineH5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransaction.h5", fields)

    async def close(self, **fields: Unpack[req.CombineTransactionCloseParams]) -> None:
        """关闭整笔未支付合单.

        POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close

        Args:
            **fields: CombineTransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.combineTransactions.close", fields)
