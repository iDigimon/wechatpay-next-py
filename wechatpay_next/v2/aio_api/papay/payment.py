"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class PaymentAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def contract_order(
        self, **fields: Unpack[models.ContractOrderRequest]
    ) -> models.ContractOrderResponse:
        """支付中签约.

        POST /pay/contractorder。

        Args:
            **fields: ContractOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.contractOrder", fields, models.ContractOrderResponse
        )

    async def apply(
        self, **fields: Unpack[models.PapPayApplyRequest]
    ) -> models.PapPayApplyResponse:
        """申请扣款.

        POST /pay/pappayapply。

        Args:
            **fields: PapPayApplyRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.papPayApply", fields, models.PapPayApplyResponse
        )


class PartnerPaymentAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def apply(
        self, **fields: Unpack[models.PartnerPapPayApplyRequest]
    ) -> models.PartnerPapPayApplyResponse:
        """申请扣款.

        POST /pay/partner/pappayapply。

        Args:
            **fields: PartnerPapPayApplyRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "pay.papPayApply", fields, models.PartnerPapPayApplyResponse
        )
