"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import Union, overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerOrderAPI"]


class PartnerOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.order 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.ecommerce.transaction.app", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.transactions.close", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.transaction.h5", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.transaction.jsapi", fields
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.transaction.native", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.PartnerTransactionGetByTransactionIdParams]
    ) -> res.PartnerTransactionById: ...
    @overload
    async def query(
        self, **fields: Unpack[req.PartnerTransactionGetByOutTradeNoParams]
    ) -> res.PartnerTransaction: ...
    async def query(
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
            return await self._client._aexecute(
                "v3.partner.ecommerce.transactions.getByTransactionId", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.transactions.getByOutTradeNo", fields
        )
