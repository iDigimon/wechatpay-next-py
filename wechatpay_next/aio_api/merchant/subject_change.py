"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerSubjectChangeAPI"]


class PartnerSubjectChangeAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.subject_change 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.EcommerceSubjectChangeCreateParams]
    ) -> res.EcommerceSubjectChangeCreated:
        """提交商户主体资料变更申请.

        POST /v3/mchalterapply/mchsubjectalterapplyment

        Args:
            **fields: EcommerceSubjectChangeCreateParams 请求字段。

        Returns:
            res.EcommerceSubjectChangeCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subjectChanges.create", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceSubjectChangeGetByMerchantCodeParams]
    ) -> res.EcommerceSubjectChange: ...
    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceSubjectChangeGetByApplyIdParams]
    ) -> res.EcommerceSubjectChange: ...
    async def query(
        self, **fields: Unpack[req.EcommerceSubjectChangeGetParams]
    ) -> res.EcommerceSubjectChange:
        """按商户号和业务申请编号查询主体变更申请或按微信支付申请单号查询主体变更申请.

        GET /v3/mchalterapply/mchsubjectalterapplyment/merchant/{merchant_code}/out-request-no/{out_request_no}
        GET /v3/mchalterapply/mchsubjectalterapplyment/{apply_id}

        Args:
            **fields: EcommerceSubjectChangeGetParams 请求字段。

        Returns:
            res.EcommerceSubjectChange，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "merchant_code" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.subjectChanges.getByOutRequestNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.subjectChanges.getByApplyId", fields
        )

    async def revoke(
        self, **fields: Unpack[req.EcommerceSubjectChangeRevokeParams]
    ) -> res.EcommerceSubjectChangeRevoked:
        """撤销编辑中、审核中或已驳回的主体变更申请，检查 result 确认是否成功.

        POST /v3/mchalterapply/mchsubjectalterapplyment/{apply_id}/revoke

        Args:
            **fields: EcommerceSubjectChangeRevokeParams 请求字段。

        Returns:
            res.EcommerceSubjectChangeRevoked，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subjectChanges.revoke", fields
        )
