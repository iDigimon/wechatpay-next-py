"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client


class RedPacketAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def send(
        self, **fields: Unpack[models.SendWorkWxRedPackRequest]
    ) -> models.SendWorkWxRedPackResponse:
        """发放企业红包.

        POST /mmpaymkttransfers/sendworkwxredpack。需要商户双向证书。

        Args:
            **fields: SendWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.sendWorkWxRedPack",
            fields,
            models.SendWorkWxRedPackResponse,
        )

    async def query(
        self, **fields: Unpack[models.QueryWorkWxRedPackRequest]
    ) -> models.QueryWorkWxRedPackResponse:
        """查询企业红包.

        POST /mmpaymkttransfers/queryworkwxredpack。需要商户双向证书。

        Args:
            **fields: QueryWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.queryWorkWxRedPack",
            fields,
            models.QueryWorkWxRedPackResponse,
        )
