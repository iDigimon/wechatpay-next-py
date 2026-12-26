"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantTransferDetailElectronicReceiptsAPI(Resource[AsyncExecutor]):
    """merchant.transfer_detail.electronic_receipts 资源."""

    async def apply(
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
        return await self._client._execute(
            "v3.transferBatches.receipts.applyDetail", fields
        )

    async def get(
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
        return await self._client._execute(
            "v3.transferBatches.receipts.getDetail", fields
        )


class MerchantTransferDetailAPI(Resource[AsyncExecutor]):
    """merchant.transfer_detail 资源."""

    @cached_property
    def electronic_receipts(self) -> MerchantTransferDetailElectronicReceiptsAPI:
        """访问 electronic_receipts 资源."""
        return self.__dict__.setdefault(
            "electronic_receipts",
            MerchantTransferDetailElectronicReceiptsAPI(self._client),
        )
