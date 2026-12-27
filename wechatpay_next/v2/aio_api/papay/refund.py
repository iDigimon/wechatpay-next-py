"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class RefundAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    @overload
    async def create(
        self, **fields: Unpack[models.PapayRefundByOutTradeNoRequest]
    ) -> models.PapayRefundResponse: ...
    @overload
    async def create(
        self, **fields: Unpack[models.PapayRefundByTransactionIdRequest]
    ) -> models.PapayRefundResponse: ...
    async def create(
        self, **fields: Unpack[models.PapayRefundRequest]
    ) -> models.PapayRefundResponse:
        """申请代扣退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: PapayRefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.refund", fields, models.PapayRefundResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.PapayRefundQueryByOutTradeNoRequest]
    ) -> models.PapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PapayRefundQueryByTransactionIdRequest]
    ) -> models.PapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PapayRefundQueryByOutRefundNoRequest]
    ) -> models.PapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PapayRefundQueryByRefundIdRequest]
    ) -> models.PapayRefundQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PapayRefundQueryRequest]
    ) -> models.PapayRefundQueryResponse:
        """查询代扣退款.

        POST /pay/refundquery。

        Args:
            **fields: PapayRefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.refundQuery", fields, models.PapayRefundQueryResponse
        )


class PartnerRefundAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    @overload
    async def create(
        self, **fields: Unpack[models.PartnerPapayRefundByOutTradeNoRequest]
    ) -> models.PartnerPapayRefundResponse: ...
    @overload
    async def create(
        self, **fields: Unpack[models.PartnerPapayRefundByTransactionIdRequest]
    ) -> models.PartnerPapayRefundResponse: ...
    async def create(
        self, **fields: Unpack[models.PartnerPapayRefundRequest]
    ) -> models.PartnerPapayRefundResponse:
        """申请代扣退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: PartnerPapayRefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.refund", fields, models.PartnerPapayRefundResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayRefundQueryByOutTradeNoRequest]
    ) -> models.PartnerPapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayRefundQueryByTransactionIdRequest]
    ) -> models.PartnerPapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayRefundQueryByOutRefundNoRequest]
    ) -> models.PartnerPapayRefundQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayRefundQueryByRefundIdRequest]
    ) -> models.PartnerPapayRefundQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PartnerPapayRefundQueryRequest]
    ) -> models.PartnerPapayRefundQueryResponse:
        """查询代扣退款.

        POST /pay/refundquery。

        Args:
            **fields: PartnerPapayRefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.refundQuery", fields, models.PartnerPapayRefundQueryResponse
        )
