"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ReceiptAPI"]


class ReceiptAPI(Resource[Client]):
    """普通商户的 transfer.batch.receipt 业务接口."""

    _client_type = Client

    async def apply(
        self, **fields: Unpack[req.LegacyBatchReceiptParams]
    ) -> res.LegacyBatchReceipt:
        """申请批次电子回单.

        POST /v3/transfer/bill-receipt

        Args:
            **fields: LegacyBatchReceiptParams 请求字段。

        Returns:
            res.LegacyBatchReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transferBatches.receipts.apply", fields)

    async def apply_detail(
        self, **fields: Unpack[req.LegacyBatchDetailReceiptParams]
    ) -> res.LegacyDetailReceipt:
        """申请转账明细电子回单.

        POST /v3/transfer-detail/electronic-receipts

        Args:
            **fields: LegacyBatchDetailReceiptParams 请求字段。

        Returns:
            res.LegacyDetailReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.transferBatches.receipts.applyDetail", fields
        )

    async def query(
        self, **fields: Unpack[req.LegacyBatchReceiptParams]
    ) -> res.LegacyBatchReceipt:
        """查询批次电子回单.

        GET /v3/transfer/bill-receipt/{out_batch_no}

        Args:
            **fields: LegacyBatchReceiptParams 请求字段。

        Returns:
            res.LegacyBatchReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transferBatches.receipts.get", fields)

    async def query_detail(
        self, **fields: Unpack[req.LegacyBatchDetailReceiptParams]
    ) -> res.LegacyDetailReceipt:
        """查询转账明细电子回单.

        GET /v3/transfer-detail/electronic-receipts

        Args:
            **fields: LegacyBatchDetailReceiptParams 请求字段。

        Returns:
            res.LegacyDetailReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.transferBatches.receipts.getDetail", fields
        )

    async def download(
        self,
        result: Union[res.LegacyBatchReceipt, res.LegacyDetailReceipt],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.batch_receipt(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.LegacyBatchReceipt, res.LegacyDetailReceipt],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file(
            "batch_receipt", result, path, **limits
        )
