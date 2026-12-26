"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerSmartGuideGuidesAPI(Resource[AsyncExecutor]):
    """partner.smart_guide.guides 资源."""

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
        return await self._client._execute("v3.partner.smartGuide.guides.list", fields)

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
        return await self._client._execute(
            "v3.partner.smartGuide.guides.create", fields
        )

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
        return await self._client._execute(
            "v3.partner.smartGuide.guides.update", fields
        )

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
        return await self._client._execute(
            "v3.partner.smartGuide.guides.assign", fields
        )


class PartnerSmartGuideAPI(Resource[AsyncExecutor]):
    """partner.smart_guide 资源."""

    @cached_property
    def guides(self) -> PartnerSmartGuideGuidesAPI:
        """访问 guides 资源."""
        return self.__dict__.setdefault(
            "guides", PartnerSmartGuideGuidesAPI(self._client)
        )
