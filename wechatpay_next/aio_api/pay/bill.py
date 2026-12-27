"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["BillAPI", "PartnerBillAPI"]


class BillAPI(Resource[Client]):
    """普通商户的 pay.bill 业务接口."""

    _client_type = Client

    async def apply_fund_flow(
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
        return await self._client._aexecute("v3.bills.fundFlow", fields)

    async def apply_trade(self, **fields: Unpack[req.TradeBillParams]) -> res.Bill:
        """申请交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: TradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.bills.trade", fields)

    async def download(
        self,
        result: Union[res.Bill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file("bill", result, path, **limits)


class PartnerBillAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.bill 业务接口."""

    _client_type = PartnerClient

    async def apply_fund_flow(
        self, **fields: Unpack[req.FundFlowBillParams]
    ) -> res.Bill:
        """申请服务商自身资金账单.

        GET /v3/bill/fundflowbill

        Args:
            **fields: FundFlowBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.bills.fundFlow", fields)

    async def apply_sub_merchant_fund_flow(
        self, **fields: Unpack[req.SubMerchantFundFlowBillParams]
    ) -> res.SubMerchantBill:
        """申请单个子商户的加密资金账单.

        GET /v3/bill/sub-merchant-fundflowbill

        Args:
            **fields: SubMerchantFundFlowBillParams 请求字段。

        Returns:
            res.SubMerchantBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.bills.subMerchantFundFlow", fields
        )

    async def apply_trade(
        self, **fields: Unpack[req.PartnerTradeBillParams]
    ) -> res.Bill:
        """申请全部或指定子商户的交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: PartnerTradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.bills.trade", fields)

    async def download(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file("bill", result, path, **limits)
