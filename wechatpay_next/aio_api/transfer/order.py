"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["OrderAPI"]


class OrderAPI(Resource[Client]):
    """普通商户的 transfer.order 业务接口."""

    _client_type = Client

    async def cancel(
        self, **fields: Unpack[req.TransferCancelParams]
    ) -> res.TransferCancelResponse:
        """撤销待用户确认的转账.

        POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel

        Args:
            **fields: TransferCancelParams 请求字段。

        Returns:
            res.TransferCancelResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transfers.cancel", fields)

    async def create(
        self, **fields: Unpack[req.TransferCreateParams]
    ) -> res.TransferCreateResponse:
        """发起用户确认收款的转账.

        POST /v3/fund-app/mch-transfer/transfer-bills

        Args:
            **fields: TransferCreateParams 请求字段。

        Returns:
            res.TransferCreateResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transfers.create", fields)

    async def pre_transfer_with_authorization(
        self, **fields: Unpack[req.TransferCreateWithAuthorizationParams]
    ) -> res.TransferCreateWithAuthorizationResponse:
        """发起转账并引导用户授权免确认收款.

        POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization

        Args:
            **fields: TransferCreateWithAuthorizationParams 请求字段。

        Returns:
            res.TransferCreateWithAuthorizationResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.transfers.createWithAuthorization", fields
        )

    @overload
    async def query(
        self, **fields: Unpack[req.TransferGetByOutBillNoParams]
    ) -> res.Transfer: ...
    @overload
    async def query(
        self, **fields: Unpack[req.TransferGetByTransferBillNoParams]
    ) -> res.Transfer: ...
    async def query(self, **fields: Unpack[req.TransferGetParams]) -> res.Transfer:
        """按商户单号查询转账或按微信转账单号查询转账.

        GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}
        GET /v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{transfer_bill_no}

        Args:
            **fields: TransferGetParams 请求字段。

        Returns:
            res.Transfer，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return await self._client._aexecute("v3.transfers.getByOutBillNo", fields)
        return await self._client._aexecute("v3.transfers.getByTransferBillNo", fields)

    @overload
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedByAuthorizationIdParams]
    ) -> res.AuthorizedTransfer: ...
    @overload
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedByOutAuthorizationNoParams]
    ) -> res.AuthorizedTransfer: ...
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedParams]
    ) -> res.AuthorizedTransfer:
        """向已生效的授权账户转账.

        POST /v3/fund-app/mch-transfer/transfer-bills/transfer

        Args:
            **fields: TransferCreateAuthorizedParams 请求字段。

        Returns:
            res.AuthorizedTransfer，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transfers.createAuthorized", fields)
