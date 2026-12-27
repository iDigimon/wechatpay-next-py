"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerPlatformAPI", "PlatformAPI"]


class PartnerPlatformAPI(Resource[PartnerClient]):
    """合作伙伴的 security.platform 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute("v3.partner.security.echo", fields)

    async def list_certificates(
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
        return await self._client._aexecute("v3.partner.certificates.list", fields)


class PlatformAPI(Resource[Client]):
    """普通商户的 security.platform 业务接口."""

    _client_type = Client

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
        return await self._client._aexecute("v3.security.echo", fields)

    async def list_certificates(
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
        return await self._client._aexecute("v3.certificates.list", fields)
