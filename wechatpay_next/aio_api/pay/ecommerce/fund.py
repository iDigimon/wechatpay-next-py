"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["PartnerFundAPI"]


class PartnerFundAPI(Resource[PartnerClient]):
    """合作伙伴的 pay.ecommerce.fund 业务接口."""

    _client_type = PartnerClient

    async def query_platform_balance(
        self, **fields: Unpack[req.EcommerceBalanceGetParams]
    ) -> res.EcommerceBalance:
        """查询平台账户实时余额.

        GET /v3/merchant/fund/balance/{account_type}

        Args:
            **fields: EcommerceBalanceGetParams 请求字段。

        Returns:
            res.EcommerceBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.ecommerce.balances.get", fields)

    async def query_platform_day_end_balance(
        self, **fields: Unpack[req.EcommerceBalanceDayEndParams]
    ) -> res.EcommerceBalance:
        """查询平台账户日终余额.

        GET /v3/merchant/fund/dayendbalance/{account_type}

        Args:
            **fields: EcommerceBalanceDayEndParams 请求字段。

        Returns:
            res.EcommerceBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.balances.dayEnd", fields
        )

    async def query_sub_merchant_balance(
        self, **fields: Unpack[req.EcommerceBalanceSubMerchantGetParams]
    ) -> res.EcommerceSubMerchantBalance:
        """查询二级商户账户实时余额.

        GET /v3/ecommerce/fund/balance/{sub_mchid}

        Args:
            **fields: EcommerceBalanceSubMerchantGetParams 请求字段。

        Returns:
            res.EcommerceSubMerchantBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.balances.subMerchants.get", fields
        )

    async def query_sub_merchant_day_end_balance(
        self, **fields: Unpack[req.EcommerceBalanceSubMerchantDayEndParams]
    ) -> res.EcommerceSubMerchantDayEndBalance:
        """查询二级商户账户日终余额.

        GET /v3/ecommerce/fund/enddaybalance/{sub_mchid}

        Args:
            **fields: EcommerceBalanceSubMerchantDayEndParams 请求字段。

        Returns:
            res.EcommerceSubMerchantDayEndBalance，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.ecommerce.balances.subMerchants.dayEnd", fields
        )
