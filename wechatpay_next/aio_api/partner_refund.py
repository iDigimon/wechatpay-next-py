"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerRefundDomesticRefundsPayScoreAPI(Resource[AsyncExecutor]):
    """partner.refund.domestic.refunds.pay_score 资源."""

    async def create(
        self, **fields: Unpack[req.PartnerPayScoreRefundCreateParams]
    ) -> res.PartnerPayScoreRefund:
        """支付分申请退款，使用收款明细中的扣款单号.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerPayScoreRefundCreateParams 请求字段。

        Returns:
            res.PartnerPayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.refunds.create", fields)

    async def get(
        self, **fields: Unpack[req.PartnerRefundGetParams]
    ) -> res.PartnerPayScoreRefund:
        """支付分按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.PartnerPayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.payScore.refunds.get", fields)


class PartnerRefundDomesticRefundsMobilePlusAPI(Resource[AsyncExecutor]):
    """partner.refund.domestic.refunds.mobile_plus 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateParams]
    ) -> res.TrafficRefund:
        """高速手机免密申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerRefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.mobilePlus.refunds.create", fields
        )

    async def get(
        self, **fields: Unpack[req.PartnerRefundGetParams]
    ) -> res.TrafficRefund:
        """高速手机免密按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.mobilePlus.refunds.get", fields)


class PartnerRefundDomesticRefundsParkingAPI(Resource[AsyncExecutor]):
    """partner.refund.domestic.refunds.parking 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateParams]
    ) -> res.TrafficRefund:
        """支付分停车申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerRefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.parking.refunds.create", fields)

    async def get(
        self, **fields: Unpack[req.PartnerRefundGetParams]
    ) -> res.TrafficRefund:
        """支付分停车按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.parking.refunds.get", fields)


class PartnerRefundDomesticRefundsAPI(Resource[AsyncExecutor]):
    """partner.refund.domestic.refunds 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByOutTradeNoParams]
    ) -> res.Refund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateByTransactionIdParams]
    ) -> res.Refund: ...
    async def create(
        self, **fields: Unpack[req.PartnerRefundCreateParams]
    ) -> res.Refund:
        """申请境内退款，受理后需另行确认最终结果.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PartnerRefundCreateParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.refunds.create", fields)

    async def get(self, **fields: Unpack[req.PartnerRefundGetParams]) -> res.Refund:
        """按商户退款单号查询退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: PartnerRefundGetParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.refunds.get", fields)

    async def apply_abnormal_refund(
        self, **fields: Unpack[req.PartnerAbnormalRefundParams]
    ) -> res.Refund:
        """对异常退款单申请退至银行卡.

        POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: PartnerAbnormalRefundParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.refunds.applyAbnormal", fields)

    @cached_property
    def pay_score(self) -> PartnerRefundDomesticRefundsPayScoreAPI:
        """访问 pay_score 资源."""
        return self.__dict__.setdefault(
            "pay_score", PartnerRefundDomesticRefundsPayScoreAPI(self._client)
        )

    @cached_property
    def mobile_plus(self) -> PartnerRefundDomesticRefundsMobilePlusAPI:
        """访问 mobile_plus 资源."""
        return self.__dict__.setdefault(
            "mobile_plus", PartnerRefundDomesticRefundsMobilePlusAPI(self._client)
        )

    @cached_property
    def parking(self) -> PartnerRefundDomesticRefundsParkingAPI:
        """访问 parking 资源."""
        return self.__dict__.setdefault(
            "parking", PartnerRefundDomesticRefundsParkingAPI(self._client)
        )


class PartnerRefundDomesticAPI(Resource[AsyncExecutor]):
    """partner.refund.domestic 资源."""

    @cached_property
    def refunds(self) -> PartnerRefundDomesticRefundsAPI:
        """访问 refunds 资源."""
        return self.__dict__.setdefault(
            "refunds", PartnerRefundDomesticRefundsAPI(self._client)
        )


class PartnerRefundAPI(Resource[AsyncExecutor]):
    """partner.refund 资源."""

    @cached_property
    def domestic(self) -> PartnerRefundDomesticAPI:
        """访问 domestic 资源."""
        return self.__dict__.setdefault(
            "domestic", PartnerRefundDomesticAPI(self._client)
        )
