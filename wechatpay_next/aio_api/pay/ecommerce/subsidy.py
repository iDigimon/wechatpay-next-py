"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerSubsidyAPI"]


class PartnerSubsidyAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.subsidy 业务接口."""

    _client_type = PartnerClient

    async def cancel(
        self, **fields: Unpack[req.EcommerceSubsidyCancelParams]
    ) -> res.EcommerceSubsidyCanceled:
        """订单发生退款且不再需要补差时取消补差.

        POST /v3/ecommerce/subsidies/cancel

        Args:
            **fields: EcommerceSubsidyCancelParams 请求字段。

        Returns:
            res.EcommerceSubsidyCanceled，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subsidies.cancel", fields
        )

    async def create(
        self, **fields: Unpack[req.EcommerceSubsidyCreateParams]
    ) -> res.EcommerceSubsidy:
        """在支付结算后、分账前请求补差.

        POST /v3/ecommerce/subsidies/create

        Args:
            **fields: EcommerceSubsidyCreateParams 请求字段。

        Returns:
            res.EcommerceSubsidy，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subsidies.create", fields
        )

    async def return_(
        self, **fields: Unpack[req.EcommerceSubsidyReturnParams]
    ) -> res.EcommerceSubsidyReturn:
        """按原补差单请求补差回退.

        POST /v3/ecommerce/subsidies/return

        Args:
            **fields: EcommerceSubsidyReturnParams 请求字段。

        Returns:
            res.EcommerceSubsidyReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subsidies.return", fields
        )
