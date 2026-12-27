"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ActivityAPI", "PartnerActivityAPI"]


class ActivityAPI(Resource[Client]):
    """普通商户的 marketing.pay_gift.activity 业务接口."""

    _client_type = Client

    async def create(
        self, **fields: Unpack[req.PayGiftCreateParams]
    ) -> res.PayGiftCreated:
        """创建支付有礼全场满额送，仅限仍有权限的存量接入.

        POST /v3/marketing/paygiftactivity/unique-threshold-activity

        Args:
            **fields: PayGiftCreateParams 请求字段。

        Returns:
            res.PayGiftCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.payGifts.create", fields)

    async def list(self, **fields: Unpack[req.PayGiftListParams]) -> res.PayGiftPage:
        """分页查询存量支付有礼活动，页码从零开始.

        GET /v3/marketing/paygiftactivity/activities

        Args:
            **fields: PayGiftListParams 请求字段。

        Returns:
            res.PayGiftPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.payGifts.list", fields)

    async def query(
        self, **fields: Unpack[req.PayGiftGetParams]
    ) -> res.PayGiftActivity:
        """查询存量支付有礼活动详情.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftActivity，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.payGifts.get", fields)

    async def terminate(
        self, **fields: Unpack[req.PayGiftGetParams]
    ) -> res.PayGiftTerminated:
        """终止存量支付有礼活动，签名正文为空.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftTerminated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.payGifts.terminate", fields)


class PartnerActivityAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.pay_gift.activity 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.PayGiftCreateParams]
    ) -> res.PayGiftCreated:
        """创建支付有礼全场满额送，仅限仍有权限的存量接入.

        POST /v3/marketing/paygiftactivity/unique-threshold-activity

        Args:
            **fields: PayGiftCreateParams 请求字段。

        Returns:
            res.PayGiftCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.create", fields
        )

    async def list(self, **fields: Unpack[req.PayGiftListParams]) -> res.PayGiftPage:
        """分页查询存量支付有礼活动，页码从零开始.

        GET /v3/marketing/paygiftactivity/activities

        Args:
            **fields: PayGiftListParams 请求字段。

        Returns:
            res.PayGiftPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.list", fields
        )

    async def query(
        self, **fields: Unpack[req.PayGiftGetParams]
    ) -> res.PayGiftActivity:
        """查询存量支付有礼活动详情.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftActivity，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.marketing.payGifts.get", fields)

    async def terminate(
        self, **fields: Unpack[req.PayGiftGetParams]
    ) -> res.PayGiftTerminated:
        """终止存量支付有礼活动，签名正文为空.

        POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate

        Args:
            **fields: PayGiftGetParams 请求字段。

        Returns:
            res.PayGiftTerminated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.terminate", fields
        )
