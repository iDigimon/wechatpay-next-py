"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerBusinessCirclePointsAPI(Resource[AsyncExecutor]):
    """partner.business_circle.points 资源."""

    async def notify(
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
        return await self._client._execute(
            "v3.partner.businessCircle.notifyPoints", fields
        )


class PartnerBusinessCircleUsersPointsAPI(Resource[AsyncExecutor]):
    """partner.business_circle.users.points 资源."""

    async def commit_status(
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
        return await self._client._execute(
            "v3.partner.businessCircle.getPointsStatus", fields
        )


class PartnerBusinessCircleUsersAPI(Resource[AsyncExecutor]):
    """partner.business_circle.users 资源."""

    @cached_property
    def points(self) -> PartnerBusinessCircleUsersPointsAPI:
        """访问 points 资源."""
        return self.__dict__.setdefault(
            "points", PartnerBusinessCircleUsersPointsAPI(self._client)
        )


class PartnerBusinessCircleAPI(Resource[AsyncExecutor]):
    """partner.business_circle 资源."""

    @cached_property
    def points(self) -> PartnerBusinessCirclePointsAPI:
        """访问 points 资源."""
        return self.__dict__.setdefault(
            "points", PartnerBusinessCirclePointsAPI(self._client)
        )

    async def user_authorizations(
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
        return await self._client._execute(
            "v3.partner.businessCircle.getAuthorization", fields
        )

    @cached_property
    def users(self) -> PartnerBusinessCircleUsersAPI:
        """访问 users 资源."""
        return self.__dict__.setdefault(
            "users", PartnerBusinessCircleUsersAPI(self._client)
        )

    async def parkings(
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
        return await self._client._execute(
            "v3.partner.businessCircle.syncParking", fields
        )
