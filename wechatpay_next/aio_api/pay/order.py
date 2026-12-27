"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import Union, overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI", "PartnerOrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 pay.order 业务接口."""

    _client_type = Client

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
        return await self._client._aexecute("v3.transaction.app", fields)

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
        return await self._client._aexecute("v3.transactions.close", fields)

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
        return await self._client._aexecute("v3.transaction.h5", fields)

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
        return await self._client._aexecute("v3.transaction.jsapi", fields)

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
        return await self._client._aexecute("v3.transaction.native", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.TransactionGetByOutTradeNoParams]
    ) -> res.Transaction: ...
    @overload
    async def query(
        self, **fields: Unpack[req.TransactionGetByTransactionIdParams]
    ) -> res.TransactionById: ...
    async def query(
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
            return await self._client._aexecute(
                "v3.transactions.getByOutTradeNo", fields
            )
        return await self._client._aexecute(
            "v3.transactions.getByTransactionId", fields
        )


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.order 业务接口."""

    _client_type = PartnerClient

    async def app(
        self, **fields: Unpack[req.PartnerAppPrepayParams]
    ) -> res.AppPrepayResponse:
        """APP 下单，获取预支付标识.

        POST /v3/pay/partner/transactions/app

        Args:
            **fields: PartnerAppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.transaction.app", fields)

    async def close(self, **fields: Unpack[req.PartnerTransactionCloseParams]) -> None:
        """关闭未支付订单.

        POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close

        Args:
            **fields: PartnerTransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.transactions.close", fields)

    async def h5(
        self, **fields: Unpack[req.PartnerH5PrepayParams]
    ) -> res.H5PrepayResponse:
        """H5 下单，获取收银台跳转链接.

        POST /v3/pay/partner/transactions/h5

        Args:
            **fields: PartnerH5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.transaction.h5", fields)

    async def jsapi(
        self, **fields: Unpack[req.PartnerJsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """JSAPI 或小程序下单，获取预支付标识.

        POST /v3/pay/partner/transactions/jsapi

        Args:
            **fields: PartnerJsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.transaction.jsapi", fields)

    async def native(
        self, **fields: Unpack[req.PartnerNativePrepayParams]
    ) -> res.NativePrepayResponse:
        """Native 下单，获取二维码链接.

        POST /v3/pay/partner/transactions/native

        Args:
            **fields: PartnerNativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.transaction.native", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.PartnerTransactionGetByOutTradeNoParams]
    ) -> res.PartnerTransaction: ...
    @overload
    async def query(
        self, **fields: Unpack[req.PartnerTransactionGetByTransactionIdParams]
    ) -> res.PartnerTransactionById: ...
    async def query(
        self, **fields: Unpack[req.PartnerTransactionGetParams]
    ) -> Union[res.PartnerTransaction, res.PartnerTransactionById]:
        """按商户订单号查单或按微信支付订单号查单.

        GET /v3/pay/partner/transactions/out-trade-no/{out_trade_no}
        GET /v3/pay/partner/transactions/id/{transaction_id}

        Args:
            **fields: PartnerTransactionGetParams 请求字段。

        Returns:
            Union[res.PartnerTransaction, res.PartnerTransactionById]，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_trade_no" in fields:
            return await self._client._aexecute(
                "v3.partner.transactions.getByOutTradeNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.transactions.getByTransactionId", fields
        )
