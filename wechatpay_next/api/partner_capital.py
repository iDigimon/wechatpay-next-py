"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import Executor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerCapitalCapitalLhhBanksAPI(Resource[Executor]):
    """partner.capital.capital_lhh.banks 资源."""

    def personal_banking(self, **fields: Unpack[req.BankListParams]) -> res.BankList:
        """查询对私银行列表.

        GET /v3/capital/capitallhh/banks/personal-banking

        Args:
            **fields: BankListParams 请求字段。

        Returns:
            res.BankList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.partner.banks.personal", fields)

    def corporate_banking(self, **fields: Unpack[req.BankListParams]) -> res.BankList:
        """查询对公银行列表.

        GET /v3/capital/capitallhh/banks/corporate-banking

        Args:
            **fields: BankListParams 请求字段。

        Returns:
            res.BankList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute("v3.partner.banks.corporate", fields)

    def branches(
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
        return self._client._execute("v3.partner.banks.branches", fields)


class PartnerCapitalCapitalLhhAPI(Resource[Executor]):
    """partner.capital.capital_lhh 资源."""

    @cached_property
    def banks(self) -> PartnerCapitalCapitalLhhBanksAPI:
        """访问 banks 资源."""
        return self.__dict__.setdefault(
            "banks", PartnerCapitalCapitalLhhBanksAPI(self._client)
        )


class PartnerCapitalAPI(Resource[Executor]):
    """partner.capital 资源."""

    @cached_property
    def capital_lhh(self) -> PartnerCapitalCapitalLhhAPI:
        """访问 capital_lhh 资源."""
        return self.__dict__.setdefault(
            "capital_lhh", PartnerCapitalCapitalLhhAPI(self._client)
        )
