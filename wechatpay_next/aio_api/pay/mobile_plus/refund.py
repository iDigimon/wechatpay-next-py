"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerRefundAPI", "RefundAPI"]


class PartnerRefundAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.mobile_plus.refund 业务接口."""

    _client_type = PartnerClient

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateParams]
    ) -> res.TrafficRefund:
        """高速手机免密申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerRefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.refunds.create", fields
        )

    async def query(
        self, **fields: Unpack[req.PartnerRefundGetParams]
    ) -> res.TrafficRefund:
        """高速手机免密按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.mobilePlus.refunds.get", fields)


class RefundAPI(Resource[Client]):
    """普通商户的 pay.mobile_plus.refund 业务接口."""

    _client_type = Client

    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.RefundCreateParams]
    ) -> res.TrafficRefund:
        """高速手机免密申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: RefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.refunds.create", fields)

    async def query(self, **fields: Unpack[req.RefundGetParams]) -> res.TrafficRefund:
        """高速手机免密按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.refunds.get", fields)
