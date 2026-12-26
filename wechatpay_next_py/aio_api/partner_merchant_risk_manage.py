"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMerchantRiskManageViolationNotificationsAPI(Resource[AsyncExecutor]):
    """partner.merchant_risk_manage.violation_notifications 资源."""

    async def get(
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
        return await self._client._execute(
            "v3.partner.legacyViolationCallbacks.get", fields
        )

    async def delete(self, **fields: Unpack[req.LegacyViolationCallbackParams]) -> None:
        """删除存量商户违规通知地址，删除后无法通过旧接口恢复.

        DELETE /v3/merchant-risk-manage/violation-notifications

        Args:
            **fields: LegacyViolationCallbackParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.legacyViolationCallbacks.remove", fields
        )


class PartnerMerchantRiskManageAPI(Resource[AsyncExecutor]):
    """partner.merchant_risk_manage 资源."""

    @cached_property
    def violation_notifications(
        self,
    ) -> PartnerMerchantRiskManageViolationNotificationsAPI:
        """访问 violation_notifications 资源."""
        return self.__dict__.setdefault(
            "violation_notifications",
            PartnerMerchantRiskManageViolationNotificationsAPI(self._client),
        )
