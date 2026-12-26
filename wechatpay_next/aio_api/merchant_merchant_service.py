"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import overload

from typing_extensions import Unpack

from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantMerchantServiceComplaintsV2API(Resource[AsyncExecutor]):
    """merchant.merchant_service.complaints_v2 资源."""

    async def list(
        self, **fields: Unpack[req.ComplaintListParams]
    ) -> res.ComplaintList:
        """查询投诉单列表.

        GET /v3/merchant-service/complaints-v2

        Args:
            **fields: ComplaintListParams 请求字段。

        Returns:
            res.ComplaintList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.list", fields)

    async def get(self, **fields: Unpack[req.ComplaintGetParams]) -> res.Complaint:
        """查询投诉单详情.

        GET /v3/merchant-service/complaints-v2/{complaint_id}

        Args:
            **fields: ComplaintGetParams 请求字段。

        Returns:
            res.Complaint，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.get", fields)

    async def negotiation_historys(
        self, **fields: Unpack[req.ComplaintHistoryParams]
    ) -> res.ComplaintHistory:
        """查询投诉单协商历史.

        GET /v3/merchant-service/complaints-v2/{complaint_id}/negotiation-historys

        Args:
            **fields: ComplaintHistoryParams 请求字段。

        Returns:
            res.ComplaintHistory，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.history", fields)

    async def response(self, **fields: Unpack[req.ComplaintRespondParams]) -> None:
        """回复投诉用户.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/response

        Args:
            **fields: ComplaintRespondParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.respond", fields)

    async def complete(self, **fields: Unpack[req.ComplaintCompleteParams]) -> None:
        """反馈投诉处理完成.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/complete

        Args:
            **fields: ComplaintCompleteParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.complete", fields)

    @overload
    async def update_refund_progress(
        self, **fields: Unpack[req.ComplaintUpdateRefundProgressByLaunchRefundDayParams]
    ) -> None: ...
    @overload
    async def update_refund_progress(
        self, **fields: Unpack[req.ComplaintUpdateRefundProgressByRejectReasonParams]
    ) -> None: ...
    async def update_refund_progress(
        self, **fields: Unpack[req.ComplaintUpdateRefundProgressParams]
    ) -> None:
        """更新退款审批结果.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/update-refund-progress

        Args:
            **fields: ComplaintUpdateRefundProgressParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.updateRefundProgress", fields)

    async def response_immediate_service(
        self, **fields: Unpack[req.ComplaintRespondImmediateParams]
    ) -> res.ComplaintImmediateResponse:
        """回复需要即时服务的投诉单.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/response-immediate-service

        Args:
            **fields: ComplaintRespondImmediateParams 请求字段。

        Returns:
            res.ComplaintImmediateResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.respondImmediate", fields)


class MerchantMerchantServiceComplaintNotificationsAPI(Resource[AsyncExecutor]):
    """merchant.merchant_service.complaint_notifications 资源."""

    async def create(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """创建投诉通知回调地址.

        POST /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.notifications.create", fields)

    async def get(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> res.ComplaintNotificationAddress:
        """查询投诉通知回调地址.

        GET /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.notifications.get", fields)

    async def update(
        self, **fields: Unpack[req.ComplaintNotificationAddressParams]
    ) -> res.ComplaintNotificationAddress:
        """更新投诉通知回调地址.

        PUT /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationAddressParams 请求字段。

        Returns:
            res.ComplaintNotificationAddress，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.notifications.update", fields)

    async def delete(
        self, **fields: Unpack[req.ComplaintNotificationEmptyParams]
    ) -> None:
        """删除投诉通知回调地址.

        DELETE /v3/merchant-service/complaint-notifications

        Args:
            **fields: ComplaintNotificationEmptyParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.notifications.delete", fields)


class MerchantMerchantServiceImagesAPI(Resource[AsyncExecutor]):
    """merchant.merchant_service.images 资源."""

    async def upload(
        self, **fields: Unpack[req.ComplaintImageUploadParams]
    ) -> res.ComplaintImageUploaded:
        """上传投诉反馈图片.

        POST /v3/merchant-service/images/upload

        Args:
            **fields: ComplaintImageUploadParams 请求字段。

        Returns:
            res.ComplaintImageUploaded，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.images.upload", fields)

    async def download(
        self, **fields: Unpack[req.ComplaintImageDownloadParams]
    ) -> bytes:
        """下载投诉图片凭证.

        GET /v3/merchant-service/images/{media_id}

        Args:
            **fields: ComplaintImageDownloadParams 请求字段。

        Returns:
            bytes，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.complaints.images.download", fields)


class MerchantMerchantServiceAPI(Resource[AsyncExecutor]):
    """merchant.merchant_service 资源."""

    @cached_property
    def complaints_v2(self) -> MerchantMerchantServiceComplaintsV2API:
        """访问 complaints_v2 资源."""
        return self.__dict__.setdefault(
            "complaints_v2", MerchantMerchantServiceComplaintsV2API(self._client)
        )

    @cached_property
    def complaint_notifications(
        self,
    ) -> MerchantMerchantServiceComplaintNotificationsAPI:
        """访问 complaint_notifications 资源."""
        return self.__dict__.setdefault(
            "complaint_notifications",
            MerchantMerchantServiceComplaintNotificationsAPI(self._client),
        )

    @cached_property
    def images(self) -> MerchantMerchantServiceImagesAPI:
        """访问 images 资源."""
        return self.__dict__.setdefault(
            "images", MerchantMerchantServiceImagesAPI(self._client)
        )
