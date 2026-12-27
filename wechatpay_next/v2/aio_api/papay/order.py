"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class OrderAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    @overload
    async def query(
        self, **fields: Unpack[models.PapayOrderQueryByOutTradeNoRequest]
    ) -> models.PapayOrderQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PapayOrderQueryByTransactionIdRequest]
    ) -> models.PapayOrderQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PapayOrderQueryRequest]
    ) -> models.PapayOrderQueryResponse:
        """查询代扣订单.

        POST /pay/orderquery。

        Args:
            **fields: PapayOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.orderQuery", fields, models.PapayOrderQueryResponse
        )


class PartnerOrderAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayOrderQueryByOutTradeNoRequest]
    ) -> models.PartnerPapayOrderQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PartnerPapayOrderQueryByTransactionIdRequest]
    ) -> models.PartnerPapayOrderQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PartnerPapayOrderQueryRequest]
    ) -> models.PartnerPapayOrderQueryResponse:
        """查询代扣订单.

        POST /pay/orderquery。

        Args:
            **fields: PartnerPapayOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "papay.orderQuery", fields, models.PartnerPapayOrderQueryResponse
        )
