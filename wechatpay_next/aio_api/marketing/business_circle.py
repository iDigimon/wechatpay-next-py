"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["BusinessCircleAPI", "PartnerBusinessCircleAPI"]


class BusinessCircleAPI(Resource[Client]):
    """普通商户的 marketing.business_circle 业务接口."""

    _client_type = Client

    async def notify_points(
        self, **fields: Unpack[req.BusinessCircleNotifyPointsParams]
    ) -> None:
        """同步商圈会员积分结果.

        POST /v3/businesscircle/points/notify

        Args:
            **fields: BusinessCircleNotifyPointsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.businessCircle.notifyPoints", fields)

    async def query_authorization(
        self, **fields: Unpack[req.BusinessCircleGetAuthorizationParams]
    ) -> res.BusinessCircleAuthorization:
        """查询商圈会员积分服务授权状态.

        GET /v3/businesscircle/user-authorizations/{openid}

        Args:
            **fields: BusinessCircleGetAuthorizationParams 请求字段。

        Returns:
            res.BusinessCircleAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.businessCircle.getAuthorization", fields
        )

    async def query_points_status(
        self, **fields: Unpack[req.BusinessCircleGetPointsStatusParams]
    ) -> res.BusinessCirclePointsStatus:
        """查询商圈会员当日待积分状态.

        GET /v3/businesscircle/users/{openid}/points/commit_status

        Args:
            **fields: BusinessCircleGetPointsStatusParams 请求字段。

        Returns:
            res.BusinessCirclePointsStatus，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.businessCircle.getPointsStatus", fields)

    async def sync_parking(
        self, **fields: Unpack[req.BusinessCircleSyncParkingParams]
    ) -> None:
        """同步商圈会员车辆进出场状态.

        POST /v3/businesscircle/parkings

        Args:
            **fields: BusinessCircleSyncParkingParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.businessCircle.syncParking", fields)


class PartnerBusinessCircleAPI(Resource[PartnerClient]):
    """合作伙伴的 marketing.business_circle 业务接口."""

    _client_type = PartnerClient

    async def notify_points(
        self, **fields: Unpack[req.PartnerBusinessCircleNotifyPointsParams]
    ) -> None:
        """同步商圈会员积分结果.

        POST /v3/businesscircle/points/notify

        Args:
            **fields: PartnerBusinessCircleNotifyPointsParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.businessCircle.notifyPoints", fields
        )

    async def query_authorization(
        self, **fields: Unpack[req.PartnerBusinessCircleGetAuthorizationParams]
    ) -> res.BusinessCircleAuthorization:
        """查询商圈会员积分服务授权状态.

        GET /v3/businesscircle/user-authorizations/{openid}

        Args:
            **fields: PartnerBusinessCircleGetAuthorizationParams 请求字段。

        Returns:
            res.BusinessCircleAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.businessCircle.getAuthorization", fields
        )

    async def query_points_status(
        self, **fields: Unpack[req.PartnerBusinessCircleGetPointsStatusParams]
    ) -> res.BusinessCirclePointsStatus:
        """查询商圈会员当日待积分状态.

        GET /v3/businesscircle/users/{openid}/points/commit_status

        Args:
            **fields: PartnerBusinessCircleGetPointsStatusParams 请求字段。

        Returns:
            res.BusinessCirclePointsStatus，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.businessCircle.getPointsStatus", fields
        )

    async def sync_parking(
        self, **fields: Unpack[req.PartnerBusinessCircleSyncParkingParams]
    ) -> None:
        """同步商圈会员车辆进出场状态.

        POST /v3/businesscircle/parkings

        Args:
            **fields: PartnerBusinessCircleSyncParkingParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute(
            "v3.partner.businessCircle.syncParking", fields
        )
