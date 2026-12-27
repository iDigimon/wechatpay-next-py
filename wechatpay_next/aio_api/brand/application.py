"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerApplicationAPI"]


class PartnerApplicationAPI(Resource[PartnerClient]):
    """合作伙伴的 brand.application 业务接口."""

    _client_type = PartnerClient

    @overload
    async def cancel(
        self, **fields: Unpack[req.BrandApplicationCancelByApplymentIdParams]
    ) -> res.BrandApplicationReceipt: ...
    @overload
    async def cancel(
        self, **fields: Unpack[req.BrandApplicationCancelByBusinessCodeParams]
    ) -> res.BrandApplicationReceipt: ...
    async def cancel(
        self, **fields: Unpack[req.BrandApplicationCancelParams]
    ) -> res.BrandApplicationReceipt:
        """撤销品牌入驻申请，提交前先核实状态.

        POST /v3/brand/applyments/cancel-applyment

        Args:
            **fields: BrandApplicationCancelParams 请求字段。

        Returns:
            res.BrandApplicationReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.applications.cancel", fields
        )

    async def create(
        self, **fields: Unpack[req.BrandApplicationCreateParams]
    ) -> res.BrandApplicationReceipt:
        """提交品牌入驻资料，管理员姓名和证件号由 SDK 加密.

        POST /v3/brand/applyments

        Args:
            **fields: BrandApplicationCreateParams 请求字段。

        Returns:
            res.BrandApplicationReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.brand.applications.create", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.BrandApplicationGetByBusinessCodeParams]
    ) -> res.BrandApplication: ...
    @overload
    async def query(
        self, **fields: Unpack[req.BrandApplicationGetByApplymentIdParams]
    ) -> res.BrandApplication: ...
    async def query(
        self, **fields: Unpack[req.BrandApplicationGetParams]
    ) -> res.BrandApplication:
        """按业务申请编号查询品牌入驻状态或按微信支付申请单号查询品牌入驻状态.

        GET /v3/brand/applyments/business-code/{business_code}
        GET /v3/brand/applyments/applyment-id/{applyment_id}

        Args:
            **fields: BrandApplicationGetParams 请求字段。

        Returns:
            res.BrandApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "business_code" in fields:
            return await self._client._aexecute(
                "v3.partner.brand.applications.getByBusinessCode", fields
            )
        return await self._client._aexecute(
            "v3.partner.brand.applications.getByApplymentId", fields
        )

    async def query_authorities(
        self, **fields: Unpack[req.BrandAuthorityParams]
    ) -> res.BrandAuthority:
        """查询品牌当前生效的产品权限.

        GET /v3/brand-basic/partner/brands/{brand_id}/product-authorities

        Args:
            **fields: BrandAuthorityParams 请求字段。

        Returns:
            res.BrandAuthority，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.authorities.get", fields)
