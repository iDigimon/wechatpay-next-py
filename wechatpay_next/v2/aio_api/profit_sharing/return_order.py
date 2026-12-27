"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class ReturnOrderAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    @overload
    async def create(
        self, **fields: Unpack[models.ProfitSharingReturnByOrderIdRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    @overload
    async def create(
        self, **fields: Unpack[models.ProfitSharingReturnByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    async def create(
        self, **fields: Unpack[models.ProfitSharingReturnRequest]
    ) -> models.ProfitSharingReturnResponse:
        """分账回退.

        POST /secapi/pay/profitsharingreturn。需要商户双向证书。

        Args:
            **fields: ProfitSharingReturnRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharingReturn", fields, models.ProfitSharingReturnResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOrderIdRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryRequest]
    ) -> models.ProfitSharingReturnQueryResponse:
        """查询分账回退结果.

        POST /pay/profitsharingreturnquery。

        Args:
            **fields: ProfitSharingReturnQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingReturnQuery",
            fields,
            models.ProfitSharingReturnQueryResponse,
        )


class PartnerReturnOrderAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    @overload
    async def create(
        self, **fields: Unpack[models.PartnerProfitSharingReturnByOrderIdRequest]
    ) -> models.PartnerProfitSharingReturnResponse: ...
    @overload
    async def create(
        self, **fields: Unpack[models.PartnerProfitSharingReturnByOutOrderNoRequest]
    ) -> models.PartnerProfitSharingReturnResponse: ...
    async def create(
        self, **fields: Unpack[models.PartnerProfitSharingReturnRequest]
    ) -> models.PartnerProfitSharingReturnResponse:
        """分账回退.

        POST /secapi/pay/profitsharingreturn。需要商户双向证书。

        Args:
            **fields: PartnerProfitSharingReturnRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharingReturn",
            fields,
            models.PartnerProfitSharingReturnResponse,
        )

    @overload
    async def query(
        self, **fields: Unpack[models.PartnerProfitSharingReturnQueryByOrderIdRequest]
    ) -> models.PartnerProfitSharingReturnQueryResponse: ...
    @overload
    async def query(
        self,
        **fields: Unpack[models.PartnerProfitSharingReturnQueryByOutOrderNoRequest],
    ) -> models.PartnerProfitSharingReturnQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PartnerProfitSharingReturnQueryRequest]
    ) -> models.PartnerProfitSharingReturnQueryResponse:
        """查询分账回退结果.

        POST /pay/profitsharingreturnquery。

        Args:
            **fields: PartnerProfitSharingReturnQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingReturnQuery",
            fields,
            models.PartnerProfitSharingReturnQueryResponse,
        )
