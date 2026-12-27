"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union, overload

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ReceiptAPI"]


class ReceiptAPI(Resource[Client]):
    """普通商户的 transfer.receipt 业务接口."""

    _client_type = Client

    @overload
    def apply(
        self, **fields: Unpack[req.TransferReceiptByOutBillNoParams]
    ) -> res.TransferReceiptApplication: ...
    @overload
    def apply(
        self, **fields: Unpack[req.TransferReceiptByTransferBillNoParams]
    ) -> res.TransferReceiptApplication: ...
    def apply(
        self, **fields: Unpack[req.TransferReceiptParams]
    ) -> res.TransferReceiptApplication:
        """按商户转账单号申请电子回单或按微信转账单号申请电子回单.

        POST /v3/fund-app/mch-transfer/elecsign/out-bill-no
        POST /v3/fund-app/mch-transfer/elecsign/transfer-bill-no

        Args:
            **fields: TransferReceiptParams 请求字段。

        Returns:
            res.TransferReceiptApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return self._client._execute(
                "v3.transfers.receipts.applyByOutBillNo", fields
            )
        return self._client._execute(
            "v3.transfers.receipts.applyByTransferBillNo", fields
        )

    @overload
    def query(
        self, **fields: Unpack[req.TransferReceiptByOutBillNoParams]
    ) -> res.TransferReceipt: ...
    @overload
    def query(
        self, **fields: Unpack[req.TransferReceiptByTransferBillNoParams]
    ) -> res.TransferReceipt: ...
    def query(self, **fields: Unpack[req.TransferReceiptParams]) -> res.TransferReceipt:
        """按商户转账单号查询电子回单或按微信转账单号查询电子回单.

        GET /v3/fund-app/mch-transfer/elecsign/out-bill-no/{out_bill_no}
        GET /v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{transfer_bill_no}

        Args:
            **fields: TransferReceiptParams 请求字段。

        Returns:
            res.TransferReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return self._client._execute("v3.transfers.receipts.getByOutBillNo", fields)
        return self._client._execute(
            "v3.transfers.receipts.getByTransferBillNo", fields
        )

    def download(
        self, result: res.TransferReceipt, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return self._client._download.receipt(result, **limits)

    def download_to_file(
        self,
        result: res.TransferReceipt,
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return self._client._download._to_file("receipt", result, path, **limits)
