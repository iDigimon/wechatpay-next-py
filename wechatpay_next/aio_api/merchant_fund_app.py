"""Generated resources. Edit spec and tools/generate.py to regenerate."""

from __future__ import annotations

from functools import cached_property
from os import PathLike
from typing import Union, overload

from typing_extensions import Unpack

from ..core.download import DownloadLimits
from ..core.resource import AsyncExecutor, Resource
from ..models import requests as req
from ..models import responses as res


class MerchantFundAppMchTransferTransferBillsAPI(Resource[AsyncExecutor]):
    """merchant.fund_app.mch_transfer.transfer_bills 资源."""

    @overload
    async def get(
        self, **fields: Unpack[req.TransferGetByOutBillNoParams]
    ) -> res.Transfer: ...
    @overload
    async def get(
        self, **fields: Unpack[req.TransferGetByTransferBillNoParams]
    ) -> res.Transfer: ...
    async def get(self, **fields: Unpack[req.TransferGetParams]) -> res.Transfer:
        """按商户单号查询转账或按微信转账单号查询转账.

        GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}
        GET /v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{transfer_bill_no}

        Args:
            **fields: TransferGetParams 请求字段。

        Returns:
            res.Transfer，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return await self._client._execute("v3.transfers.getByOutBillNo", fields)
        return await self._client._execute("v3.transfers.getByTransferBillNo", fields)

    async def create(
        self, **fields: Unpack[req.TransferCreateParams]
    ) -> res.TransferCreateResponse:
        """发起用户确认收款的转账.

        POST /v3/fund-app/mch-transfer/transfer-bills

        Args:
            **fields: TransferCreateParams 请求字段。

        Returns:
            res.TransferCreateResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.create", fields)

    async def cancel(
        self, **fields: Unpack[req.TransferCancelParams]
    ) -> res.TransferCancelResponse:
        """撤销待用户确认的转账.

        POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel

        Args:
            **fields: TransferCancelParams 请求字段。

        Returns:
            res.TransferCancelResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.cancel", fields)

    async def pre_transfer_with_authorization(
        self, **fields: Unpack[req.TransferCreateWithAuthorizationParams]
    ) -> res.TransferCreateWithAuthorizationResponse:
        """发起转账并引导用户授权免确认收款.

        POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization

        Args:
            **fields: TransferCreateWithAuthorizationParams 请求字段。

        Returns:
            res.TransferCreateWithAuthorizationResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute(
            "v3.transfers.createWithAuthorization", fields
        )

    @overload
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedByAuthorizationIdParams]
    ) -> res.AuthorizedTransfer: ...
    @overload
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedByOutAuthorizationNoParams]
    ) -> res.AuthorizedTransfer: ...
    async def transfer(
        self, **fields: Unpack[req.TransferCreateAuthorizedParams]
    ) -> res.AuthorizedTransfer:
        """向已生效的授权账户转账.

        POST /v3/fund-app/mch-transfer/transfer-bills/transfer

        Args:
            **fields: TransferCreateAuthorizedParams 请求字段。

        Returns:
            res.AuthorizedTransfer，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.createAuthorized", fields)


class MerchantFundAppMchTransferUserConfirmAuthorizationAPI(Resource[AsyncExecutor]):
    """merchant.fund_app.mch_transfer.user_confirm_authorization 资源."""

    async def create(
        self, **fields: Unpack[req.TransferAuthorizationCreateParams]
    ) -> res.TransferAuthorizationCreateResponse:
        """单独发起免确认收款授权.

        POST /v3/fund-app/mch-transfer/user-confirm-authorization

        Args:
            **fields: TransferAuthorizationCreateParams 请求字段。

        Returns:
            res.TransferAuthorizationCreateResponse，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.authorizations.create", fields)

    async def get(
        self, **fields: Unpack[req.TransferAuthorizationGetParams]
    ) -> res.TransferAuthorization:
        """按商户侧授权单号查询免确认收款授权.

        GET /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}

        Args:
            **fields: TransferAuthorizationGetParams 请求字段。

        Returns:
            res.TransferAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.authorizations.get", fields)

    async def close(
        self, **fields: Unpack[req.TransferAuthorizationCloseParams]
    ) -> res.ClosedTransferAuthorization:
        """解除免确认收款授权.

        POST /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}/close

        Args:
            **fields: TransferAuthorizationCloseParams 请求字段。

        Returns:
            res.ClosedTransferAuthorization，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        return await self._client._execute("v3.transfers.authorizations.close", fields)


