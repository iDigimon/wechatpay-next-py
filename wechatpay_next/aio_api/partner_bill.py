"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from os import PathLike
from typing import Union

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerBillTradeBillAPI(Resource[AsyncExecutor]):
    """partner.bill.trade_bill 资源."""

    async def __call__(self, **fields: Unpack[req.PartnerTradeBillParams]) -> res.Bill:
        """申请全部或指定子商户的交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: PartnerTradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.bills.trade", fields)

    async def ecommerce(self, **fields: Unpack[req.PartnerTradeBillParams]) -> res.Bill:
        """申请平台全部或指定二级商户的交易账单.

        GET /v3/bill/tradebill

        Args:
            **fields: PartnerTradeBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.ecommerce.bills.trade", fields)


class PartnerBillFundFlowBillAPI(Resource[AsyncExecutor]):
    """partner.bill.fund_flow_bill 资源."""

    async def __call__(self, **fields: Unpack[req.FundFlowBillParams]) -> res.Bill:
        """申请服务商自身资金账单.

        GET /v3/bill/fundflowbill

        Args:
            **fields: FundFlowBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.bills.fundFlow", fields)

    async def ecommerce(self, **fields: Unpack[req.FundFlowBillParams]) -> res.Bill:
        """申请平台自身资金账单.

        GET /v3/bill/fundflowbill

        Args:
            **fields: FundFlowBillParams 请求字段。

        Returns:
            res.Bill，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.ecommerce.bills.fundFlow", fields
        )


class PartnerBillAPI(Resource[AsyncExecutor]):
    """partner.bill 资源."""

    @cached_property
    def trade_bill(self) -> PartnerBillTradeBillAPI:
        """访问 trade_bill 资源."""
        return self.__dict__.setdefault(
            "trade_bill", PartnerBillTradeBillAPI(self._client)
        )

    @cached_property
    def fund_flow_bill(self) -> PartnerBillFundFlowBillAPI:
        """访问 fund_flow_bill 资源."""
        return self.__dict__.setdefault(
            "fund_flow_bill", PartnerBillFundFlowBillAPI(self._client)
        )

    async def sub_merchant_fund_flow_bill(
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
        return await self._client._execute(
            "v3.partner.bills.subMerchantFundFlow", fields
        )

    async def download(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.bill(result, **limits)

    async def download_to_file(
        self,
        result: Union[res.Bill, res.SubMerchantBill, res.ProfitSharingBill],
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file("bill", result, path, **limits)
