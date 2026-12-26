"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from os import PathLike
from typing import Union, overload

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantTransferBatchesDetailsAPI(Resource[AsyncExecutor]):
    """merchant.transfer.batches.details 资源."""

    @overload
    async def get(
        self, **fields: Unpack[req.LegacyBatchDetailByBatchIdParams]
    ) -> res.LegacyBatchDetail: ...
    @overload
    async def get(
        self, **fields: Unpack[req.LegacyBatchDetailByOutBatchNoParams]
    ) -> res.LegacyBatchDetail: ...
    async def get(
        self, **fields: Unpack[req.LegacyBatchDetailParams]
    ) -> res.LegacyBatchDetail:
        """按微信批次和明细单号查询或按商家批次和明细单号查询.

        GET /v3/transfer/batches/batch-id/{batch_id}/details/detail-id/{detail_id}
        GET /v3/transfer/batches/out-batch-no/{out_batch_no}/details/out-detail-no/{out_detail_no}

        Args:
            **fields: LegacyBatchDetailParams 请求字段。

        Returns:
            res.LegacyBatchDetail，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "batch_id" in fields:
            return await self._client._execute(
                "v3.transferBatches.getDetailByBatchId", fields
            )
        return await self._client._execute(
            "v3.transferBatches.getDetailByOutBatchNo", fields
        )


class MerchantTransferBatchesAPI(Resource[AsyncExecutor]):
    """merchant.transfer.batches 资源."""

    async def create(
        self, **fields: Unpack[req.LegacyBatchCreateParams]
    ) -> res.LegacyBatchCreated:
        """发起存量商家批次转账.

        POST /v3/transfer/batches

        Args:
            **fields: LegacyBatchCreateParams 请求字段。

        Returns:
            res.LegacyBatchCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transferBatches.create", fields)

    @overload
    async def get(
        self, **fields: Unpack[req.LegacyBatchGetByBatchIdParams]
    ) -> res.LegacyBatchQuery: ...
    @overload
    async def get(
        self, **fields: Unpack[req.LegacyBatchGetByOutBatchNoParams]
    ) -> res.LegacyBatchQuery: ...
    async def get(
        self, **fields: Unpack[req.LegacyBatchGetParams]
    ) -> res.LegacyBatchQuery:
        """按微信批次单号查询或按商家批次单号查询.

        GET /v3/transfer/batches/batch-id/{batch_id}
        GET /v3/transfer/batches/out-batch-no/{out_batch_no}

        Args:
            **fields: LegacyBatchGetParams 请求字段。

        Returns:
            res.LegacyBatchQuery，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "batch_id" in fields:
            return await self._client._execute(
                "v3.transferBatches.getByBatchId", fields
            )
        return await self._client._execute("v3.transferBatches.getByOutBatchNo", fields)

    @cached_property
    def details(self) -> MerchantTransferBatchesDetailsAPI:
        """访问 details 资源."""
        return self.__dict__.setdefault(
            "details", MerchantTransferBatchesDetailsAPI(self._client)
        )


class MerchantTransferBillReceiptAPI(Resource[AsyncExecutor]):
    """merchant.transfer.bill_receipt 资源."""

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
        return await self._client._execute("v3.transferBatches.receipts.apply", fields)

    async def get(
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
        return await self._client._execute("v3.transferBatches.receipts.get", fields)

    async def download(
        self,
        result: Union[res.LegacyBatchReceipt, res.LegacyDetailReceipt],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.batch_receipt(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.LegacyBatchReceipt, res.LegacyDetailReceipt],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file(
            "batch_receipt", result, path, **limits
        )


class MerchantTransferAPI(Resource[AsyncExecutor]):
    """merchant.transfer 资源."""

    @cached_property
    def batches(self) -> MerchantTransferBatchesAPI:
        """访问 batches 资源."""
        return self.__dict__.setdefault(
            "batches", MerchantTransferBatchesAPI(self._client)
        )

    @cached_property
    def bill_receipt(self) -> MerchantTransferBillReceiptAPI:
        """访问 bill_receipt 资源."""
        return self.__dict__.setdefault(
            "bill_receipt", MerchantTransferBillReceiptAPI(self._client)
        )
