"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerRefundAPI"]


class PartnerRefundAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.refund 业务接口."""

    _client_type = PartnerClient

    async def apply_abnormal(
        self, **fields: Unpack[req.EcommerceRefundAbnormalParams]
    ) -> res.EcommerceRefund:
        """对已确认异常的电商退款申请退至用户或商户银行卡.

        POST /v3/ecommerce/refunds/{refund_id}/apply-abnormal-refund

        Args:
            **fields: EcommerceRefundAbnormalParams 请求字段。

        Returns:
            res.EcommerceRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.refunds.applyAbnormal", fields
        )

    @overload
    async def create(
        self, **fields: Unpack[req.EcommerceRefundCreateByOutTradeNoParams]
    ) -> res.EcommerceRefundCreated: ...
    @overload
    async def create(
        self, **fields: Unpack[req.EcommerceRefundCreateByTransactionIdParams]
    ) -> res.EcommerceRefundCreated: ...
    async def create(
        self, **fields: Unpack[req.EcommerceRefundCreateParams]
    ) -> res.EcommerceRefundCreated:
        """申请电商退款，实际出资方和最终状态需查单确认.

        POST /v3/ecommerce/refunds/apply

        Args:
            **fields: EcommerceRefundCreateParams 请求字段。

        Returns:
            res.EcommerceRefundCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.refunds.create", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceRefundGetByRefundIdParams]
    ) -> res.EcommerceRefund: ...
    @overload
    async def query(
        self, **fields: Unpack[req.EcommerceRefundGetByOutRefundNoParams]
    ) -> res.EcommerceRefund: ...
    async def query(
        self, **fields: Unpack[req.EcommerceRefundGetParams]
    ) -> res.EcommerceRefund:
        """按微信支付退款单号查询电商退款或按商户退款单号查询电商退款.

        GET /v3/ecommerce/refunds/id/{refund_id}
        GET /v3/ecommerce/refunds/out-refund-no/{out_refund_no}

        Args:
            **fields: EcommerceRefundGetParams 请求字段。

        Returns:
            res.EcommerceRefund，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "refund_id" in fields:
            return await self._client._aexecute(
                "v3.partner.ecommerce.refunds.getByRefundId", fields
            )
        return await self._client._aexecute(
            "v3.partner.ecommerce.refunds.getByOutRefundNo", fields
        )

    async def query_return_advance(
        self, **fields: Unpack[req.EcommerceRefundAdvanceParams]
    ) -> res.EcommerceRefundAdvanceReturn:
        """查询原垫付退款的回补结果.

        GET /v3/ecommerce/refunds/{refund_id}/return-advance

        Args:
            **fields: EcommerceRefundAdvanceParams 请求字段。

        Returns:
            res.EcommerceRefundAdvanceReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.refunds.getReturnAdvance", fields
        )

    async def return_advance(
        self, **fields: Unpack[req.EcommerceRefundAdvanceParams]
    ) -> res.EcommerceRefundAdvanceReturn:
        """从二级商户回补已垫付的退款至平台账户.

        POST /v3/ecommerce/refunds/{refund_id}/return-advance

        Args:
            **fields: EcommerceRefundAdvanceParams 请求字段。

        Returns:
            res.EcommerceRefundAdvanceReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.refunds.returnAdvance", fields
        )
