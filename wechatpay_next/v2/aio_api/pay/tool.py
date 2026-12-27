"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class ToolAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    async def auth_code_to_open_id(
        self, **fields: Unpack[models.AuthCodeToOpenIdRequest]
    ) -> models.AuthCodeToOpenIdResponse:
        """付款码换取 OpenID.

        POST /tools/authcodetoopenid。

        Args:
            **fields: AuthCodeToOpenIdRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "tools.authCodeToOpenId", fields, models.AuthCodeToOpenIdResponse
        )

    async def report(
        self, **fields: Unpack[models.ReportRequest]
    ) -> models.ReportResponse:
        """交易保障上报.

        POST /payitil/report。

        Args:
            **fields: ReportRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "payitil.report", fields, models.ReportResponse
        )

    async def face_auth_info(
        self, **fields: Unpack[models.GetWxPayFaceAuthInfoRequest]
    ) -> models.GetWxPayFaceAuthInfoResponse:
        """获取刷脸终端调用凭证.

        POST /face/get_wxpayface_authinfo。

        Args:
            **fields: GetWxPayFaceAuthInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "face.getWxPayFaceAuthInfo", fields, models.GetWxPayFaceAuthInfoResponse
        )

    async def short_url(
        self, **fields: Unpack[models.ShortUrlRequest]
    ) -> models.ShortUrlResponse:
        """转换 Native 短链接.

        POST /tools/shorturl。

        Args:
            **fields: ShortUrlRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "tools.shortUrl", fields, models.ShortUrlResponse
        )


class PartnerToolAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    async def auth_code_to_open_id(
        self, **fields: Unpack[models.PartnerAuthCodeToOpenIdRequest]
    ) -> models.PartnerAuthCodeToOpenIdResponse:
        """付款码换取 OpenID.

        POST /tools/authcodetoopenid。

        Args:
            **fields: PartnerAuthCodeToOpenIdRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "tools.authCodeToOpenId", fields, models.PartnerAuthCodeToOpenIdResponse
        )

    async def report(
        self, **fields: Unpack[models.PartnerReportRequest]
    ) -> models.PartnerReportResponse:
        """交易保障上报.

        POST /payitil/report。

        Args:
            **fields: PartnerReportRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "payitil.report", fields, models.PartnerReportResponse
        )

    async def face_auth_info(
        self, **fields: Unpack[models.PartnerGetWxPayFaceAuthInfoRequest]
    ) -> models.PartnerGetWxPayFaceAuthInfoResponse:
        """获取刷脸终端调用凭证.

        POST /face/get_wxpayface_authinfo。

        Args:
            **fields: PartnerGetWxPayFaceAuthInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "face.getWxPayFaceAuthInfo",
            fields,
            models.PartnerGetWxPayFaceAuthInfoResponse,
        )

    async def short_url(
        self, **fields: Unpack[models.PartnerShortUrlRequest]
    ) -> models.PartnerShortUrlResponse:
        """转换 Native 短链接.

        POST /tools/shorturl。

        Args:
            **fields: PartnerShortUrlRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._client._ainvoke(
            "tools.shortUrl", fields, models.PartnerShortUrlResponse
        )
