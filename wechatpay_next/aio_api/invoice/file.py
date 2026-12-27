"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import Literal, Optional

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerFileAPI"]


class PartnerFileAPI(Resource[PartnerClient]):
    """合作伙伴的 invoice.file 业务接口."""

    _client_type = PartnerClient

    async def query(
        self, **fields: Unpack[req.InvoiceFilesGetParams]
    ) -> res.InvoiceFiles:
        """获取电子发票文件下载信息.

        GET /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/fapiao-files

        Args:
            **fields: InvoiceFilesGetParams 请求字段。

        Returns:
            res.InvoiceFiles，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.invoice.files.get", fields)

    async def upload(
        self, **fields: Unpack[req.InvoiceFileUploadParams]
    ) -> res.InvoiceFileUpload:
        """上传自行开具的 PDF 电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/upload-fapiao-file

        Args:
            **fields: InvoiceFileUploadParams 请求字段。

        Returns:
            res.InvoiceFileUpload，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.invoice.files.upload", fields)

    async def download(
        self,
        result: res.InvoiceFiles,
        *,
        fapiao_id: str,
        openid: str,
        invoice_no: str,
        invoice_code: Optional[str] = None,
        file_format: Optional[Literal["PDF", "XML", "OFD"]] = None,
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """凭本客户端的 result、发票标识和格式按 limits 下载发票字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.invoice(
            result,
            fapiao_id=fapiao_id,
            openid=openid,
            invoice_no=invoice_no,
            invoice_code=invoice_code,
            file_format=file_format,
            **limits,
        )
