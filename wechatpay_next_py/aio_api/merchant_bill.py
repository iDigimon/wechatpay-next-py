"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantBillAPI(Resource[AsyncExecutor]):
    """merchant.bill 资源."""

    async def trade_bill(self, **fields: Unpack[req.TradeBillParams]) -> res.Bill:
        """申请交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: TradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.bills.trade", fields)

    async def fund_flow_bill(
        self, **fields: Unpack[req.FundFlowBillParams]
    ) -> res.Bill:
        """申请资金账单.

        GET /v3/bill/fundflowbill

        Args:
            **fields: FundFlowBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.bills.fundFlow", fields)

    async def download(
        self,
        result: Union[res.Bill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file("bill", result, path, **limits)
