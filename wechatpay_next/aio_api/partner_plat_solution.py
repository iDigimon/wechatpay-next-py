"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerPlatSolutionEcommerceWithdrawDayEndBalanceWithdrawAPI(
    Resource[AsyncExecutor]
):
    """partner.plat_solution.ecommerce.withdraw.day_end_balance_withdraw 资源."""

    async def create(
        self, **fields: Unpack[req.EcommerceWithdrawalDayEndCreateParams]
    ) -> res.EcommerceWithdrawalDayEndDetail:
        """发起二级商户按日终余额预约提现并保留原单参数.

        POST /v3/platsolution/ecommerce/withdraw/day-end-balance-withdraw

        Args:
            **fields: EcommerceWithdrawalDayEndCreateParams 请求字段。

        Returns:
            res.EcommerceWithdrawalDayEndDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.dayEnd.create", fields
        )

    async def get(
        self, **fields: Unpack[req.EcommerceWithdrawalDayEndGetParams]
    ) -> res.EcommerceWithdrawalDayEndDetail:
        """按商户单号查询二级商户按日终余额预约提现状态.

        GET /v3/platsolution/ecommerce/withdraw/day-end-balance-withdraw/out-request-no/{out_request_no}

        Args:
            **fields: EcommerceWithdrawalDayEndGetParams 请求字段。

        Returns:
            res.EcommerceWithdrawalDayEndDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.withdrawals.dayEnd.get", fields
        )


class PartnerPlatSolutionEcommerceWithdrawAPI(Resource[AsyncExecutor]):
    """partner.plat_solution.ecommerce.withdraw 资源."""

    @cached_property
    def day_end_balance_withdraw(
        self,
    ) -> PartnerPlatSolutionEcommerceWithdrawDayEndBalanceWithdrawAPI:
        """访问 day_end_balance_withdraw 资源."""
        return self.__dict__.setdefault(
            "day_end_balance_withdraw",
            PartnerPlatSolutionEcommerceWithdrawDayEndBalanceWithdrawAPI(self._client),
        )


class PartnerPlatSolutionEcommerceAPI(Resource[AsyncExecutor]):
    """partner.plat_solution.ecommerce 资源."""

    @cached_property
    def withdraw(self) -> PartnerPlatSolutionEcommerceWithdrawAPI:
        """访问 withdraw 资源."""
        return self.__dict__.setdefault(
            "withdraw", PartnerPlatSolutionEcommerceWithdrawAPI(self._client)
        )


class PartnerPlatSolutionAPI(Resource[AsyncExecutor]):
    """partner.plat_solution 资源."""

    @cached_property
    def ecommerce(self) -> PartnerPlatSolutionEcommerceAPI:
        """访问 ecommerce 资源."""
        return self.__dict__.setdefault(
            "ecommerce", PartnerPlatSolutionEcommerceAPI(self._client)
        )
