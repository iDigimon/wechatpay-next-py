"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerCancellationAPI"]


class PartnerCancellationAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.legacy.cancellation 业务接口."""

    _client_type = PartnerClient

    async def create(
        self, **fields: Unpack[req.LegacyCancellationCreateParams]
    ) -> res.LegacyCancellationApplication:
        """旧流程提交二级商户注销申请，新增接入优先使用一体化注销提现.

        POST /v3/ecommerce/account/cancel-applications

        Args:
            **fields: LegacyCancellationCreateParams 请求字段。

        Returns:
            res.LegacyCancellationApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.legacyCancellations.create", fields
        )

    async def query(
        self, **fields: Unpack[req.LegacyCancellationGetParams]
    ) -> res.LegacyCancellationApplication:
        """按原商户注销申请单号查旧流程进度，仅普通服务商.

        GET /v3/ecommerce/account/cancel-applications/out-apply-no/{out_apply_no}

        Args:
            **fields: LegacyCancellationGetParams 请求字段。

        Returns:
            res.LegacyCancellationApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.legacyCancellations.get", fields
        )

    async def upload(
        self, **fields: Unpack[req.LegacyCancellationUploadParams]
    ) -> res.LegacyCancellationImage:
        """上传旧版注销申请书图片，签名仅覆盖 file_name 和 file_digest.

        POST /v3/ecommerce/account/cancel-applications/media

        Args:
            **fields: LegacyCancellationUploadParams 请求字段。

        Returns:
            res.LegacyCancellationImage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.legacyCancellations.upload", fields
        )
