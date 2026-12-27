"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req

__all__ = ["ContractAPI"]


class ContractAPI(Resource[Client]):
    """普通商户的 pay.papay.contract 业务接口."""

    _client_type = Client

    async def notify(self, **fields: Unpack[req.PapayNotifyParams]) -> None:
        """向用户发送委托代扣预扣费通知，需单独开通权限.

        POST /v3/papay/contracts/{contract_id}/notify

        Args:
            **fields: PapayNotifyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.papay.notify", fields)
