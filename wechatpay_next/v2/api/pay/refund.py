"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class RefundAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    @overload
    def create(
        self, **fields: Unpack[models.RefundByOutTradeNoRequest]
    ) -> models.RefundResponse: ...
    @overload
    def create(
        self, **fields: Unpack[models.RefundByTransactionIdRequest]
    ) -> models.RefundResponse: ...
    def create(self, **fields: Unpack[models.RefundRequest]) -> models.RefundResponse:
        """申请退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: RefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke("secapi.pay.refund", fields, models.RefundResponse)

    @overload
    def query(
        self, **fields: Unpack[models.RefundQueryByOutTradeNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.RefundQueryByOutRefundNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.RefundQueryByRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdAndRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    def query(
        self, **fields: Unpack[models.RefundQueryRequest]
    ) -> models.RefundQueryResponse:
        """查询退款.

        POST /pay/refundquery。

        Args:
            **fields: RefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "pay.refundQuery", fields, models.RefundQueryResponse
        )


class PartnerRefundAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    @overload
    def create(
        self, **fields: Unpack[models.PartnerRefundByOutTradeNoRequest]
    ) -> models.PartnerRefundResponse: ...
    @overload
    def create(
        self, **fields: Unpack[models.PartnerRefundByTransactionIdRequest]
    ) -> models.PartnerRefundResponse: ...
    def create(
        self, **fields: Unpack[models.PartnerRefundRequest]
    ) -> models.PartnerRefundResponse:
        """申请退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: PartnerRefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "secapi.pay.refund", fields, models.PartnerRefundResponse
        )

    @overload
    def query(
        self, **fields: Unpack[models.PartnerRefundQueryByOutTradeNoRequest]
    ) -> models.PartnerRefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.PartnerRefundQueryByTransactionIdRequest]
    ) -> models.PartnerRefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.PartnerRefundQueryByOutRefundNoRequest]
    ) -> models.PartnerRefundQueryResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.PartnerRefundQueryByRefundIdRequest]
    ) -> models.PartnerRefundQueryResponse: ...
    @overload
    def query(
        self,
        **fields: Unpack[models.PartnerRefundQueryByTransactionIdAndRefundIdRequest],
    ) -> models.PartnerRefundQueryResponse: ...
    def query(
        self, **fields: Unpack[models.PartnerRefundQueryRequest]
    ) -> models.PartnerRefundQueryResponse:
        """查询退款.

        POST /pay/refundquery。

        Args:
            **fields: PartnerRefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "pay.refundQuery", fields, models.PartnerRefundQueryResponse
        )
