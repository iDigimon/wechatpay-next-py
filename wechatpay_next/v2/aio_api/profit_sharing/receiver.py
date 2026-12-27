"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class ReceiverAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def add(
        self, **fields: Unpack[models.ProfitSharingAddReceiverRequest]
    ) -> models.ProfitSharingAddReceiverResponse:
        """添加分账接收方.

        POST /pay/profitsharingaddreceiver。

        Args:
            **fields: ProfitSharingAddReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingAddReceiver",
            fields,
            models.ProfitSharingAddReceiverResponse,
        )

    async def remove(
        self, **fields: Unpack[models.ProfitSharingRemoveReceiverRequest]
    ) -> models.ProfitSharingRemoveReceiverResponse:
        """删除分账接收方.

        POST /pay/profitsharingremovereceiver。

        Args:
            **fields: ProfitSharingRemoveReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingRemoveReceiver",
            fields,
            models.ProfitSharingRemoveReceiverResponse,
        )


class PartnerReceiverAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    @overload
    async def add(
        self, **fields: Unpack[models.PartnerProfitSharingAddReceiverBySubMchIdRequest]
    ) -> models.PartnerProfitSharingAddReceiverResponse: ...
    @overload
    async def add(
        self,
        **fields: Unpack[models.PartnerProfitSharingAddReceiverByBrandMchIdRequest],
    ) -> models.PartnerProfitSharingAddReceiverResponse: ...
    async def add(
        self, **fields: Unpack[models.PartnerProfitSharingAddReceiverRequest]
    ) -> models.PartnerProfitSharingAddReceiverResponse:
        """添加分账接收方.

        POST /pay/profitsharingaddreceiver。

        Args:
            **fields: PartnerProfitSharingAddReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingAddReceiver",
            fields,
            models.PartnerProfitSharingAddReceiverResponse,
        )

    @overload
    async def remove(
        self,
        **fields: Unpack[models.PartnerProfitSharingRemoveReceiverBySubMchIdRequest],
    ) -> models.PartnerProfitSharingRemoveReceiverResponse: ...
    @overload
    async def remove(
        self,
        **fields: Unpack[models.PartnerProfitSharingRemoveReceiverByBrandMchIdRequest],
    ) -> models.PartnerProfitSharingRemoveReceiverResponse: ...
    async def remove(
        self, **fields: Unpack[models.PartnerProfitSharingRemoveReceiverRequest]
    ) -> models.PartnerProfitSharingRemoveReceiverResponse:
        """删除分账接收方.

        POST /pay/profitsharingremovereceiver。

        Args:
            **fields: PartnerProfitSharingRemoveReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.profitSharingRemoveReceiver",
            fields,
            models.PartnerProfitSharingRemoveReceiverResponse,
        )
