"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import Executor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerApplyment4SubApplymentAPI(Resource[Executor]):
    """partner.applyment4sub.applyment 资源."""

    def create(
        self, **fields: Unpack[req.SubApplicationCreateParams]
    ) -> res.SubApplicationCreated:
        """提交特约商户申请单.

        POST /v3/applyment4sub/applyment/

        Args:
            **fields: SubApplicationCreateParams 请求字段。

        Returns:
            res.SubApplicationCreated，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return self._client._execute(
            "v3.partner.subMerchants.applications.create", fields
        )

    @overload
    def get(
        self, **fields: Unpack[req.SubApplicationGetByApplymentIdParams]
    ) -> res.SubApplication: ...
    @overload
    def get(
        self, **fields: Unpack[req.SubApplicationGetByBusinessCodeParams]
    ) -> res.SubApplication: ...
    def get(self, **fields: Unpack[req.SubApplicationGetParams]) -> res.SubApplication:
        """按申请单号查询特约商户申请状态或按业务申请编号查询特约商户申请状态.

        GET /v3/applyment4sub/applyment/applyment_id/{applyment_id}
        GET /v3/applyment4sub/applyment/business_code/{business_code}

        Args:
            **fields: SubApplicationGetParams 请求字段。

        Returns:
            res.SubApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "applyment_id" in fields:
            return self._client._execute(
                "v3.partner.subMerchants.applications.getByApplymentId", fields
            )
        return self._client._execute(
            "v3.partner.subMerchants.applications.getByBusinessCode", fields
        )


class PartnerApplyment4SubAPI(Resource[Executor]):
    """partner.applyment4sub 资源."""

    @cached_property
    def applyment(self) -> PartnerApplyment4SubApplymentAPI:
        """访问 applyment 资源."""
        return self.__dict__.setdefault(
            "applyment", PartnerApplyment4SubApplymentAPI(self._client)
        )
