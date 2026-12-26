"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerSecurityAPI(Resource[AsyncExecutor]):
    """partner.security 资源."""

    async def echo(self, **fields: Unpack[req.SecurityEchoParams]) -> res.SecurityEcho:
        """签名验签与敏感字段加解密测试.

        POST /v3/security/echo

        Args:
            **fields: SecurityEchoParams 请求字段。

        Returns:
            res.SecurityEcho，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.security.echo", fields)
