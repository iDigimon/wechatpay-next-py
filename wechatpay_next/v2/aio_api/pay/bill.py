"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class BillAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def download_trade(
        self, **fields: Unpack[models.DownloadBillRequest]
    ) -> bytes:
        """下载交易账单.

        POST /pay/downloadbill。

        Args:
            **fields: DownloadBillRequest 的关键字参数。

        Returns:
            账单文件原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke("pay.downloadBill", fields, bytes)

    async def download_fund_flow(
        self, **fields: Unpack[models.DownloadFundFlowRequest]
    ) -> bytes:
        """下载资金账单.

        POST /pay/downloadfundflow。需要商户双向证书。

        Args:
            **fields: DownloadFundFlowRequest 的关键字参数。

        Returns:
            已核对摘要、笔数和金额的资金账单原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke("pay.downloadFundFlow", fields, bytes)


class PartnerBillAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def download_trade(
        self, **fields: Unpack[models.PartnerDownloadBillRequest]
    ) -> bytes:
        """下载交易账单.

        POST /pay/downloadbill。

        Args:
            **fields: PartnerDownloadBillRequest 的关键字参数。

        Returns:
            账单文件原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke("pay.downloadBill", fields, bytes)

    async def download_fund_flow(
        self, **fields: Unpack[models.PartnerDownloadFundFlowRequest]
    ) -> bytes:
        """下载资金账单.

        POST /pay/downloadfundflow。需要商户双向证书。

        Args:
            **fields: PartnerDownloadFundFlowRequest 的关键字参数。

        Returns:
            已核对摘要、笔数和金额的资金账单原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke("pay.downloadFundFlow", fields, bytes)
