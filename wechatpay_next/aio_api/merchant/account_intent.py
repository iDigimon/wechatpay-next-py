"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerAccountIntentAPI"]


class PartnerAccountIntentAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.account_intent 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.openingConfirmations.cancel", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.openingConfirmations.create", fields
        )

    async def query(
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
        return await self._client._aexecute(
            "v3.partner.openingConfirmations.get", fields
        )

    async def query_authorization(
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
        return await self._client._aexecute(
            "v3.partner.openingConfirmations.getState", fields
        )
