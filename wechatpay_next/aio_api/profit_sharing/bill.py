"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["BillAPI", "PartnerBillAPI"]


class BillAPI(Resource[Client]):
    """普通商户的 profit_sharing.bill 业务接口."""

    _client_type = Client

    async def apply(
        self, **fields: Unpack[req.ProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，下载链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: ProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.bills.profitSharing", fields)


class PartnerBillAPI(Resource[PartnerClient]):
    """合作伙伴的 profit_sharing.bill 业务接口."""

    _client_type = PartnerClient

    async def apply(
        self, **fields: Unpack[req.PartnerProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，下载链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: PartnerProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.bills.profitSharing", fields)
