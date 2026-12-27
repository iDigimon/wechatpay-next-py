"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerApplicationAPI"]


class PartnerApplicationAPI(Resource[PartnerClient]):
    """合作伙伴的 invoice.application 业务接口."""

    _client_type = PartnerClient

    async def insert_cards(self, **fields: Unpack[req.InvoiceInsertParams]) -> None:
        """将自行开具的发票插入卡包，受理后按申请单回查.

        POST /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/insert-cards

        Args:
            **fields: InvoiceInsertParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.insert", fields
        )

    async def issue_general(
        self, **fields: Unpack[req.InvoiceIssueGeneralParams]
    ) -> None:
        """开具通用行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-general

        Args:
            **fields: InvoiceIssueGeneralParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.issueGeneral", fields
        )

    async def issue_passenger_transport(
        self, **fields: Unpack[req.InvoiceIssuePassengerTransportParams]
    ) -> None:
        """开具旅客运输行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-passenger-transport

        Args:
            **fields: InvoiceIssuePassengerTransportParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.issuePassengerTransport", fields
        )

    async def issue_real_estate_leasing(
        self, **fields: Unpack[req.InvoiceIssueRealEstateLeasingParams]
    ) -> None:
        """开具不动产租赁行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/real-estate-leasing

        Args:
            **fields: InvoiceIssueRealEstateLeasingParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.issueRealEstateLeasing", fields
        )

    async def issue_refined_oil(
        self, **fields: Unpack[req.InvoiceIssueRefinedOilParams]
    ) -> None:
        """开具成品油行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-refined-oil

        Args:
            **fields: InvoiceIssueRefinedOilParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.issueRefinedOil", fields
        )

    async def query(
        self, **fields: Unpack[req.InvoiceApplicationGetParams]
    ) -> res.InvoiceApplication:
        """按申请单查询开票、冲红和插卡结果.

        GET /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}

        Args:
            **fields: InvoiceApplicationGetParams 请求字段。

        Returns:
            res.InvoiceApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.get", fields
        )

    async def reverse(self, **fields: Unpack[req.InvoiceReverseParams]) -> None:
        """申请冲红电子发票，受理后按申请单回查.

        POST /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/reverse

        Args:
            **fields: InvoiceReverseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.invoice.applications.reverse", fields
        )
