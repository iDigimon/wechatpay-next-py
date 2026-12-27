"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req

__all__ = ["PartnerRefundAPI", "RefundAPI"]


class PartnerRefundAPI(Resource[PartnerClient]):
    """合作伙伴的 medical.refund 业务接口."""

    _client_type = PartnerClient

    async def notify(
        self, **fields: Unpack[req.PartnerMedicalRefundNotifyParams]
    ) -> None:
        """医保退款成功后主动同步结果.

        POST /v3/med-ins/refunds/notify

        Args:
            **fields: PartnerMedicalRefundNotifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.medical.refunds.notify", fields)


class RefundAPI(Resource[Client]):
    """普通商户的 medical.refund 业务接口."""

    _client_type = Client

    async def notify(self, **fields: Unpack[req.MedicalRefundNotifyParams]) -> None:
        """医保退款成功后主动同步结果.

        POST /v3/med-ins/refunds/notify

        Args:
            **fields: MedicalRefundNotifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.medical.refunds.notify", fields)
