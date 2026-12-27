"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class RedPacketAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def send(
        self, **fields: Unpack[models.SendRedPackRequest]
    ) -> models.SendRedPackResponse:
        """发放普通红包.

        POST /mmpaymkttransfers/sendredpack。需要商户双向证书。

        Args:
            **fields: SendRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.sendRedPack", fields, models.SendRedPackResponse
        )

    async def query(
        self, **fields: Unpack[models.GetHbInfoRequest]
    ) -> models.GetHbInfoResponse:
        """查询红包记录.

        POST /mmpaymkttransfers/gethbinfo。需要商户双向证书。

        Args:
            **fields: GetHbInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.getHbInfo", fields, models.GetHbInfoResponse
        )

    async def send_mini_program(
        self, **fields: Unpack[models.SendMiniProgramHbRequest]
    ) -> models.SendMiniProgramHbResponse:
        """发放小程序红包（存量商户）.

        POST /mmpaymkttransfers/sendminiprogramhb。需要商户双向证书。

        Args:
            **fields: SendMiniProgramHbRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.sendMiniProgramHb",
            fields,
            models.SendMiniProgramHbResponse,
        )


class PartnerRedPacketAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def send(
        self, **fields: Unpack[models.PartnerSendRedPackRequest]
    ) -> models.PartnerSendRedPackResponse:
        """发放普通红包.

        POST /mmpaymkttransfers/sendredpack。需要商户双向证书。

        Args:
            **fields: PartnerSendRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.sendRedPack", fields, models.PartnerSendRedPackResponse
        )

    async def query(
        self, **fields: Unpack[models.PartnerGetHbInfoRequest]
    ) -> models.PartnerGetHbInfoResponse:
        """查询红包记录.

        POST /mmpaymkttransfers/gethbinfo。需要商户双向证书。

        Args:
            **fields: PartnerGetHbInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "mmpaymkttransfers.getHbInfo", fields, models.PartnerGetHbInfoResponse
        )
