"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerBankAPI"]


class PartnerBankAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.bank 业务接口."""

    _client_type = PartnerClient

    async def list_branches(
        self, **fields: Unpack[req.BankBranchListParams]
    ) -> res.BankBranchList:
        """查询支行列表.

        GET /v3/capital/capitallhh/banks/{bank_alias_code}/branches

        Args:
            **fields: BankBranchListParams 请求字段。

        Returns:
            res.BankBranchList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.banks.branches", fields)

    async def list_corporate(
        self, **fields: Unpack[req.BankListParams]
    ) -> res.BankList:
        """查询对公银行列表.

        GET /v3/capital/capitallhh/banks/corporate-banking

        Args:
            **fields: BankListParams 请求字段。

        Returns:
            res.BankList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.banks.corporate", fields)

    async def list_personal(self, **fields: Unpack[req.BankListParams]) -> res.BankList:
        """查询对私银行列表.

        GET /v3/capital/capitallhh/banks/personal-banking

        Args:
            **fields: BankListParams 请求字段。

        Returns:
            res.BankList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.banks.personal", fields)
