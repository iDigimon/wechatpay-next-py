"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerWithdrawalAPI"]


class PartnerWithdrawalAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.legacy.withdrawal 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute(
            "v3.partner.ecommerce.legacyCancellations.withdrawals.create", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalGetByOutRequestNoParams]
    ) -> res.LegacyCancellationWithdrawal: ...
    @overload
    async def query(
        self, **fields: Unpack[req.LegacyCancellationWithdrawalGetByApplymentIdParams]
    ) -> res.LegacyCancellationWithdrawal: ...
    async def query(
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
            return await self._client._aexecute(
                "v3.partner.ecommerce.legacyCancellations.withdrawals.getByOutRequestNo",
                fields,
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.legacyCancellations.withdrawals.getByApplymentId",
            fields,
        )
