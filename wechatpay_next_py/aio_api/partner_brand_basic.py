"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerBrandBasicPartnerBrandsProductAuthoritiesAPI(Resource[AsyncExecutor]):
    """partner.brand_basic.partner.brands.product_authorities 资源."""

    async def get(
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
        return await self._client._execute("v3.partner.brand.authorities.get", fields)


class PartnerBrandBasicPartnerBrandsAPI(Resource[AsyncExecutor]):
    """partner.brand_basic.partner.brands 资源."""

    @cached_property
    def product_authorities(
        self,
    ) -> PartnerBrandBasicPartnerBrandsProductAuthoritiesAPI:
        """访问 product_authorities 资源."""
        return self.__dict__.setdefault(
            "product_authorities",
            PartnerBrandBasicPartnerBrandsProductAuthoritiesAPI(self._client),
        )


class PartnerBrandBasicPartnerAPI(Resource[AsyncExecutor]):
    """partner.brand_basic.partner 资源."""

    @cached_property
    def brands(self) -> PartnerBrandBasicPartnerBrandsAPI:
        """访问 brands 资源."""
        return self.__dict__.setdefault(
            "brands", PartnerBrandBasicPartnerBrandsAPI(self._client)
        )


class PartnerBrandBasicAPI(Resource[AsyncExecutor]):
    """partner.brand_basic 资源."""

    @cached_property
    def partner(self) -> PartnerBrandBasicPartnerAPI:
        """访问 partner 资源."""
        return self.__dict__.setdefault(
            "partner", PartnerBrandBasicPartnerAPI(self._client)
        )
