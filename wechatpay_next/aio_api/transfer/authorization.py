"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["AuthorizationAPI"]


class AuthorizationAPI(Resource[Client]):
    """普通商户的 transfer.authorization 业务接口."""

    _client_type = Client

    async def close(
        self, **fields: Unpack[req.TransferAuthorizationCloseParams]
    ) -> res.ClosedTransferAuthorization:
        """解除免确认收款授权.

        POST /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}/close

        Args:
            **fields: TransferAuthorizationCloseParams 请求字段。

        Returns:
            res.ClosedTransferAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transfers.authorizations.close", fields)

    async def create(
        self, **fields: Unpack[req.TransferAuthorizationCreateParams]
    ) -> res.TransferAuthorizationCreateResponse:
        """单独发起免确认收款授权.

        POST /v3/fund-app/mch-transfer/user-confirm-authorization

        Args:
            **fields: TransferAuthorizationCreateParams 请求字段。

        Returns:
            res.TransferAuthorizationCreateResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.transfers.authorizations.create", fields
        )

    async def query(
        self, **fields: Unpack[req.TransferAuthorizationGetParams]
    ) -> res.TransferAuthorization:
        """按商户侧授权单号查询免确认收款授权.

        GET /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}

        Args:
            **fields: TransferAuthorizationGetParams 请求字段。

        Returns:
            res.TransferAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.transfers.authorizations.get", fields)
