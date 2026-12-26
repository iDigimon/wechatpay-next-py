"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req


class MerchantPapayContractsAPI(Resource[AsyncExecutor]):
    """merchant.papay.contracts 资源."""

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
        return await self._client._execute("v3.papay.notify", fields)


class MerchantPapayAPI(Resource[AsyncExecutor]):
    """merchant.papay 资源."""

    @cached_property
    def contracts(self) -> MerchantPapayContractsAPI:
        """访问 contracts 资源."""
        return self.__dict__.setdefault(
            "contracts", MerchantPapayContractsAPI(self._client)
        )
