"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerRefundAPI", "RefundAPI"]


class PartnerRefundAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.score.refund 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PartnerPayScoreRefundCreateParams]
    ) -> res.PartnerPayScoreRefund:
        """支付分申请退款，使用收款明细中的扣款单号.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerPayScoreRefundCreateParams 请求字段。

        Returns:
            res.PartnerPayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.payScore.refunds.create", fields
        )

    async def query(
        self, **fields: Unpack[req.PartnerRefundGetParams]
    ) -> res.PartnerPayScoreRefund:
        """支付分按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.PartnerPayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.payScore.refunds.get", fields)


class RefundAPI(Resource[Client]):
    """普通商户的 pay.score.refund 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.PayScoreRefundCreateParams]
    ) -> res.PayScoreRefund:
        """支付分申请退款，使用收款明细中的扣款单号.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PayScoreRefundCreateParams 请求字段。

        Returns:
            res.PayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.refunds.create", fields)

    async def query(self, **fields: Unpack[req.RefundGetParams]) -> res.PayScoreRefund:
        """支付分按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.PayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.payScore.refunds.get", fields)
