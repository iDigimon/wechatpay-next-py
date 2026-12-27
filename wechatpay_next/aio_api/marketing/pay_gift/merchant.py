"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["MerchantAPI", "PartnerMerchantAPI"]


class MerchantAPI(Resource[Client]):
    """普通商户的 marketing.pay_gift.merchant 业务接口."""

    _client_type = Client

    async def add(
        self, **fields: Unpack[req.PayGiftAddParams]
    ) -> res.PayGiftMerchantsAdded:
        """新增存量支付有礼活动的发券商户，须核对失败列表.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add

        Args:
            **fields: PayGiftAddParams 请求字段。

        Returns:
            res.PayGiftMerchantsAdded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.payGifts.merchants.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.PayGiftRemoveParams]
    ) -> res.PayGiftMerchantsRemoved:
        """移除存量支付有礼活动的发券商户.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete

        Args:
            **fields: PayGiftRemoveParams 请求字段。

        Returns:
            res.PayGiftMerchantsRemoved，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.payGifts.merchants.remove", fields
        )

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftMerchantPage:
        """查询存量支付有礼活动的发券商户.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftMerchantPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.payGifts.merchants.list", fields
        )


class PartnerMerchantAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.pay_gift.merchant 业务接口."""

    _client_type = PartnerClient

    async def add(
        self, **fields: Unpack[req.PayGiftAddParams]
    ) -> res.PayGiftMerchantsAdded:
        """新增存量支付有礼活动的发券商户，须核对失败列表.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add

        Args:
            **fields: PayGiftAddParams 请求字段。

        Returns:
            res.PayGiftMerchantsAdded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.merchants.add", fields
        )

    async def delete(
        self, **fields: Unpack[req.PayGiftRemoveParams]
    ) -> res.PayGiftMerchantsRemoved:
        """移除存量支付有礼活动的发券商户.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete

        Args:
            **fields: PayGiftRemoveParams 请求字段。

        Returns:
            res.PayGiftMerchantsRemoved，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.merchants.remove", fields
        )

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftMerchantPage:
        """查询存量支付有礼活动的发券商户.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftMerchantPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.merchants.list", fields
        )
