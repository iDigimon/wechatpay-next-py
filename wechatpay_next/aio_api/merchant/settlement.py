"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerSettlementAPI"]


class PartnerSettlementAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.settlement 业务接口."""

    _client_type = PartnerClient

    async def query(
        self, **fields: Unpack[req.SubSettlementGetParams]
    ) -> res.SubSettlement:
        """查询结算账户.

        GET /v3/apply4sub/sub_merchants/{sub_mchid}/settlement

        Args:
            **fields: SubSettlementGetParams 请求字段。

        Returns:
            res.SubSettlement，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.settlement.get", fields
        )

    async def query_application(
        self, **fields: Unpack[req.SubSettlementGetApplicationParams]
    ) -> res.SubSettlementApplication:
        """查询结算账户修改申请状态.

        GET /v3/apply4sub/sub_merchants/{sub_mchid}/application/{application_no}

        Args:
            **fields: SubSettlementGetApplicationParams 请求字段。

        Returns:
            res.SubSettlementApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.settlement.getApplication", fields
        )

    async def update(
        self, **fields: Unpack[req.SubSettlementModifyParams]
    ) -> res.SubSettlementModifyResponse:
        """修改结算账户.

        POST /v3/apply4sub/sub_merchants/{sub_mchid}/modify-settlement

        Args:
            **fields: SubSettlementModifyParams 请求字段。

        Returns:
            res.SubSettlementModifyResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.settlement.modify", fields
        )
