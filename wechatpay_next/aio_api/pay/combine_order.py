"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["CombineOrderAPI", "PartnerCombineOrderAPI"]


class CombineOrderAPI(Resource[Client]):
    """普通商户的 pay.combine_order 业务接口."""

    _client_type = Client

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
        return await self._client._aexecute("v3.combineTransaction.app", fields)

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
        return await self._client._aexecute("v3.combineTransactions.close", fields)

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
        return await self._client._aexecute("v3.combineTransaction.h5", fields)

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
        return await self._client._aexecute("v3.combineTransaction.jsapi", fields)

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
        return await self._client._aexecute("v3.combineTransaction.native", fields)

    async def query(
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
        return await self._client._aexecute("v3.combineTransactions.get", fields)


class PartnerCombineOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.combine_order 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute("v3.partner.combineTransaction.app", fields)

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
        return await self._client._aexecute(
            "v3.partner.combineTransactions.close", fields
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
        return await self._client._aexecute("v3.partner.combineTransaction.h5", fields)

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
        return await self._client._aexecute(
            "v3.partner.combineTransaction.jsapi", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.combineTransaction.native", fields
        )

    async def query(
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
        return await self._client._aexecute(
            "v3.partner.combineTransactions.get", fields
        )
