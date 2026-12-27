"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client


class DeclarationAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[models.CustomDeclareOrderRequest]
    ) -> models.CustomDeclareOrderResponse:
        """提交报关.

        POST /cgi-bin/mch/customs/customdeclareorder。

        Args:
            **fields: CustomDeclareOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "cgiBin.mch.customs.customDeclareOrder",
            fields,
            models.CustomDeclareOrderResponse,
        )

    @overload
    async def query(
        self, **fields: Unpack[models.CustomDeclareQueryByOutTradeNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.CustomDeclareQueryByTransactionIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.CustomDeclareQueryRequest]
    ) -> models.CustomDeclareQueryResponse:
        """查询报关.

        POST /cgi-bin/mch/customs/customdeclarequery。

        Args:
            **fields: CustomDeclareQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "cgiBin.mch.customs.customDeclareQuery",
            fields,
            models.CustomDeclareQueryResponse,
        )

    @overload
    async def redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByOutTradeNoRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    @overload
    async def redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByTransactionIdRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    async def redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareRequest]
    ) -> models.CustomDeclareRedeclareResponse:
        """重新报关.

        POST /cgi-bin/mch/newcustoms/customdeclareredeclare。

        Args:
            **fields: CustomDeclareRedeclareRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "cgiBin.mch.newCustoms.customDeclareRedeclare",
            fields,
            models.CustomDeclareRedeclareResponse,
        )
