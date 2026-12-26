"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerApply4SubSubMerchantsSettlementAPI(Resource[AsyncExecutor]):
    """partner.apply4sub.sub_merchants.settlement 资源."""

    async def get(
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
        return await self._client._execute(
            "v3.partner.subMerchants.settlement.get", fields
        )


class PartnerApply4SubSubMerchantsApplicationAPI(Resource[AsyncExecutor]):
    """partner.apply4sub.sub_merchants.application 资源."""

    async def get(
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
        return await self._client._execute(
            "v3.partner.subMerchants.settlement.getApplication", fields
        )


class PartnerApply4SubSubMerchantsAPI(Resource[AsyncExecutor]):
    """partner.apply4sub.sub_merchants 资源."""

    async def modify_settlement(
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
        return await self._client._execute(
            "v3.partner.subMerchants.settlement.modify", fields
        )

    @cached_property
    def settlement(self) -> PartnerApply4SubSubMerchantsSettlementAPI:
        """访问 settlement 资源."""
        return self.__dict__.setdefault(
            "settlement", PartnerApply4SubSubMerchantsSettlementAPI(self._client)
        )

    @cached_property
    def application(self) -> PartnerApply4SubSubMerchantsApplicationAPI:
        """访问 application 资源."""
        return self.__dict__.setdefault(
            "application", PartnerApply4SubSubMerchantsApplicationAPI(self._client)
        )


class PartnerApply4SubAPI(Resource[AsyncExecutor]):
    """partner.apply4sub 资源."""

    @cached_property
    def sub_merchants(self) -> PartnerApply4SubSubMerchantsAPI:
        """访问 sub_merchants 资源."""
        return self.__dict__.setdefault(
            "sub_merchants", PartnerApply4SubSubMerchantsAPI(self._client)
        )
