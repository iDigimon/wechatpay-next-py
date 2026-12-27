"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class OrderAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[models.UnifiedOrderRequest]
    ) -> models.UnifiedOrderResponse:
        """统一下单.

        POST /pay/unifiedorder。

        Args:
            **fields: UnifiedOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.unifiedOrder", fields, models.UnifiedOrderResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.OrderQueryByOutTradeNoRequest]
    ) -> models.OrderQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.OrderQueryByTransactionIdRequest]
    ) -> models.OrderQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.OrderQueryRequest]
    ) -> models.OrderQueryResponse:
        """查询订单.

        POST /pay/orderquery。

        Args:
            **fields: OrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.orderQuery", fields, models.OrderQueryResponse
        )

    async def close(
        self, **fields: Unpack[models.CloseOrderRequest]
    ) -> models.CloseOrderResponse:
        """关闭订单.

        POST /pay/closeorder。

        Args:
            **fields: CloseOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.closeOrder", fields, models.CloseOrderResponse
        )

    async def micro_pay(
        self, **fields: Unpack[models.MicroPayRequest]
    ) -> models.MicroPayResponse:
        """付款码支付.

        POST /pay/micropay。

        Args:
            **fields: MicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.microPay", fields, models.MicroPayResponse
        )

    @overload
    async def reverse(
        self, **fields: Unpack[models.ReverseByOutTradeNoRequest]
    ) -> models.ReverseResponse: ...
    @overload
    async def reverse(
        self, **fields: Unpack[models.ReverseByTransactionIdRequest]
    ) -> models.ReverseResponse: ...
    async def reverse(
        self, **fields: Unpack[models.ReverseRequest]
    ) -> models.ReverseResponse:
        """撤销付款码订单.

        POST /secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: ReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.reverse", fields, models.ReverseResponse
        )


class PartnerOrderAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[models.PartnerUnifiedOrderRequest]
    ) -> models.PartnerUnifiedOrderResponse:
        """统一下单.

        POST /pay/unifiedorder。

        Args:
            **fields: PartnerUnifiedOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.unifiedOrder", fields, models.PartnerUnifiedOrderResponse
        )

    @overload
    async def query(
        self, **fields: Unpack[models.PartnerOrderQueryByOutTradeNoRequest]
    ) -> models.PartnerOrderQueryResponse: ...
    @overload
    async def query(
        self, **fields: Unpack[models.PartnerOrderQueryByTransactionIdRequest]
    ) -> models.PartnerOrderQueryResponse: ...
    async def query(
        self, **fields: Unpack[models.PartnerOrderQueryRequest]
    ) -> models.PartnerOrderQueryResponse:
        """查询订单.

        POST /pay/orderquery。

        Args:
            **fields: PartnerOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.orderQuery", fields, models.PartnerOrderQueryResponse
        )

    async def close(
        self, **fields: Unpack[models.PartnerCloseOrderRequest]
    ) -> models.PartnerCloseOrderResponse:
        """关闭订单.

        POST /pay/closeorder。

        Args:
            **fields: PartnerCloseOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.closeOrder", fields, models.PartnerCloseOrderResponse
        )

    async def micro_pay(
        self, **fields: Unpack[models.PartnerMicroPayRequest]
    ) -> models.PartnerMicroPayResponse:
        """付款码支付.

        POST /pay/micropay。

        Args:
            **fields: PartnerMicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.microPay", fields, models.PartnerMicroPayResponse
        )

    @overload
    async def reverse(
        self, **fields: Unpack[models.PartnerReverseByOutTradeNoRequest]
    ) -> models.PartnerReverseResponse: ...
    @overload
    async def reverse(
        self, **fields: Unpack[models.PartnerReverseByTransactionIdRequest]
    ) -> models.PartnerReverseResponse: ...
    async def reverse(
        self, **fields: Unpack[models.PartnerReverseRequest]
    ) -> models.PartnerReverseResponse:
        """撤销付款码订单.

        POST /secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: PartnerReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "secapi.pay.reverse", fields, models.PartnerReverseResponse
        )
