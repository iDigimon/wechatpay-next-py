"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerMchOperationManageMerchantLimitationsAPI(Resource[AsyncExecutor]):
    """partner.mch_operation_manage.merchant_limitations 资源."""

    async def get(
        self, **fields: Unpack[req.SubMerchantLimitationsParams]
    ) -> res.SubMerchantLimitations:
        """查询子商户管控情况.

        GET /v3/mch-operation-manage/merchant-limitations/sub-mchid/{sub_mchid}

        Args:
            **fields: SubMerchantLimitationsParams 请求字段。

        Returns:
            res.SubMerchantLimitations，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.subMerchants.limitations.get", fields
        )


class PartnerMchOperationManageAPI(Resource[AsyncExecutor]):
    """partner.mch_operation_manage 资源."""

    @cached_property
    def merchant_limitations(self) -> PartnerMchOperationManageMerchantLimitationsAPI:
        """访问 merchant_limitations 资源."""
        return self.__dict__.setdefault(
            "merchant_limitations",
            PartnerMchOperationManageMerchantLimitationsAPI(self._client),
        )
