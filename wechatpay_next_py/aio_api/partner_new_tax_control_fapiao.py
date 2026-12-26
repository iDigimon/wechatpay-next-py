"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from typing import Literal, Optional

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class PartnerNewTaxControlFapiaoFapiaoMerchantAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao.fapiao_merchant 资源."""

    async def get_sp_invite_url(
        self, **fields: Unpack[req.InvoiceInviteUrlParams]
    ) -> res.InvoiceInviteUrl:
        """获取电子发票开通邀请链接.

        GET /v3/new-tax-control-fapiao/fapiaomerchant/getspinviteurl

        Args:
            **fields: InvoiceInviteUrlParams 请求字段。

        Returns:
            res.InvoiceInviteUrl，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.merchants.getInviteUrl", fields
        )

    async def list_sp_invite_mch_info(
        self, **fields: Unpack[req.InvoiceInvitedListParams]
    ) -> res.InvoiceInvitedPage:
        """分页查询邀请开通结果.

        GET /v3/new-tax-control-fapiao/fapiaomerchant/listspinvitemchinfo

        Args:
            **fields: InvoiceInvitedListParams 请求字段。

        Returns:
            res.InvoiceInvitedPage，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.merchants.listInvited", fields
        )


class PartnerNewTaxControlFapiaoMerchantAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao.merchant 资源."""

    async def check_status(
        self, **fields: Unpack[req.InvoiceMerchantStatusParams]
    ) -> res.InvoiceMerchantStatus:
        """检查子商户开票功能状态.

        GET /v3/new-tax-control-fapiao/merchant/{sub_mchid}/check-status

        Args:
            **fields: InvoiceMerchantStatusParams 请求字段。

        Returns:
            res.InvoiceMerchantStatus，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.merchants.checkStatus", fields
        )

    async def development_config(
        self, **fields: Unpack[req.InvoiceConfigureParams]
    ) -> res.InvoiceConfiguration:
        """配置电子发票回调和账单入口.

        PATCH /v3/new-tax-control-fapiao/merchant/development-config

        Args:
            **fields: InvoiceConfigureParams 请求字段。

        Returns:
            res.InvoiceConfiguration，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.merchants.configure", fields
        )


class PartnerNewTaxControlFapiaoCardTemplateAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao.card_template 资源."""

    async def create(
        self, **fields: Unpack[req.InvoiceTemplateCreateParams]
    ) -> res.InvoiceTemplate:
        """创建电子发票卡券模板.

        POST /v3/new-tax-control-fapiao/card-template

        Args:
            **fields: InvoiceTemplateCreateParams 请求字段。

        Returns:
            res.InvoiceTemplate，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.templates.create", fields
        )


