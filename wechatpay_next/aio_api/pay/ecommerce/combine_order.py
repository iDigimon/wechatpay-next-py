"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerCombineOrderAPI"]


class PartnerCombineOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.combine_order 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransaction.app", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransactions.close", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransaction.h5", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransaction.jsapi", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransaction.native", fields
        )

    async def query(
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.combineTransactions.get", fields
        )
