"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from os import PathLike
from typing import Union

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.download import DownloadLimits
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerBillAPI"]


class PartnerBillAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.bill 业务接口."""

    _client_type = PartnerClient

    async def apply_platform_fund_flow(
        self, **fields: Unpack[req.FundFlowBillParams]
    ) -> res.Bill:
        """申请平台自身资金账单.

        GET /v3/bill/fundflowbill

        Args:
            **fields: FundFlowBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.bills.fundFlow", fields
        )

    async def apply_profit_sharing(
        self, **fields: Unpack[req.PartnerProfitSharingBillParams]
    ) -> res.ProfitSharingBill:
        """申请分账账单，限普通服务商，链接 30 秒内有效.

        GET /v3/profitsharing/bills

        Args:
            **fields: PartnerProfitSharingBillParams 请求字段。

        Returns:
            res.ProfitSharingBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.bills.profitSharing", fields
        )

    async def apply_sub_merchant_fund_flow(
        self, **fields: Unpack[req.EcommerceFundFlowBillParams]
    ) -> res.SubMerchantBill:
        """申请全部二级商户加密资金账单.

        GET /v3/ecommerce/bill/fundflowbill

        Args:
            **fields: EcommerceFundFlowBillParams 请求字段。

        Returns:
            res.SubMerchantBill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.bills.subMerchantFundFlow", fields
        )

    async def apply_trade(
        self, **fields: Unpack[req.PartnerTradeBillParams]
    ) -> res.Bill:
        """申请平台全部或指定二级商户的交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: PartnerTradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.ecommerce.bills.trade", fields)

    async def download(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""
        return await self._client._adownload.ecommerce_bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""
        return await self._client._adownload._to_file(
            "ecommerce_bill", result, path, **limits
        )
