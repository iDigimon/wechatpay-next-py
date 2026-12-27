"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import SandboxClient


class OrderAPI(Resource[SandboxClient]):
    """绑定一个 V2 SandboxClient，复用该客户端的凭据和会话."""

    _client_type = SandboxClient

    async def micro_pay(
        self, **fields: Unpack[models.SandboxMicroPayRequest]
    ) -> models.SandboxMicroPayResponse:
        """仿真付款码支付.

        POST /xdc/apiv2sandbox/pay/micropay。

        Args:
            **fields: SandboxMicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "xdc.apiV2Sandbox.pay.microPay", fields, models.SandboxMicroPayResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.SandboxOrderQueryByOutTradeNoRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.SandboxOrderQueryByTransactionIdRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.SandboxOrderQueryRequest]
    ) -> models.SandboxOrderQueryResponse:
        """仿真查询订单.

        POST /xdc/apiv2sandbox/pay/orderquery。

        Args:
            **fields: SandboxOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "xdc.apiV2Sandbox.pay.orderQuery", fields, models.SandboxOrderQueryResponse
        )

    @overload
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseByOutTradeNoRequest]
    ) -> models.SandboxReverseResponse: ...
    @overload
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseByTransactionIdRequest]
    ) -> models.SandboxReverseResponse: ...
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseRequest]
    ) -> models.SandboxReverseResponse:
        """仿真撤销付款码订单.

        POST /xdc/apiv2sandbox/secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: SandboxReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "xdc.apiV2Sandbox.secapi.pay.reverse", fields, models.SandboxReverseResponse
        )
