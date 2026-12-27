"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerMerchantAPI"]


class PartnerMerchantAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.merchant 业务接口."""

    _client_type = PartnerClient

    async def apply(
        self, **fields: Unpack[req.EcommerceApplicationCreateParams]
    ) -> res.EcommerceApplicationCreated:
        """提交平台二级商户进件申请.

        POST /v3/ecommerce/applyments/

        Args:
            **fields: EcommerceApplicationCreateParams 请求字段。

        Returns:
            res.EcommerceApplicationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.applications.create", fields
        )

    async def list_by_subject(
        self, **fields: Unpack[req.EcommerceSubjectListParams]
    ) -> res.EcommerceSubjectList:
        """按主体类型和证件号码分页查询子商户列表.

        GET /v3/ecommerce/subject-sub-merchants

        Args:
            **fields: EcommerceSubjectListParams 请求字段。

        Returns:
            res.EcommerceSubjectList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.subjects.listSubMerchants", fields
        )

    @overload
    async def query_application(
        self, **fields: Unpack[req.EcommerceApplicationGetByOutRequestNoParams]
    ) -> res.EcommerceApplication: ...
    @overload
    async def query_application(
        self, **fields: Unpack[req.EcommerceApplicationGetByApplymentIdParams]
    ) -> res.EcommerceApplication: ...
    async def query_application(
        self, **fields: Unpack[req.EcommerceApplicationGetParams]
    ) -> res.EcommerceApplication:
        """按业务申请编号查询二级商户申请状态或按微信支付申请单号查询二级商户申请状态.

        GET /v3/ecommerce/applyments/out-request-no/{out_request_no}
        GET /v3/ecommerce/applyments/{applyment_id}

        Args:
            **fields: EcommerceApplicationGetParams 请求字段。

        Returns:
            res.EcommerceApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.applications.getByOutRequestNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.applications.getByApplymentId", fields
        )

    @overload
    async def revoke_application(
        self, **fields: Unpack[req.EcommerceApplicationRevokeByOutRequestNoParams]
    ) -> res.EcommerceApplicationRevoked: ...
    @overload
    async def revoke_application(
        self, **fields: Unpack[req.EcommerceApplicationRevokeByApplymentIdParams]
    ) -> res.EcommerceApplicationRevoked: ...
    async def revoke_application(
        self, **fields: Unpack[req.EcommerceApplicationRevokeParams]
    ) -> res.EcommerceApplicationRevoked:
        """按业务申请编号撤销二级商户进件申请或按微信支付申请单号撤销二级商户进件申请.

        POST /v3/ecommerce/applyments/out-request-no/{out_request_no}/revoke
        POST /v3/ecommerce/applyments/{applyment_id}/revoke

        Args:
            **fields: EcommerceApplicationRevokeParams 请求字段。

        Returns:
            res.EcommerceApplicationRevoked，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_request_no" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.applications.revokeByOutRequestNo", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.applications.revokeByApplymentId", fields
        )
