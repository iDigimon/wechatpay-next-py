"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerGoldPlanMerchantsAPI(Resource[AsyncExecutor]):
    """partner.gold_plan.merchants 资源."""

    async def change_gold_plan_status(
        self, **fields: Unpack[req.GoldPlanChangeParams]
    ) -> res.GoldPlanMerchant:
        """按支付场景开通或关闭点金计划，默认 JSAPI.

        POST /v3/goldplan/merchants/changegoldplanstatus

        Args:
            **fields: GoldPlanChangeParams 请求字段。

        Returns:
            res.GoldPlanMerchant，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.goldPlan.change", fields
        )

    async def change_custom_page_status(
        self, **fields: Unpack[req.GoldPlanReceiptParams]
    ) -> res.GoldPlanMerchant:
        """开通或关闭商家自定义小票.

        POST /v3/goldplan/merchants/changecustompagestatus

        Args:
            **fields: GoldPlanReceiptParams 请求字段。

        Returns:
            res.GoldPlanMerchant，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.goldPlan.changeReceipt", fields
        )

    async def set_advertising_industry_filter(
        self, **fields: Unpack[req.GoldPlanFilterParams]
    ) -> None:
        """覆盖特约商户的同业过滤标签，最多三项.

        POST /v3/goldplan/merchants/set-advertising-industry-filter

        Args:
            **fields: GoldPlanFilterParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.goldPlan.setIndustryFilters", fields
        )

    async def open_advertising_show(
        self, **fields: Unpack[req.GoldPlanOpenAdsParams]
    ) -> None:
        """开通广告展示，可同时覆盖同业过滤标签.

        PATCH /v3/goldplan/merchants/open-advertising-show

        Args:
            **fields: GoldPlanOpenAdsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.goldPlan.openAds", fields
        )

    async def close_advertising_show(
        self, **fields: Unpack[req.GoldPlanCloseAdsParams]
    ) -> None:
        """关闭点金计划广告展示.

        POST /v3/goldplan/merchants/close-advertising-show

        Args:
            **fields: GoldPlanCloseAdsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.marketing.goldPlan.closeAds", fields
        )


class PartnerGoldPlanAPI(Resource[AsyncExecutor]):
    """partner.gold_plan 资源."""

    @cached_property
    def merchants(self) -> PartnerGoldPlanMerchantsAPI:
        """访问 merchants 资源."""
        return self.__dict__.setdefault(
            "merchants", PartnerGoldPlanMerchantsAPI(self._client)
        )
