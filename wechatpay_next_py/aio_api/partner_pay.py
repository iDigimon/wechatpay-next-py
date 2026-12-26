"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import Union, overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerPayPartnerTransactionsEcommerceAPI(Resource[AsyncExecutor]):
    """partner.pay.partner.transactions.ecommerce 资源."""

    @overload
    async def __call__(
        self, **fields: Unpack[req.PartnerTransactionGetByTransactionIdParams]
    ) -> res.PartnerTransactionById: ...
    @overload
    async def __call__(
        self, **fields: Unpack[req.PartnerTransactionGetByOutTradeNoParams]
    ) -> res.PartnerTransaction: ...
    async def __call__(
        self, **fields: Unpack[req.PartnerTransactionGetParams]
    ) -> Union[res.PartnerTransactionById, res.PartnerTransaction]:
        """平台普通支付按微信支付订单号查询或平台普通支付按商户订单号查询.

        GET /v3/pay/partner/transactions/id/{transaction_id}
        GET /v3/pay/partner/transactions/out-trade-no/{out_trade_no}

        Args:
            **fields: PartnerTransactionGetParams 请求字段。

        Returns:
            Union[res.PartnerTransactionById, res.PartnerTransaction]，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "transaction_id" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.transactions.getByTransactionId", fields
            )
        return await self._client._execute(
            "v3.partner.ecommerce.transactions.getByOutTradeNo", fields
        )

    async def jsapi(
        self, **fields: Unpack[req.EcommerceJsapiPrepayParams]
    ) -> res.JsapiPrepayResponse:
        """平台普通支付JSAPI下单，支持指定补差金额.

        POST /v3/pay/partner/transactions/jsapi

        Args:
            **fields: EcommerceJsapiPrepayParams 请求字段。

        Returns:
            res.JsapiPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.transaction.jsapi", fields
        )

    async def app(
        self, **fields: Unpack[req.EcommerceAppPrepayParams]
    ) -> res.AppPrepayResponse:
        """平台普通支付APP下单，支持指定补差金额.

        POST /v3/pay/partner/transactions/app

        Args:
            **fields: EcommerceAppPrepayParams 请求字段。

        Returns:
            res.AppPrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.transaction.app", fields
        )

    async def h5(
        self, **fields: Unpack[req.EcommerceH5PrepayParams]
    ) -> res.H5PrepayResponse:
        """平台普通支付H5下单，支持指定补差金额.

        POST /v3/pay/partner/transactions/h5

        Args:
            **fields: EcommerceH5PrepayParams 请求字段。

        Returns:
            res.H5PrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.transaction.h5", fields
        )

    async def native(
        self, **fields: Unpack[req.EcommerceNativePrepayParams]
    ) -> res.NativePrepayResponse:
        """平台普通支付NATIVE下单，支持指定补差金额.

        POST /v3/pay/partner/transactions/native

        Args:
            **fields: EcommerceNativePrepayParams 请求字段。

        Returns:
            res.NativePrepayResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.transaction.native", fields
        )

    async def close(self, **fields: Unpack[req.PartnerTransactionCloseParams]) -> None:
        """平台普通支付关闭订单.

        POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close

        Args:
            **fields: PartnerTransactionCloseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.transactions.close", fields
        )


class PartnerPayPartnerTransactionsAPI(Resource[AsyncExecutor]):
    """partner.pay.partner.transactions 资源."""

    @overload
    async def __call__(
        self, **fields: Unpack[req.PartnerTransactionGetByOutTradeNoParams]
    ) -> res.PartnerTransaction: ...
    @overload
    async def __call__(
        self, **fields: Unpack[req.PartnerTransactionGetByTransactionIdParams]
    ) -> res.PartnerTransactionById: ...
    async def __call__(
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
            return await self._client._execute(
                "v3.partner.transactions.getByOutTradeNo", fields
            )
        return await self._client._execute(
            "v3.partner.transactions.getByTransactionId", fields
        )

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
        return await self._client._execute("v3.partner.transaction.app", fields)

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
        return await self._client._execute("v3.partner.transaction.h5", fields)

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
        return await self._client._execute("v3.partner.transactions.close", fields)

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
        return await self._client._execute("v3.partner.transaction.native", fields)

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
        return await self._client._execute("v3.partner.transaction.jsapi", fields)

    @cached_property
    def ecommerce(self) -> PartnerPayPartnerTransactionsEcommerceAPI:
        """访问 ecommerce 资源."""
        return self.__dict__.setdefault(
            "ecommerce", PartnerPayPartnerTransactionsEcommerceAPI(self._client)
        )


class PartnerPayPartnerAPI(Resource[AsyncExecutor]):
    """partner.pay.partner 资源."""

    @cached_property
    def transactions(self) -> PartnerPayPartnerTransactionsAPI:
        """访问 transactions 资源."""
        return self.__dict__.setdefault(
            "transactions", PartnerPayPartnerTransactionsAPI(self._client)
        )


class PartnerPayAPI(Resource[AsyncExecutor]):
    """partner.pay 资源."""

    @cached_property
    def partner(self) -> PartnerPayPartnerAPI:
        """访问 partner 资源."""
        return self.__dict__.setdefault("partner", PartnerPayPartnerAPI(self._client))
