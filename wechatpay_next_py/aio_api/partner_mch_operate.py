"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMchOperateRiskWithdrawlApplyAPI(Resource[AsyncExecutor]):
    """partner.mch_operate.risk.withdrawl_apply 资源."""

    async def create(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalCreateParams]
    ) -> res.LegacyCancellationWithdrawalCreated:
        """旧流程为已注销二级商户提交余额提现申请，结果不明时先查原单.

        POST /v3/mch_operate/risk/withdrawl-apply

        Args:
            **fields: LegacyCancellationWithdrawalCreateParams 请求字段。

        Returns:
            res.LegacyCancellationWithdrawalCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.legacyCancellations.withdrawals.create", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalGetByOutRequestNoParams]
    ) -> res.LegacyCancellationWithdrawal: ...
    @overload
    async def get(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalGetByApplymentIdParams]
    ) -> res.LegacyCancellationWithdrawal: ...
    async def get(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalGetParams]
    ) -> res.LegacyCancellationWithdrawal:
        """按商户提现申请单号查询旧流程出款状态与银行退票或按微信支付提现申请单号查询旧流程出款状态与银行退票.

        GET /v3/mch_operate/risk/withdrawl-apply/out-request-no/{out_request_no}
        GET /v3/mch_operate/risk/withdrawl-apply/applyment-id/{applyment_id}

        Args:
            **fields: LegacyCancellationWithdrawalGetParams 请求字段。

        Returns:
            res.LegacyCancellationWithdrawal，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._execute(
                "v3.partner.ecommerce.legacyCancellations.withdrawals.getByOutRequestNo",
                fields,
            )
        return await self._client._execute(
            "v3.partner.ecommerce.legacyCancellations.withdrawals.getByApplymentId",
            fields,
        )


class PartnerMchOperateRiskAPI(Resource[AsyncExecutor]):
    """partner.mch_operate.risk 资源."""

    @cached_property
    def withdrawl_apply(self) -> PartnerMchOperateRiskWithdrawlApplyAPI:
        """访问 withdrawl_apply 资源."""
        return self.__dict__.setdefault(
            "withdrawl_apply", PartnerMchOperateRiskWithdrawlApplyAPI(self._client)
        )


class PartnerMchOperateAPI(Resource[AsyncExecutor]):
    """partner.mch_operate 资源."""

    @cached_property
    def risk(self) -> PartnerMchOperateRiskAPI:
        """访问 risk 资源."""
        return self.__dict__.setdefault("risk", PartnerMchOperateRiskAPI(self._client))
