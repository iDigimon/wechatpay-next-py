"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerStoreAPI"]


class PartnerStoreAPI(Resource[PartnerClient]):
    """合作伙伴的 brand.store 业务接口."""

    _client_type = PartnerClient

    async def close(
        self, **fields: Unpack[req.BrandStoreParams]
    ) -> res.BrandStoreState:
        """暂停品牌门店营业.

        POST /v3/brand/partner/store/brandstores/{store_id}/close

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStoreState，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.close", fields)

    async def create(
        self, **fields: Unpack[req.BrandStoreCreateParams]
    ) -> res.BrandStore:
        """创建品牌门店并提交资料审核.

        POST /v3/brand/partner/store/brandstores

        Args:
            **fields: BrandStoreCreateParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.create", fields)

    async def delete(self, **fields: Unpack[req.BrandStoreParams]) -> None:
        """永久删除品牌门店，删除后无法恢复.

        DELETE /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.delete", fields)

    async def list(
        self, **fields: Unpack[req.BrandStoreListParams]
    ) -> res.BrandStorePage:
        """按品牌及营业状态分页查询门店.

        GET /v3/brand/partner/store/brandstores

        Args:
            **fields: BrandStoreListParams 请求字段。

        Returns:
            res.BrandStorePage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.list", fields)

    async def query(self, **fields: Unpack[req.BrandStoreParams]) -> res.BrandStore:
        """查询品牌门店及审核结果.

        GET /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.get", fields)

    async def resume(
        self, **fields: Unpack[req.BrandStoreParams]
    ) -> res.BrandStoreState:
        """恢复品牌门店营业.

        POST /v3/brand/partner/store/brandstores/{store_id}/resume

        Args:
            **fields: BrandStoreParams 请求字段。

        Returns:
            res.BrandStoreState，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.resume", fields)

    async def update(
        self, **fields: Unpack[req.BrandStoreUpdateParams]
    ) -> res.BrandStore:
        """部分更新品牌门店资料，修改资料可能触发审核.

        PATCH /v3/brand/partner/store/brandstores/{store_id}

        Args:
            **fields: BrandStoreUpdateParams 请求字段。

        Returns:
            res.BrandStore，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.brand.stores.update", fields)
