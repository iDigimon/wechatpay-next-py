"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerReturnOrderAPI", "ReturnOrderAPI"]


class PartnerReturnOrderAPI(Resource[PartnerClient]):
    """合作伙伴的 profit_sharing.return_order 业务接口."""

    _client_type = PartnerClient

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateByOrderIdParams]
    ) -> res.PartnerProfitSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateByOutOrderNoParams]
    ) -> res.PartnerProfitSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.PartnerProfitSharingReturnCreateParams]
    ) -> res.PartnerProfitSharingReturn:
        """代特约商户向商户号接收方申请分账回退.

        POST /v3/profitsharing/return-orders

        Args:
            **fields: PartnerProfitSharingReturnCreateParams 请求字段。

        Returns:
            res.PartnerProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.profitSharing.returns.create", fields
        )

    async def query(
        self, **fields: Unpack[req.PartnerProfitSharingReturnGetParams]
    ) -> res.PartnerProfitSharingReturn:
        """按特约商户号及原商户单号查询分账回退结果.

        GET /v3/profitsharing/return-orders/{out_return_no}

        Args:
            **fields: PartnerProfitSharingReturnGetParams 请求字段。

        Returns:
            res.PartnerProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.profitSharing.returns.get", fields
        )


class ReturnOrderAPI(Resource[Client]):
    """普通商户的 profit_sharing.return_order 业务接口."""

    _client_type = Client

    @overload
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateByOrderIdParams]
    ) -> res.ProfitSharingReturn: ...
    @overload
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateByOutOrderNoParams]
    ) -> res.ProfitSharingReturn: ...
    async def create(
        self, **fields: Unpack[req.ProfitSharingReturnCreateParams]
    ) -> res.ProfitSharingReturn:
        """向商户号接收方申请分账回退.

        POST /v3/profitsharing/return-orders

        Args:
            **fields: ProfitSharingReturnCreateParams 请求字段。

        Returns:
            res.ProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.returns.create", fields)

    async def query(
        self, **fields: Unpack[req.ProfitSharingReturnGetParams]
    ) -> res.ProfitSharingReturn:
        """按商户回退单号和商户分账单号查询分账回退结果.

        GET /v3/profitsharing/return-orders/{out_return_no}

        Args:
            **fields: ProfitSharingReturnGetParams 请求字段。

        Returns:
            res.ProfitSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.profitSharing.returns.get", fields)
