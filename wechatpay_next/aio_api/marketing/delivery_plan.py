"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerDeliveryPlanAPI"]


class PartnerDeliveryPlanAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.delivery_plan 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.DeliveryPlanCreateParams]
    ) -> res.DeliveryPlanResult:
        """按品牌创建单券或多次优惠投放计划.

        POST /v3/marketing/partner/delivery-plan/delivery-plans

        Args:
            **fields: DeliveryPlanCreateParams 请求字段。

        Returns:
            res.DeliveryPlanResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.deliveryPlans.create", fields
        )

    async def list(
        self, **fields: Unpack[req.DeliveryPlanListParams]
    ) -> res.DeliveryPlanPage:
        """按品牌、计划和审核状态分页查询投放计划.

        GET /v3/marketing/partner/delivery-plan/delivery-plans/{brand_id}/delivery-plans

        Args:
            **fields: DeliveryPlanListParams 请求字段。

        Returns:
            res.DeliveryPlanPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.deliveryPlans.list", fields
        )

    async def set_notify_url(
        self, **fields: Unpack[req.DeliveryPlanCallbackParams]
    ) -> res.DeliveryPlanCallback:
        """配置投放计划通知地址，路径中的服务商号取自签名配置.

        POST /v3/marketing/partner/delivery-plan/{sp_mchid}/notify-url

        Args:
            **fields: DeliveryPlanCallbackParams 请求字段。

        Returns:
            res.DeliveryPlanCallback，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.deliveryPlans.callbacks.set", fields
        )

    async def terminate(
        self, **fields: Unpack[req.DeliveryPlanTerminateParams]
    ) -> None:
        """终止投放计划，仅对路径签名，无请求正文.

        POST /v3/marketing/partner/delivery-plan/delivery-plans/{plan_id}/terminate

        Args:
            **fields: DeliveryPlanTerminateParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.deliveryPlans.terminate", fields
        )

    async def update(
        self, **fields: Unpack[req.DeliveryPlanUpdateParams]
    ) -> res.DeliveryPlanResult:
        """部分更新投放计划，修改名称需重新审核.

        PATCH /v3/marketing/partner/delivery-plan/delivery-plans/{plan_id}

        Args:
            **fields: DeliveryPlanUpdateParams 请求字段。

        Returns:
            res.DeliveryPlanResult，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.deliveryPlans.update", fields
        )
