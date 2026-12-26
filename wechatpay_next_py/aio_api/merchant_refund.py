"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantRefundDomesticRefundsPayScoreAPI(Resource[AsyncExecutor]):
    """merchant.refund.domestic.refunds.pay_score 资源."""

    async def create(
        self, **fields: Unpack[req.PayScoreRefundCreateParams]
    ) -> res.PayScoreRefund:
        """支付分申请退款，使用收款明细中的扣款单号.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: PayScoreRefundCreateParams 请求字段。

        Returns:
            res.PayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.payScore.refunds.create", fields)

    async def get(self, **fields: Unpack[req.RefundGetParams]) -> res.PayScoreRefund:
        """支付分按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.PayScoreRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.payScore.refunds.get", fields)


class MerchantRefundDomesticRefundsMobilePlusAPI(Resource[AsyncExecutor]):
    """merchant.refund.domestic.refunds.mobile_plus 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.RefundCreateParams]
    ) -> res.TrafficRefund:
        """高速手机免密申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: RefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.refunds.create", fields)

    async def get(self, **fields: Unpack[req.RefundGetParams]) -> res.TrafficRefund:
        """高速手机免密按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.mobilePlus.refunds.get", fields)


class MerchantRefundDomesticRefundsParkingAPI(Resource[AsyncExecutor]):
    """merchant.refund.domestic.refunds.parking 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByOutTradeNoParams]
    ) -> res.TrafficRefund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByTransactionIdParams]
    ) -> res.TrafficRefund: ...
    async def create(
        self, **fields: Unpack[req.RefundCreateParams]
    ) -> res.TrafficRefund:
        """支付分停车申请退款.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: RefundCreateParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.parking.refunds.create", fields)

    async def get(self, **fields: Unpack[req.RefundGetParams]) -> res.TrafficRefund:
        """支付分停车按商户退款单号查退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.TrafficRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.parking.refunds.get", fields)


class MerchantRefundDomesticRefundsAPI(Resource[AsyncExecutor]):
    """merchant.refund.domestic.refunds 资源."""

    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByOutTradeNoParams]
    ) -> res.Refund: ...
    @overload
    async def create(
        self, **fields: Unpack[req.RefundCreateByTransactionIdParams]
    ) -> res.Refund: ...
    async def create(self, **fields: Unpack[req.RefundCreateParams]) -> res.Refund:
        """申请境内退款，受理后需另行确认最终结果.

        POST /v3/refund/domestic/refunds

        Args:
            **fields: RefundCreateParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.refunds.create", fields)

    async def get(self, **fields: Unpack[req.RefundGetParams]) -> res.Refund:
        """按商户退款单号查询退款.

        GET /v3/refund/domestic/refunds/{out_refund_no}

        Args:
            **fields: RefundGetParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.refunds.get", fields)

    async def apply_abnormal_refund(
        self, **fields: Unpack[req.AbnormalRefundParams]
    ) -> res.Refund:
        """对异常退款单申请退至银行卡.

        POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: AbnormalRefundParams 请求字段。

        Returns:
            res.Refund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.refunds.applyAbnormal", fields)

    @cached_property
    def pay_score(self) -> MerchantRefundDomesticRefundsPayScoreAPI:
        """访问 pay_score 资源."""
        return self.__dict__.setdefault(
            "pay_score", MerchantRefundDomesticRefundsPayScoreAPI(self._client)
        )

    @cached_property
    def mobile_plus(self) -> MerchantRefundDomesticRefundsMobilePlusAPI:
        """访问 mobile_plus 资源."""
        return self.__dict__.setdefault(
            "mobile_plus", MerchantRefundDomesticRefundsMobilePlusAPI(self._client)
        )

    @cached_property
    def parking(self) -> MerchantRefundDomesticRefundsParkingAPI:
        """访问 parking 资源."""
        return self.__dict__.setdefault(
            "parking", MerchantRefundDomesticRefundsParkingAPI(self._client)
        )


class MerchantRefundDomesticAPI(Resource[AsyncExecutor]):
    """merchant.refund.domestic 资源."""

    @cached_property
    def refunds(self) -> MerchantRefundDomesticRefundsAPI:
        """访问 refunds 资源."""
        return self.__dict__.setdefault(
            "refunds", MerchantRefundDomesticRefundsAPI(self._client)
        )


class MerchantRefundAPI(Resource[AsyncExecutor]):
    """merchant.refund 资源."""

    @cached_property
    def domestic(self) -> MerchantRefundDomesticAPI:
        """访问 domestic 资源."""
        return self.__dict__.setdefault(
            "domestic", MerchantRefundDomesticAPI(self._client)
        )
