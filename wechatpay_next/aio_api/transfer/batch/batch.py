"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["BatchAPI"]


class BatchAPI(Resource[Client]):
    """普通商户的 transfer.batch.batch 业务接口."""

    _client_type = Client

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
        return await self._client._aexecute("v3.transferBatches.create", fields)

    @overload
    async def query(
        self, **fields: Unpack[req.LegacyBatchGetByBatchIdParams]
    ) -> res.LegacyBatchQuery: ...
    @overload
    async def query(
        self, **fields: Unpack[req.LegacyBatchGetByOutBatchNoParams]
    ) -> res.LegacyBatchQuery: ...
    async def query(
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
            return await self._client._aexecute(
                "v3.transferBatches.getByBatchId", fields
            )
        return await self._client._aexecute(
            "v3.transferBatches.getByOutBatchNo", fields
        )

    @overload
    async def query_detail(
        self, **fields: Unpack[req.LegacyBatchDetailByBatchIdParams]
    ) -> res.LegacyBatchDetail: ...
    @overload
    async def query_detail(
        self, **fields: Unpack[req.LegacyBatchDetailByOutBatchNoParams]
    ) -> res.LegacyBatchDetail: ...
    async def query_detail(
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
            return await self._client._aexecute(
                "v3.transferBatches.getDetailByBatchId", fields
            )
        return await self._client._aexecute(
            "v3.transferBatches.getDetailByOutBatchNo", fields
        )
