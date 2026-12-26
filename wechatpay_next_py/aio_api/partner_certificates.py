"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerCertificatesAPI(Resource[AsyncExecutor]):
    """partner.certificates 资源."""

    async def list(
        self, **fields: Unpack[req.CertificateListParams]
    ) -> res.PlatformCertificates:
        """下载已加密的平台证书列表.

        GET /v3/certificates

        Args:
            **fields: CertificateListParams 请求字段。

        Returns:
            res.PlatformCertificates，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.certificates.list", fields)