class PartnerNewTaxControlFapiaoUserTitleAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao.user_title 资源."""

    async def title_url(
        self, **fields: Unpack[req.InvoiceTitleUrlParams]
    ) -> res.InvoiceTitleUrl:
        """获取用户抬头填写链接.

        GET /v3/new-tax-control-fapiao/user-title/title-url

        Args:
            **fields: InvoiceTitleUrlParams 请求字段。

        Returns:
            res.InvoiceTitleUrl，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.invoice.titles.getUrl", fields)

    async def get(
        self, **fields: Unpack[req.InvoiceTitleGetParams]
    ) -> res.InvoiceTitle:
        """查询用户填写的抬头.

        GET /v3/new-tax-control-fapiao/user-title

        Args:
            **fields: InvoiceTitleGetParams 请求字段。

        Returns:
            res.InvoiceTitle，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.invoice.titles.get", fields)


class PartnerNewTaxControlFapiaoFapiaoApplicationsFapiaoFilesAPI(
    Resource[AsyncExecutor]
):
    """partner.new_tax_control_fapiao.fapiao_applications.fapiao_files 资源."""

    async def get(
        self, **fields: Unpack[req.InvoiceFilesGetParams]
    ) -> res.InvoiceFiles:
        """获取电子发票文件下载信息.

        GET /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/fapiao-files

        Args:
            **fields: InvoiceFilesGetParams 请求字段。

        Returns:
            res.InvoiceFiles，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.invoice.files.get", fields)

    async def download(
        self,
        result: res.InvoiceFiles,
        *,
        fapiao_id: str,
        openid: str,
        invoice_no: str,
        invoice_code: Optional[str] = None,
        file_format: Optional[Literal["PDF", "XML", "OFD"]] = None,
        **limits: Unpack[DownloadLimits],
    ) -> bytes:
        """用本客户端已验签的发票信息和指定的发票标识下载文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.invoice(
            result,
            fapiao_id=fapiao_id,
            openid=openid,
            invoice_no=invoice_no,
            invoice_code=invoice_code,
            file_format=file_format,
            **limits,
        )


class PartnerNewTaxControlFapiaoFapiaoApplicationsAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao.fapiao_applications 资源."""

    async def issue_general(
        self, **fields: Unpack[req.InvoiceIssueGeneralParams]
    ) -> None:
        """开具通用行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-general

        Args:
            **fields: InvoiceIssueGeneralParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.issueGeneral", fields
        )

    async def real_estate_leasing(
        self, **fields: Unpack[req.InvoiceIssueRealEstateLeasingParams]
    ) -> None:
        """开具不动产租赁行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/real-estate-leasing

        Args:
            **fields: InvoiceIssueRealEstateLeasingParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.issueRealEstateLeasing", fields
        )

    async def issue_refined_oil(
        self, **fields: Unpack[req.InvoiceIssueRefinedOilParams]
    ) -> None:
        """开具成品油行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-refined-oil

        Args:
            **fields: InvoiceIssueRefinedOilParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.issueRefinedOil", fields
        )

    async def issue_passenger_transport(
        self, **fields: Unpack[req.InvoiceIssuePassengerTransportParams]
    ) -> None:
        """开具旅客运输行业电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/issue-passenger-transport

        Args:
            **fields: InvoiceIssuePassengerTransportParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.issuePassengerTransport", fields
        )

    async def reverse(self, **fields: Unpack[req.InvoiceReverseParams]) -> None:
        """申请冲红电子发票，受理后按申请单回查.

        POST /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/reverse

        Args:
            **fields: InvoiceReverseParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.reverse", fields
        )

    async def get(
        self, **fields: Unpack[req.InvoiceApplicationGetParams]
    ) -> res.InvoiceApplication:
        """按申请单查询开票、冲红和插卡结果.

        GET /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}

        Args:
            **fields: InvoiceApplicationGetParams 请求字段。

        Returns:
            res.InvoiceApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.get", fields
        )

    @cached_property
    def fapiao_files(
        self,
    ) -> PartnerNewTaxControlFapiaoFapiaoApplicationsFapiaoFilesAPI:
        """访问 fapiao_files 资源."""
        return self.__dict__.setdefault(
            "fapiao_files",
            PartnerNewTaxControlFapiaoFapiaoApplicationsFapiaoFilesAPI(self._client),
        )

    async def upload_fapiao_file(
        self, **fields: Unpack[req.InvoiceFileUploadParams]
    ) -> res.InvoiceFileUpload:
        """上传自行开具的 PDF 电子发票.

        POST /v3/new-tax-control-fapiao/fapiao-applications/upload-fapiao-file

        Args:
            **fields: InvoiceFileUploadParams 请求字段。

        Returns:
            res.InvoiceFileUpload，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.partner.invoice.files.upload", fields)

    async def insert_cards(self, **fields: Unpack[req.InvoiceInsertParams]) -> None:
        """将自行开具的发票插入卡包，受理后按申请单回查.

        POST /v3/new-tax-control-fapiao/fapiao-applications/{fapiao_apply_id}/insert-cards

        Args:
            **fields: InvoiceInsertParams 请求字段。

        Returns:
            None，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.partner.invoice.applications.insert", fields
        )


class PartnerNewTaxControlFapiaoAPI(Resource[AsyncExecutor]):
    """partner.new_tax_control_fapiao 资源."""

    @cached_property
    def fapiao_merchant(self) -> PartnerNewTaxControlFapiaoFapiaoMerchantAPI:
        """访问 fapiao_merchant 资源."""
        return self.__dict__.setdefault(
            "fapiao_merchant", PartnerNewTaxControlFapiaoFapiaoMerchantAPI(self._client)
        )

    @cached_property
    def merchant(self) -> PartnerNewTaxControlFapiaoMerchantAPI:
        """访问 merchant 资源."""
        return self.__dict__.setdefault(
            "merchant", PartnerNewTaxControlFapiaoMerchantAPI(self._client)
        )

    @cached_property
    def card_template(self) -> PartnerNewTaxControlFapiaoCardTemplateAPI:
        """访问 card_template 资源."""
        return self.__dict__.setdefault(
            "card_template", PartnerNewTaxControlFapiaoCardTemplateAPI(self._client)
        )

    @cached_property
    def user_title(self) -> PartnerNewTaxControlFapiaoUserTitleAPI:
        """访问 user_title 资源."""
        return self.__dict__.setdefault(
            "user_title", PartnerNewTaxControlFapiaoUserTitleAPI(self._client)
        )

    @cached_property
    def fapiao_applications(self) -> PartnerNewTaxControlFapiaoFapiaoApplicationsAPI:
        """访问 fapiao_applications 资源."""
        return self.__dict__.setdefault(
            "fapiao_applications",
            PartnerNewTaxControlFapiaoFapiaoApplicationsAPI(self._client),
        )
