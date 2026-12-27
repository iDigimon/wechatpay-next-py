"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerCancellationAPI"]


class PartnerCancellationAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.cancellation 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.EcommerceCancellationCreateParams]
    ) -> res.EcommerceCancellationCreated:
        """提交二级商户注销或注销提现申请.

        POST /v3/ecommerce/account/apply-cancel-withdraw

        Args:
            **fields: EcommerceCancellationCreateParams 请求字段。

        Returns:
            res.EcommerceCancellationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.cancellations.create", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceCancellationGetByOutRequestNoParams]
    ) -> res.EcommerceCancellation: ...
    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceCancellationGetByApplymentIdParams]
    ) -> res.EcommerceCancellation: ...
    async def query(
        self, **fields: Unpack[req.EcommerceCancellationGetParams]
    ) -> res.EcommerceCancellation:
        """按商户申请单号查询注销提现状态或按微信支付申请单号查询注销提现状态.

        GET /v3/ecommerce/account/apply-cancel-withdraw/out-request-no/{out_request_no}
        GET /v3/ecommerce/account/apply-cancel-withdraw/applyment-id/{applyment_id}

        Args:
            **fields: EcommerceCancellationGetParams 请求字段。

        Returns:
            res.EcommerceCancellation，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.cancellations.getByOutRequestNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.cancellations.getByApplymentId", fields
        )

    async def validate(
        self, **fields: Unpack[req.EcommerceCancellationValidateParams]
    ) -> res.EcommerceCancellationEligibility:
        """校验二级商户注销资格并查询实时余额.

        GET /v3/ecommerce/account/apply-cancel-withdraw/validate-cancel/{sub_mchid}

        Args:
            **fields: EcommerceCancellationValidateParams 请求字段。

        Returns:
            res.EcommerceCancellationEligibility，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.cancellations.validate", fields
        )
