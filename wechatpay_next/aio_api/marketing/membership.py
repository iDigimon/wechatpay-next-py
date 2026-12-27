"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req

__all__ = ["MembershipAPI", "PartnerMembershipAPI"]


class MembershipAPI(Resource[Client]):
    """普通商户的 marketing.membership 业务接口."""

    _client_type = Client

    async def update_rights(self, **fields: Unpack[req.MemberCardRightsParams]) -> None:
        """更新微信会员卡积分、专享价、发票或专属咨询信息.

        PATCH /v3/marketing/membercard-open/cards/{card_id}/codes/{code}/rights

        Args:
            **fields: MemberCardRightsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.marketing.memberCards.setRights", fields
        )


class PartnerMembershipAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.membership 业务接口."""

    _client_type = PartnerClient

    async def update_rights(
        self, **fields: Unpack[req.PartnerMemberCardRightsParams]
    ) -> None:
        """更新微信会员卡积分、专享价、发票或专属咨询信息.

        PATCH /v3/marketing/membercard-open/cards/{card_id}/codes/{code}/rights

        Args:
            **fields: PartnerMemberCardRightsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.marketing.memberCards.setRights", fields
        )
