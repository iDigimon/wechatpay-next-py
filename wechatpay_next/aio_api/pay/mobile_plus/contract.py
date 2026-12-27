"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ContractAPI", "PartnerContractAPI"]


class ContractAPI(Resource[Client]):
    """普通商户的 pay.mobile_plus.contract 业务接口."""

    _client_type = Client

    async def presign(
        self, **fields: Unpack[req.MobilePlusPresignParams]
    ) -> res.MobilePlusPresignToken:
        """申请高速手机+预签约，仅开放小程序签约.

        POST /v3/mobileplus/contract/presign

        Args:
            **fields: MobilePlusPresignParams 请求字段。

        Returns:
            res.MobilePlusPresignToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.contracts.presign", fields)

    async def query_by_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetParams]
    ) -> res.MobilePlusContract:
        """按微信协议号查约，须核对本地签约记录.

        GET /v3/mobileplus/contract/querycontractbycontractno

        Args:
            **fields: MobilePlusContractGetParams 请求字段。

        Returns:
            res.MobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.contracts.get", fields)

    async def query_by_out_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetByOutContractNoParams]
    ) -> res.MobilePlusContract:
        """按方案和商户签约号查约，须传签约用户 OpenID.

        GET /v3/mobileplus/contract/querycontractbyoutcontractno

        Args:
            **fields: MobilePlusContractGetByOutContractNoParams 请求字段。

        Returns:
            res.MobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.mobilePlus.contracts.getByOutContractNo", fields
        )

    async def terminate(
        self, **fields: Unpack[req.MobilePlusTerminateParams]
    ) -> res.MobilePlusTermination:
        """发起高速手机+解约，解约中须查证，禁止循环重试.

        POST /v3/mobileplus/contract/terminatecontract

        Args:
            **fields: MobilePlusTerminateParams 请求字段。

        Returns:
            res.MobilePlusTermination，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.mobilePlus.contracts.terminate", fields)


class PartnerContractAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.mobile_plus.contract 业务接口."""

    _client_type = PartnerClient

    @overload
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignByOpenidParams]
    ) -> res.MobilePlusPresignToken: ...
    @overload
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignBySubOpenidParams]
    ) -> res.MobilePlusPresignToken: ...
    async def presign(
        self, **fields: Unpack[req.PartnerMobilePlusPresignParams]
    ) -> res.MobilePlusPresignToken:
        """申请高速手机+预签约，仅开放小程序签约.

        POST /v3/mobileplus/contract/presign

        Args:
            **fields: PartnerMobilePlusPresignParams 请求字段。

        Returns:
            res.MobilePlusPresignToken，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.contracts.presign", fields
        )

    async def query_by_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetParams]
    ) -> res.PartnerMobilePlusContract:
        """按微信协议号查约，须核对本地签约记录.

        GET /v3/mobileplus/contract/querycontractbycontractno

        Args:
            **fields: MobilePlusContractGetParams 请求字段。

        Returns:
            res.PartnerMobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.contracts.get", fields
        )

    async def query_by_out_contract_no(
        self, **fields: Unpack[req.MobilePlusContractGetByOutContractNoParams]
    ) -> res.PartnerMobilePlusContract:
        """按方案和商户签约号查约，须传签约用户 OpenID.

        GET /v3/mobileplus/contract/querycontractbyoutcontractno

        Args:
            **fields: MobilePlusContractGetByOutContractNoParams 请求字段。

        Returns:
            res.PartnerMobilePlusContract，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.contracts.getByOutContractNo", fields
        )

    async def terminate(
        self, **fields: Unpack[req.PartnerMobilePlusTerminateParams]
    ) -> res.MobilePlusTermination:
        """发起高速手机+解约，解约中须查证，禁止循环重试.

        POST /v3/mobileplus/contract/terminatecontract

        Args:
            **fields: PartnerMobilePlusTerminateParams 请求字段。

        Returns:
            res.MobilePlusTermination，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.mobilePlus.contracts.terminate", fields
        )
