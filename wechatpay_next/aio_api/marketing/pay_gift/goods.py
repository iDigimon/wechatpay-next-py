"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["GoodsAPI", "PartnerGoodsAPI"]


class GoodsAPI(Resource[Client]):
    """普通商户的 marketing.pay_gift.goods 业务接口."""

    _client_type = Client

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftGoodsPage:
        """查询存量支付有礼活动的指定商品.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftGoodsPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.marketing.payGifts.goods.list", fields)


class PartnerGoodsAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.pay_gift.goods 业务接口."""

    _client_type = PartnerClient

    async def list(
        self, **fields: Unpack[req.PayGiftMembersParams]
    ) -> res.PayGiftGoodsPage:
        """查询存量支付有礼活动的指定商品.

        GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods

        Args:
            **fields: PayGiftMembersParams 请求字段。

        Returns:
            res.PayGiftGoodsPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.payGifts.goods.list", fields
        )
