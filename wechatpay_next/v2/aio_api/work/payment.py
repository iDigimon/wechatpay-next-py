"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client


class PaymentAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[models.PayWwSpTrans2PocketRequest]
    ) -> models.PayWwSpTrans2PocketResponse:
        """向员工付款.

        POST /mmpaymkttransfers/promotion/paywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: PayWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.promotion.payWwSpTrans2Pocket",
            fields,
            models.PayWwSpTrans2PocketResponse,
        )

    async def query(
        self, **fields: Unpack[models.QueryWwSpTrans2PocketRequest]
    ) -> models.QueryWwSpTrans2PocketResponse:
        """查询员工付款.

        POST /mmpaymkttransfers/promotion/querywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: QueryWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.promotion.queryWwSpTrans2Pocket",
            fields,
            models.QueryWwSpTrans2PocketResponse,
        )
