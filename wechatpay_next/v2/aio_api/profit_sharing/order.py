"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class OrderAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[models.ProfitSharingRequest]
    ) -> models.ProfitSharingResponse:
        """请求单次分账.

        POST /secapi/pay/profitsharing。需要商户双向证书。

        Args:
            **fields: ProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharing", fields, models.ProfitSharingResponse
        )

    async def create_multiple(
        self, **fields: Unpack[models.MultiProfitSharingRequest]
    ) -> models.MultiProfitSharingResponse:
        """请求多次分账.

        POST /secapi/pay/multiprofitsharing。需要商户双向证书。

        Args:
            **fields: MultiProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.multiProfitSharing", fields, models.MultiProfitSharingResponse
        )

    async def query(
        self, **fields: Unpack[models.ProfitSharingQueryRequest]
    ) -> models.ProfitSharingQueryResponse:
        """查询分账结果.

        POST /pay/profitsharingquery。

        Args:
            **fields: ProfitSharingQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingQuery", fields, models.ProfitSharingQueryResponse
        )

    async def finish(
        self, **fields: Unpack[models.ProfitSharingFinishRequest]
    ) -> models.ProfitSharingFinishResponse:
        """完结分账.

        POST /secapi/pay/profitsharingfinish。需要商户双向证书。

        Args:
            **fields: ProfitSharingFinishRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharingFinish", fields, models.ProfitSharingFinishResponse
        )

    async def query_amount(
        self, **fields: Unpack[models.ProfitSharingOrderAmountQueryRequest]
    ) -> models.ProfitSharingOrderAmountQueryResponse:
        """查询订单待分账金额.

        POST /pay/profitsharingorderamountquery。

        Args:
            **fields: ProfitSharingOrderAmountQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingOrderAmountQuery",
            fields,
            models.ProfitSharingOrderAmountQueryResponse,
        )


class PartnerOrderAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[models.PartnerProfitSharingRequest]
    ) -> models.PartnerProfitSharingResponse:
        """请求单次分账.

        POST /secapi/pay/profitsharing。需要商户双向证书。

        Args:
            **fields: PartnerProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharing", fields, models.PartnerProfitSharingResponse
        )

    async def create_multiple(
        self, **fields: Unpack[models.PartnerMultiProfitSharingRequest]
    ) -> models.PartnerMultiProfitSharingResponse:
        """请求多次分账.

        POST /secapi/pay/multiprofitsharing。需要商户双向证书。

        Args:
            **fields: PartnerMultiProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.multiProfitSharing",
            fields,
            models.PartnerMultiProfitSharingResponse,
        )

    async def query(
        self, **fields: Unpack[models.PartnerProfitSharingQueryRequest]
    ) -> models.PartnerProfitSharingQueryResponse:
        """查询分账结果.

        POST /pay/profitsharingquery。

        Args:
            **fields: PartnerProfitSharingQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingQuery", fields, models.PartnerProfitSharingQueryResponse
        )

    async def finish(
        self, **fields: Unpack[models.PartnerProfitSharingFinishRequest]
    ) -> models.PartnerProfitSharingFinishResponse:
        """完结分账.

        POST /secapi/pay/profitsharingfinish。需要商户双向证书。

        Args:
            **fields: PartnerProfitSharingFinishRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.profitSharingFinish",
            fields,
            models.PartnerProfitSharingFinishResponse,
        )

    async def query_amount(
        self, **fields: Unpack[models.PartnerProfitSharingOrderAmountQueryRequest]
    ) -> models.PartnerProfitSharingOrderAmountQueryResponse:
        """查询订单待分账金额.

        POST /pay/profitsharingorderamountquery。

        Args:
            **fields: PartnerProfitSharingOrderAmountQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingOrderAmountQuery",
            fields,
            models.PartnerProfitSharingOrderAmountQueryResponse,
        )
