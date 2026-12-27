"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerTitleAPI"]


class PartnerTitleAPI(Resource[PartnerClient]):
    """合作伙伴的 invoice.title 业务接口."""

    _client_type = PartnerClient

    async def create_url(
        self, **fields: Unpack[req.InvoiceTitleUrlParams]
    ) -> res.InvoiceTitleUrl:
        """获取用户抬头填写链接.

        GET /v3/new-tax-control-fapiao/user-title/title-url

        Args:
            **fields: InvoiceTitleUrlParams 请求字段。

        Returns:
            res.InvoiceTitleUrl，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.invoice.titles.getUrl", fields)

    async def query(
        self, **fields: Unpack[req.InvoiceTitleGetParams]
    ) -> res.InvoiceTitle:
        """查询用户填写的抬头.

        GET /v3/new-tax-control-fapiao/user-title

        Args:
            **fields: InvoiceTitleGetParams 请求字段。

        Returns:
            res.InvoiceTitle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.invoice.titles.get", fields)
