"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerComplianceInactiveMerchantIdentityVerificationMerchantsVerificationsAPI(
    Resource[AsyncExecutor]
):
    """partner.compliance.inactive_merchant_identity_verification.merchants.verifications 资源."""

    async def get(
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
        return await self._client._execute(
            "v3.partner.subMerchants.verifications.get", fields
        )


class PartnerComplianceInactiveMerchantIdentityVerificationMerchantsAPI(
    Resource[AsyncExecutor]
):
    """partner.compliance.inactive_merchant_identity_verification.merchants 资源."""

    async def create(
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
        return await self._client._execute(
            "v3.partner.subMerchants.verifications.create", fields
        )

    @cached_property
    def verifications(
        self,
    ) -> PartnerComplianceInactiveMerchantIdentityVerificationMerchantsVerificationsAPI:
        """访问 verifications 资源."""
        return self.__dict__.setdefault(
            "verifications",
            PartnerComplianceInactiveMerchantIdentityVerificationMerchantsVerificationsAPI(
                self._client
            ),
        )


class PartnerComplianceInactiveMerchantIdentityVerificationAPI(Resource[AsyncExecutor]):
    """partner.compliance.inactive_merchant_identity_verification 资源."""

    @cached_property
    def merchants(
        self,
    ) -> PartnerComplianceInactiveMerchantIdentityVerificationMerchantsAPI:
        """访问 merchants 资源."""
        return self.__dict__.setdefault(
            "merchants",
            PartnerComplianceInactiveMerchantIdentityVerificationMerchantsAPI(
                self._client
            ),
        )


class PartnerComplianceAPI(Resource[AsyncExecutor]):
    """partner.compliance 资源."""

    @cached_property
    def inactive_merchant_identity_verification(
        self,
    ) -> PartnerComplianceInactiveMerchantIdentityVerificationAPI:
        """访问 inactive_merchant_identity_verification 资源."""
        return self.__dict__.setdefault(
            "inactive_merchant_identity_verification",
            PartnerComplianceInactiveMerchantIdentityVerificationAPI(self._client),
        )
