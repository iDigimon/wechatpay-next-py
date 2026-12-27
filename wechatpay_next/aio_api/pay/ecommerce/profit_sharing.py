"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerProfitSharingAPI"]


class PartnerProfitSharingAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.profit_sharing 业务接口."""

    _client_type = PartnerClient

    async def add_receiver(
        self, **fields: Unpack[req.EcommerceSharingReceiverAddParams]
    ) -> res.EcommerceSharingReceiver:
        """为整个平台添加电商分账接收方.

        POST /v3/ecommerce/profitsharing/receivers/add

        Args:
            **fields: EcommerceSharingReceiverAddParams 请求字段。

        Returns:
            res.EcommerceSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.receivers.add", fields
        )

    async def create(
        self, **fields: Unpack[req.EcommerceSharingCreateParams]
    ) -> res.EcommerceSharingCreated:
        """按平台二级商户和接收方明细请求电商分账.

        POST /v3/ecommerce/profitsharing/orders

        Args:
            **fields: EcommerceSharingCreateParams 请求字段。

        Returns:
            res.EcommerceSharingCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.create", fields
        )

    @overload
    async def create_return(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateByOrderIdParams]
    ) -> res.EcommerceSharingReturn: ...
    @overload
    async def create_return(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateByOutOrderNoParams]
    ) -> res.EcommerceSharingReturn: ...
    async def create_return(
        self, **fields: Unpack[req.EcommerceSharingReturnCreateParams]
    ) -> res.EcommerceSharingReturn:
        """对已完成且商户接收成功的明细发起电商分账回退.

        POST /v3/ecommerce/profitsharing/returnorders

        Args:
            **fields: EcommerceSharingReturnCreateParams 请求字段。

        Returns:
            res.EcommerceSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.returns.create", fields
        )

    async def delete_receiver(
        self, **fields: Unpack[req.EcommerceSharingReceiverDeleteParams]
    ) -> res.EcommerceSharingReceiver:
        """从平台共享列表删除电商分账接收方.

        POST /v3/ecommerce/profitsharing/receivers/delete

        Args:
            **fields: EcommerceSharingReceiverDeleteParams 请求字段。

        Returns:
            res.EcommerceSharingReceiver，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.receivers.delete", fields
        )

    async def query(
        self, **fields: Unpack[req.EcommerceSharingGetParams]
    ) -> res.EcommerceSharingOrder:
        """查询电商分账或解冻结果，逐笔核对接收方.

        GET /v3/ecommerce/profitsharing/orders

        Args:
            **fields: EcommerceSharingGetParams 请求字段。

        Returns:
            res.EcommerceSharingOrder，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.get", fields
        )

    async def query_remaining_amount(
        self, **fields: Unpack[req.EcommerceSharingRemainingParams]
    ) -> res.EcommerceSharingRemaining:
        """查询电商订单剩余待分金额.

        GET /v3/ecommerce/profitsharing/orders/{transaction_id}/amounts

        Args:
            **fields: EcommerceSharingRemainingParams 请求字段。

        Returns:
            res.EcommerceSharingRemaining，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.remaining", fields
        )

    @overload
    async def query_return(
        self, **fields: Unpack[req.EcommerceSharingReturnGetByOrderIdParams]
    ) -> res.EcommerceSharingReturn: ...
    @overload
    async def query_return(
        self, **fields: Unpack[req.EcommerceSharingReturnGetByOutOrderNoParams]
    ) -> res.EcommerceSharingReturn: ...
    async def query_return(
        self, **fields: Unpack[req.EcommerceSharingReturnGetParams]
    ) -> res.EcommerceSharingReturn:
        """按原分账单与商户回退单号查询电商分账回退.

        GET /v3/ecommerce/profitsharing/returnorders

        Args:
            **fields: EcommerceSharingReturnGetParams 请求字段。

        Returns:
            res.EcommerceSharingReturn，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.returns.get", fields
        )

    async def unfreeze(
        self, **fields: Unpack[req.EcommerceSharingUnfreezeParams]
    ) -> res.EcommerceSharingUnfrozen:
        """以新的分账单号解冻二级商户剩余待分资金.

        POST /v3/ecommerce/profitsharing/finish-order

        Args:
            **fields: EcommerceSharingUnfreezeParams 请求字段。

        Returns:
            res.EcommerceSharingUnfrozen，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.profitSharing.unfreeze", fields
        )
