"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerFundAPI"]


class PartnerFundAPI(Resource[PartnerClient]):
    """合作伙伴的 cross_border.fund 业务接口."""

    _client_type = PartnerClient

    async def apply_bill(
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.bills.overseas", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.ecommerce.overseas.create", fields
        )

    async def query(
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
        return await self._client._aexecute("v3.partner.ecommerce.overseas.get", fields)

    async def query_available_amount(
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
        return await self._client._aexecute(
            "v3.partner.ecommerce.overseas.remaining", fields
        )
