"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["GuideAPI", "PartnerGuideAPI"]


class GuideAPI(Resource[Client]):
    """普通商户的 marketing.guide 业务接口."""

    _client_type = Client

    async def assign(self, **fields: Unpack[req.SmartGuideAssignParams]) -> None:
        """顾客下单后、支付完成前分配服务人员.

        POST /v3/smartguide/guides/{guide_id}/assign

        Args:
            **fields: SmartGuideAssignParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.smartGuide.guides.assign", fields)

    async def create(
        self, **fields: Unpack[req.SmartGuideCreateParams]
    ) -> res.SmartGuideCreated:
        """注册企业微信服务人员.

        POST /v3/smartguide/guides

        Args:
            **fields: SmartGuideCreateParams 请求字段。

        Returns:
            res.SmartGuideCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.smartGuide.guides.create", fields)

    async def list(
        self, **fields: Unpack[req.SmartGuideListParams]
    ) -> res.SmartGuidePage:
        """查询门店服务人员并解密姓名、手机号码.

        GET /v3/smartguide/guides

        Args:
            **fields: SmartGuideListParams 请求字段。

        Returns:
            res.SmartGuidePage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.smartGuide.guides.list", fields)

    async def update(self, **fields: Unpack[req.SmartGuideUpdateParams]) -> None:
        """更新服务人员资料，至少指定一个修改字段.

        PATCH /v3/smartguide/guides/{guide_id}

        Args:
            **fields: SmartGuideUpdateParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.smartGuide.guides.update", fields)


class PartnerGuideAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.guide 业务接口."""

    _client_type = PartnerClient

    async def assign(self, **fields: Unpack[req.PartnerSmartGuideAssignParams]) -> None:
        """顾客下单后、支付完成前分配服务人员.

        POST /v3/smartguide/guides/{guide_id}/assign

        Args:
            **fields: PartnerSmartGuideAssignParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.smartGuide.guides.assign", fields
        )

    async def create(
        self, **fields: Unpack[req.PartnerSmartGuideCreateParams]
    ) -> res.SmartGuideCreated:
        """注册企业微信服务人员.

        POST /v3/smartguide/guides

        Args:
            **fields: PartnerSmartGuideCreateParams 请求字段。

        Returns:
            res.SmartGuideCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.smartGuide.guides.create", fields
        )

    async def list(
        self, **fields: Unpack[req.PartnerSmartGuideListParams]
    ) -> res.SmartGuidePage:
        """查询门店服务人员并解密姓名、手机号码.

        GET /v3/smartguide/guides

        Args:
            **fields: PartnerSmartGuideListParams 请求字段。

        Returns:
            res.SmartGuidePage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.smartGuide.guides.list", fields)

    async def update(self, **fields: Unpack[req.PartnerSmartGuideUpdateParams]) -> None:
        """更新服务人员资料，至少指定一个修改字段.

        PATCH /v3/smartguide/guides/{guide_id}

        Args:
            **fields: PartnerSmartGuideUpdateParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.smartGuide.guides.update", fields
        )
