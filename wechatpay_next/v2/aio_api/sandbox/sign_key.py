"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from ..._client import Resource
from ...client import SandboxClient


class SignKeyAPI(Resource[SandboxClient]):
    """绑定一个 V2 SandboxClient，复用该客户端的凭据和会话."""

    _client_type = SandboxClient

    async def initialize(self) -> None:
        """仿真获取签名密钥.

        POST /xdc/apiv2getsignkey/sign/getsignkey。

        Returns:
            密钥保存在当前仿真客户端，返回 None。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "xdc.apiV2GetSignKey.sign.getSignKey", {}, None
        )
