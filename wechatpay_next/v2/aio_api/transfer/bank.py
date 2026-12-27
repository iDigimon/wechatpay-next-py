"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client


class BankAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def get_public_key(self) -> models.GetPublicKeyResponse:
        """获取银行卡付款 RSA 公钥.

        POST /risk/getpublickey。需要商户双向证书。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "risk.getPublicKey", {}, models.GetPublicKeyResponse
        )

    async def create(
        self, **fields: Unpack[models.PayBankRequest]
    ) -> models.PayBankResponse:
        """付款到银行卡.

        POST /mmpaysptrans/pay_bank。需要商户双向证书。

        Args:
            **fields: PayBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaysptrans.payBank", fields, models.PayBankResponse
        )

    async def query(
        self, **fields: Unpack[models.QueryBankRequest]
    ) -> models.QueryBankResponse:
        """查询付款到银行卡结果.

        POST /mmpaysptrans/query_bank。需要商户双向证书。

        Args:
            **fields: QueryBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaysptrans.queryBank", fields, models.QueryBankResponse
        )
