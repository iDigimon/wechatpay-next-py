"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerCombineTransactionsEcommerceAPI(Resource[AsyncExecutor]):
    """partner.combine_transactions.ecommerce 资源."""

    async def __call__(
        self, **fields: Unpack[req.CombineTransactionGetParams]
    ) -> res.PartnerEcommerceCombineTransaction:
        """平台合单查询整单.

        GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}

        Args:
            **fields: CombineTransactionGetParams 请求字段。

        Returns:
            res.PartnerEcommerceCombineTransaction，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransactions.get", fields
        )

    async def jsapi(
        self, **fields: Unpack[req.EcommerceCombineJsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """平台合单JSAPI下单，支持指定补差金额.

        POST /v3/combine-transactions/jsapi

        Args:
            **fields: EcommerceCombineJsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransaction.jsapi", fields
        )

    async def app(
        self, **fields: Unpack[req.EcommerceCombineAppPrepayParams]
    ) -> res.AppPrepayResponse:
        """平台合单APP下单，支持指定补差金额.

        POST /v3/combine-transactions/app

        Args:
            **fields: EcommerceCombineAppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransaction.app", fields
        )

    async def h5(
        self, **fields: Unpack[req.EcommerceCombineH5PrepayParams]
    ) -> res.H5PrepayResponse:
        """平台合单H5下单，支持指定补差金额.

        POST /v3/combine-transactions/h5

        Args:
            **fields: EcommerceCombineH5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransaction.h5", fields
        )

    async def native(
        self, **fields: Unpack[req.EcommerceCombineNativePrepayParams]
    ) -> res.NativePrepayResponse:
        """平台合单NATIVE下单，支持指定补差金额.

        POST /v3/combine-transactions/native

        Args:
            **fields: EcommerceCombineNativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransaction.native", fields
        )

    async def close(
        self, **fields: Unpack[req.PartnerCombineTransactionCloseParams]
    ) -> None:
        """平台合单关闭订单.

        POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close

        Args:
            **fields: PartnerCombineTransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.combineTransactions.close", fields
        )


class PartnerCombineTransactionsAPI(Resource[AsyncExecutor]):
    """partner.combine_transactions 资源."""

    async def __call__(
        self, **fields: Unpack[req.CombineTransactionGetParams]
    ) -> res.PartnerCombineTransaction:
        """按合单商户订单号查询合单.

        GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}

        Args:
            **fields: CombineTransactionGetParams 请求字段。

        Returns:
            res.PartnerCombineTransaction，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.combineTransactions.get", fields)

    async def jsapi(
        self, **fields: Unpack[req.PartnerCombineJsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """JSAPI 或小程序合单下单.

        POST /v3/combine-transactions/jsapi

        Args:
            **fields: PartnerCombineJsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.combineTransaction.jsapi", fields
        )

    async def app(
        self, **fields: Unpack[req.PartnerCombineAppPrepayParams]
    ) -> res.AppPrepayResponse:
        """APP 合单下单.

        POST /v3/combine-transactions/app

        Args:
            **fields: PartnerCombineAppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.combineTransaction.app", fields)

    async def native(
        self, **fields: Unpack[req.PartnerCombineNativePrepayParams]
    ) -> res.NativePrepayResponse:
        """Native 合单下单.

        POST /v3/combine-transactions/native

        Args:
            **fields: PartnerCombineNativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.combineTransaction.native", fields
        )

    async def h5(
        self, **fields: Unpack[req.PartnerCombineH5PrepayParams]
    ) -> res.H5PrepayResponse:
        """H5 合单下单.

        POST /v3/combine-transactions/h5

        Args:
            **fields: PartnerCombineH5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.combineTransaction.h5", fields)

    async def close(
        self, **fields: Unpack[req.PartnerCombineTransactionCloseParams]
    ) -> None:
        """关闭整笔未支付合单.

        POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close

        Args:
            **fields: PartnerCombineTransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.combineTransactions.close", fields
        )

    @cached_property
    def ecommerce(self) -> PartnerCombineTransactionsEcommerceAPI:
        """访问 ecommerce 资源."""
        return self.__dict__.setdefault(
            "ecommerce", PartnerCombineTransactionsEcommerceAPI(self._client)
        )
