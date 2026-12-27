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
    """合作伙伴的 pay.refund 业务接口."""

    _client_type = PartnerClient

    def apply_abnormal(
        self, **fields: Unpack[req.PartnerAbnormalRefundParams]
    ) -> res.Refund:
        """对异常退款单申请退至银行卡.

        POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: PartnerAbnormalRefundParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.partner.refunds.applyAbnormal", fields)

    @overload
    def create(
        self, **fields: Unpack[req.PartnerRefundCreateByOutTradeNoParams]
    ) -> res.Refund: ...
    @overload
    def create(
        self, **fields: Unpack[req.PartnerRefundCreateByTransactionIdParams]
    ) -> res.Refund: ...
    def create(self, **fields: Unpack[req.PartnerRefundCreateParams]) -> res.Refund:
        """申请境内退款，受理后需另行确认最终结果.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerRefundCreateParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.partner.refunds.create", fields)

    def query(self, **fields: Unpack[req.PartnerRefundGetParams]) -> res.Refund:
        """按商户退款单号查询退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.partner.refunds.get", fields)


class RefundAPI(Resource[Client]):
    """普通商户的 pay.refund 业务接口."""

    _client_type = Client

    def apply_abnormal(self, **fields: Unpack[req.AbnormalRefundParams]) -> res.Refund:
        """对异常退款单申请退至银行卡.

        POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: AbnormalRefundParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.refunds.applyAbnormal", fields)

    @overload
    def create(
        self, **fields: Unpack[req.RefundCreateByOutTradeNoParams]
    ) -> res.Refund: ...
    @overload
    def create(
        self, **fields: Unpack[req.RefundCreateByTransactionIdParams]
    ) -> res.Refund: ...
    def create(self, **fields: Unpack[req.RefundCreateParams]) -> res.Refund:
        """申请境内退款，受理后需另行确认最终结果.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: RefundCreateParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.refunds.create", fields)

    def query(self, **fields: Unpack[req.RefundGetParams]) -> res.Refund:
        """按商户退款单号查询退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.refunds.get", fields)