class MerchantFundAppMchTransferElecSignAPI(Resource[AsyncExecutor]):
    """merchant.fund_app.mch_transfer.elec_sign 资源."""

    @overload
    async def apply(
        self, **fields: Unpack[req.TransferReceiptByOutBillNoParams]
    ) -> res.TransferReceiptApplication: ...
    @overload
    async def apply(
        self, **fields: Unpack[req.TransferReceiptByTransferBillNoParams]
    ) -> res.TransferReceiptApplication: ...
    async def apply(
        self, **fields: Unpack[req.TransferReceiptParams]
    ) -> res.TransferReceiptApplication:
        """按商户转账单号申请电子回单或按微信转账单号申请电子回单.

        POST /v3/fund-app/mch-transfer/elecsign/out-bill-no
        POST /v3/fund-app/mch-transfer/elecsign/transfer-bill-no

        Args:
            **fields: TransferReceiptParams 请求字段。

        Returns:
            res.TransferReceiptApplication，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return await self._client._execute(
                "v3.transfers.receipts.applyByOutBillNo", fields
            )
        return await self._client._execute(
            "v3.transfers.receipts.applyByTransferBillNo", fields
        )

    @overload
    async def get(
        self, **fields: Unpack[req.TransferReceiptByOutBillNoParams]
    ) -> res.TransferReceipt: ...
    @overload
    async def get(
        self, **fields: Unpack[req.TransferReceiptByTransferBillNoParams]
    ) -> res.TransferReceipt: ...
    async def get(
        self, **fields: Unpack[req.TransferReceiptParams]
    ) -> res.TransferReceipt:
        """按商户转账单号查询电子回单或按微信转账单号查询电子回单.

        GET /v3/fund-app/mch-transfer/elecsign/out-bill-no/{out_bill_no}
        GET /v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{transfer_bill_no}

        Args:
            **fields: TransferReceiptParams 请求字段。

        Returns:
            res.TransferReceipt，详见对应接口契约。

        Raises:
            WeChatPayError: 请求校验、网络、验签或业务处理失败。
        """
        if "out_bill_no" in fields:
            return await self._client._execute(
                "v3.transfers.receipts.getByOutBillNo", fields
            )
        return await self._client._execute(
            "v3.transfers.receipts.getByTransferBillNo", fields
        )

    async def download(
        self, result: res.TransferReceipt, **limits: Unpack[DownloadLimits]
    ) -> bytes:
        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""
        return await self._client.download.receipt(result, **limits)

    async def download_to_file(
        self,
        result: res.TransferReceipt,
        path: Union[str, PathLike[str]],
        **limits: Unpack[DownloadLimits],
    ) -> int:
        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""
        return await self._client.download._to_file("receipt", result, path, **limits)


class MerchantFundAppMchTransferAPI(Resource[AsyncExecutor]):
    """merchant.fund_app.mch_transfer 资源."""

    @cached_property
    def transfer_bills(self) -> MerchantFundAppMchTransferTransferBillsAPI:
        """访问 transfer_bills 资源."""
        return self.__dict__.setdefault(
            "transfer_bills", MerchantFundAppMchTransferTransferBillsAPI(self._client)
        )

    @cached_property
    def user_confirm_authorization(
        self,
    ) -> MerchantFundAppMchTransferUserConfirmAuthorizationAPI:
        """访问 user_confirm_authorization 资源."""
        return self.__dict__.setdefault(
            "user_confirm_authorization",
            MerchantFundAppMchTransferUserConfirmAuthorizationAPI(self._client),
        )

    @cached_property
    def elec_sign(self) -> MerchantFundAppMchTransferElecSignAPI:
        """访问 elec_sign 资源."""
        return self.__dict__.setdefault(
            "elec_sign", MerchantFundAppMchTransferElecSignAPI(self._client)
        )


class MerchantFundAppAPI(Resource[AsyncExecutor]):
    """merchant.fund_app 资源."""

    @cached_property
    def mch_transfer(self) -> MerchantFundAppMchTransferAPI:
        """访问 mch_transfer 资源."""
        return self.__dict__.setdefault(
            "mch_transfer", MerchantFundAppMchTransferAPI(self._client)
        )
