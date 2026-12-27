"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerRiskAPI"]


class PartnerRiskAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.risk 业务接口."""

    _client_type = PartnerClient

    async def delete_violation_notification(
        self, **fields: Unpack[req.LegacyViolationCallbackParams]
    ) -> None:
        """删除存量商户违规通知地址，删除后无法通过旧接口恢复.

        DELETE /v3/merchant-risk-manage/violation-notifications

        Args:
            **fields: LegacyViolationCallbackParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.legacyViolationCallbacks.remove", fields
        )

    async def query_limitations(
        self, **fields: Unpack[req.SubMerchantLimitationsParams]
    ) -> res.SubMerchantLimitations:
        """查询子商户管控情况.

        GET /v3/mch-operation-manage/merchant-limitations/sub-mchid/{sub_mchid}

        Args:
            **fields: SubMerchantLimitationsParams 请求字段。

        Returns:
            res.SubMerchantLimitations，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.limitations.get", fields
        )

    async def query_verification(
        self, **fields: Unpack[req.InactiveVerificationGetParams]
    ) -> res.InactiveVerification:
        """查询不活跃商户身份核实结果.

        GET /v3/compliance/inactive-merchant-identity-verification/merchants/{sub_mchid}/verifications/{verification_id}

        Args:
            **fields: InactiveVerificationGetParams 请求字段。

        Returns:
            res.InactiveVerification，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.verifications.get", fields
        )

    async def query_violation_notification(
        self, **fields: Unpack[req.LegacyViolationCallbackParams]
    ) -> res.LegacyViolationAddress:
        """查询存量商户违规通知地址.

        GET /v3/merchant-risk-manage/violation-notifications

        Args:
            **fields: LegacyViolationCallbackParams 请求字段。

        Returns:
            res.LegacyViolationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.legacyViolationCallbacks.get", fields
        )

    async def start_verification(
        self, **fields: Unpack[req.InactiveVerificationCreateParams]
    ) -> res.InactiveVerificationCreated:
        """发起不活跃商户身份核实.

        POST /v3/compliance/inactive-merchant-identity-verification/merchants

        Args:
            **fields: InactiveVerificationCreateParams 请求字段。

        Returns:
            res.InactiveVerificationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.subMerchants.verifications.create", fields
        )
