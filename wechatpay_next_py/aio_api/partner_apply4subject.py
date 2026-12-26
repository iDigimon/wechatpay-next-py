"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerApply4SubjectApplymentMerchantsAPI(Resource[AsyncExecutor]):
    """partner.apply4subject.applyment.merchants 资源."""

    async def state(
        self, **fields: Unpack[req.OpeningConfirmationStateParams]
    ) -> res.OpeningConfirmationState:
        """获取特约商户开户意愿确认授权状态.

        GET /v3/apply4subject/applyment/merchants/{sub_mchid}/state

        Args:
            **fields: OpeningConfirmationStateParams 请求字段。

        Returns:
            res.OpeningConfirmationState，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.openingConfirmations.getState", fields
        )


class PartnerApply4SubjectApplymentAPI(Resource[AsyncExecutor]):
    """partner.apply4subject.applyment 资源."""

    async def create(
        self, **fields: Unpack[req.OpeningApplicationCreateParams]
    ) -> res.OpeningApplicationCreated:
        """提交商户开户意愿确认申请，机构调用须指定渠道商户号.

        POST /v3/apply4subject/applyment/

        Args:
            **fields: OpeningApplicationCreateParams 请求字段。

        Returns:
            res.OpeningApplicationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.openingConfirmations.create", fields
        )

    async def cancel(
        self, **fields: Unpack[req.OpeningApplicationCancelParams]
    ) -> None:
        """按业务申请编号或微信支付申请单号撤销开户意愿申请，结果不明时先查单.

        POST /v3/apply4subject/applyment/{business_code}/cancel

        Args:
            **fields: OpeningApplicationCancelParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.openingConfirmations.cancel", fields
        )

    async def get(
        self, **fields: Unpack[req.OpeningApplicationGetParams]
    ) -> res.OpeningApplication:
        """查询开户意愿申请单审核结果，审核通过后仍须核实授权.

        GET /v3/apply4subject/applyment

        Args:
            **fields: OpeningApplicationGetParams 请求字段。

        Returns:
            res.OpeningApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.openingConfirmations.get", fields
        )

    @cached_property
    def merchants(self) -> PartnerApply4SubjectApplymentMerchantsAPI:
        """访问 merchants 资源."""
        return self.__dict__.setdefault(
            "merchants", PartnerApply4SubjectApplymentMerchantsAPI(self._client)
        )


class PartnerApply4SubjectAPI(Resource[AsyncExecutor]):
    """partner.apply4subject 资源."""

    @cached_property
    def applyment(self) -> PartnerApply4SubjectApplymentAPI:
        """访问 applyment 资源."""
        return self.__dict__.setdefault(
            "applyment", PartnerApply4SubjectApplymentAPI(self._client)
        )
