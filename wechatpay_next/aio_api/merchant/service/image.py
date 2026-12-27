"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ImageAPI", "PartnerImageAPI"]


class ImageAPI(Resource[Client]):
    """普通商户的 merchant.service.image 业务接口."""

    _client_type = Client

    async def download(
        self, **fields: Unpack[req.ComplaintImageDownloadParams]
    ) -> bytes:
        """下载投诉图片凭证.

        GET /v3/merchant-service/images/{media_id}

        Args:
            **fields: ComplaintImageDownloadParams 请求字段。

        Returns:
            bytes，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.complaints.images.download", fields)

    async def upload(
        self, **fields: Unpack[req.ComplaintImageUploadParams]
    ) -> res.ComplaintImageUploaded:
        """上传投诉反馈图片.

        POST /v3/merchant-service/images/upload

        Args:
            **fields: ComplaintImageUploadParams 请求字段。

        Returns:
            res.ComplaintImageUploaded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.complaints.images.upload", fields)


class PartnerImageAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.service.image 业务接口."""

    _client_type = PartnerClient

    async def download(
        self, **fields: Unpack[req.ComplaintImageDownloadParams]
    ) -> bytes:
        """下载投诉图片凭证.

        GET /v3/merchant-service/images/{media_id}

        Args:
            **fields: ComplaintImageDownloadParams 请求字段。

        Returns:
            bytes，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.images.download", fields
        )

    async def upload(
        self, **fields: Unpack[req.ComplaintImageUploadParams]
    ) -> res.ComplaintImageUploaded:
        """上传投诉反馈图片.

        POST /v3/merchant-service/images/upload

        Args:
            **fields: ComplaintImageUploadParams 请求字段。

        Returns:
            res.ComplaintImageUploaded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.complaints.images.upload", fields
        )
