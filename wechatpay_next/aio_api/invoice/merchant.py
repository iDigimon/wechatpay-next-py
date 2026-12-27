"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerMerchantAPI"]


class PartnerMerchantAPI(Resource[PartnerClient]):
    """合作伙伴的 invoice.merchant 业务接口."""

    _client_type = PartnerClient

    async def create_invite_url(
        self, **fields: Unpack[req.InvoiceInviteUrlParams]
    ) -> res.InvoiceInviteUrl:
        """获取电子发票开通邀请链接.

        GET /v3/new-tax-control-fapiao/fapiaomerchant/getspinviteurl

        Args:
            **fields: InvoiceInviteUrlParams 请求字段。

        Returns:
            res.InvoiceInviteUrl，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.merchants.getInviteUrl", fields
        )

    async def create_template(
        self, **fields: Unpack[req.InvoiceTemplateCreateParams]
    ) -> res.InvoiceTemplate:
        """创建电子发票卡券模板.

        POST /v3/new-tax-control-fapiao/card-template

        Args:
            **fields: InvoiceTemplateCreateParams 请求字段。

        Returns:
            res.InvoiceTemplate，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.templates.create", fields
        )

    async def list_invites(
        self, **fields: Unpack[req.InvoiceInvitedListParams]
    ) -> res.InvoiceInvitedPage:
        """分页查询邀请开通结果.

        GET /v3/new-tax-control-fapiao/fapiaomerchant/listspinvitemchinfo

        Args:
            **fields: InvoiceInvitedListParams 请求字段。

        Returns:
            res.InvoiceInvitedPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.merchants.listInvited", fields
        )

    async def query_status(
        self, **fields: Unpack[req.InvoiceMerchantStatusParams]
    ) -> res.InvoiceMerchantStatus:
        """检查子商户开票功能状态.

        GET /v3/new-tax-control-fapiao/merchant/{sub_mchid}/check-status

        Args:
            **fields: InvoiceMerchantStatusParams 请求字段。

        Returns:
            res.InvoiceMerchantStatus，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.merchants.checkStatus", fields
        )

    async def set_development_config(
        self, **fields: Unpack[req.InvoiceConfigureParams]
    ) -> res.InvoiceConfiguration:
        """配置电子发票回调和账单入口.

        PATCH /v3/new-tax-control-fapiao/merchant/development-config

        Args:
            **fields: InvoiceConfigureParams 请求字段。

        Returns:
            res.InvoiceConfiguration，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.merchants.configure", fields
        )
