"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerMediaAPI"]


class PartnerMediaAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.media 业务接口."""

    _client_type = PartnerClient

    async def upload(
        self, **fields: Unpack[req.PartnerMediaUploadParams]
    ) -> res.PartnerMedia:
        """上传图片或 PDF.

        POST /v3/merchant/media/upload

        Args:
            **fields: PartnerMediaUploadParams 请求字段。

        Returns:
            res.PartnerMedia，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.media.upload", fields)

    async def upload_video(
        self, **fields: Unpack[req.PartnerMediaUploadParams]
    ) -> res.PartnerMedia:
        """上传视频.

        POST /v3/merchant/media/video_upload

        Args:
            **fields: PartnerMediaUploadParams 请求字段。

        Returns:
            res.PartnerMedia，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.media.uploadVideo", fields)
