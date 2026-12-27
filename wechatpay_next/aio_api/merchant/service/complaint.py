"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from typing import overload

from typing_extensions import Unpack

from wechatpay_next.client import Client, PartnerClient
from wechatpay_next.core.resource import Resource
from wechatpay_next.models import requests as req
from wechatpay_next.models import responses as res

__all__ = ["ComplaintAPI", "PartnerComplaintAPI"]


class ComplaintAPI(Resource[Client]):
    """普通商户的 merchant.service.complaint 业务接口."""

    _client_type = Client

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
        return await self._client._aexecute("v3.complaints.complete", fields)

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
        return await self._client._aexecute("v3.complaints.list", fields)

    async def list_history(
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
        return await self._client._aexecute("v3.complaints.history", fields)

    async def query(self, **fields: Unpack[req.ComplaintGetParams]) -> res.Complaint:
        """查询投诉单详情.

        GET /v3/merchant-service/complaints-v2/{complaint_id}

        Args:
            **fields: ComplaintGetParams 请求字段。

        Returns:
            res.Complaint，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.complaints.get", fields)

    async def reply(self, **fields: Unpack[req.ComplaintRespondParams]) -> None:
        """回复投诉用户.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/response

        Args:
            **fields: ComplaintRespondParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.complaints.respond", fields)

    async def reply_immediately(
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
        return await self._client._aexecute("v3.complaints.respondImmediate", fields)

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
        return await self._client._aexecute(
            "v3.complaints.updateRefundProgress", fields
        )


class PartnerComplaintAPI(Resource[PartnerClient]):
    """合作伙伴的 merchant.service.complaint 业务接口."""

    _client_type = PartnerClient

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
        return await self._client._aexecute("v3.partner.complaints.complete", fields)

    async def list(
        self, **fields: Unpack[req.ComplaintListParams]
    ) -> res.PartnerComplaintList:
        """查询投诉单列表.

        GET /v3/merchant-service/complaints-v2

        Args:
            **fields: ComplaintListParams 请求字段。

        Returns:
            res.PartnerComplaintList，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.complaints.list", fields)

    async def list_history(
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
        return await self._client._aexecute("v3.partner.complaints.history", fields)

    async def query(
        self, **fields: Unpack[req.ComplaintGetParams]
    ) -> res.PartnerComplaint:
        """查询投诉单详情.

        GET /v3/merchant-service/complaints-v2/{complaint_id}

        Args:
            **fields: ComplaintGetParams 请求字段。

        Returns:
            res.PartnerComplaint，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.complaints.get", fields)

    async def reply(self, **fields: Unpack[req.ComplaintRespondParams]) -> None:
        """回复投诉用户.

        POST /v3/merchant-service/complaints-v2/{complaint_id}/response

        Args:
            **fields: ComplaintRespondParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._aexecute("v3.partner.complaints.respond", fields)

    async def reply_immediately(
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
        return await self._client._aexecute(
            "v3.partner.complaints.respondImmediate", fields
        )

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
        return await self._client._aexecute(
            "v3.partner.complaints.updateRefundProgress", fields
        )
