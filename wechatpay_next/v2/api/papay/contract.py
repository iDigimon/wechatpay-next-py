"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing_extensions import Unpack, overload

from ... import models
from ..._client import Resource
from ...client import Client, PartnerClient


class ContractAPI(Resource[Client]):
    """绑定一个 V2 Client，复用该客户端的凭据和会话."""

    _client_type = Client

    def pre_entrust_web(
        self, **fields: Unpack[models.PreEntrustWebRequest]
    ) -> models.PreEntrustWebResponse:
        """APP 纯签约预签约.

        POST /papay/preentrustweb。

        Args:
            **fields: PreEntrustWebRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.preEntrustWeb", fields, models.PreEntrustWebResponse
        )

    def h5_entrust_web(
        self, **fields: Unpack[models.H5EntrustWebRequest]
    ) -> models.H5EntrustWebResponse:
        """H5 纯签约.

        GET /papay/h5entrustweb。

        Args:
            **fields: H5EntrustWebRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.h5EntrustWeb", fields, models.H5EntrustWebResponse
        )

    @overload
    def delete(
        self, **fields: Unpack[models.DeleteContractByContractIdRequest]
    ) -> models.DeleteContractResponse: ...
    @overload
    def delete(
        self, **fields: Unpack[models.DeleteContractByPlanIdAndContractCodeRequest]
    ) -> models.DeleteContractResponse: ...
    def delete(
        self, **fields: Unpack[models.DeleteContractRequest]
    ) -> models.DeleteContractResponse:
        """申请解约.

        POST /papay/deletecontract。

        Args:
            **fields: DeleteContractRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.deleteContract", fields, models.DeleteContractResponse
        )

    @overload
    def query(
        self, **fields: Unpack[models.QueryContractByContractIdRequest]
    ) -> models.QueryContractResponse: ...
    @overload
    def query(
        self, **fields: Unpack[models.QueryContractByPlanIdAndContractCodeRequest]
    ) -> models.QueryContractResponse: ...
    def query(
        self, **fields: Unpack[models.QueryContractRequest]
    ) -> models.QueryContractResponse:
        """查询签约关系.

        POST /papay/querycontract。

        Args:
            **fields: QueryContractRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.queryContract", fields, models.QueryContractResponse
        )


class PartnerContractAPI(Resource[PartnerClient]):
    """绑定一个 V2 PartnerClient，复用该客户端的凭据和会话."""

    _client_type = PartnerClient

    def pre_entrust_web(
        self, **fields: Unpack[models.PartnerPreEntrustWebRequest]
    ) -> models.PartnerPreEntrustWebResponse:
        """APP 纯签约预签约.

        POST /papay/partner/preentrustweb。

        Args:
            **fields: PartnerPreEntrustWebRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.preEntrustWeb", fields, models.PartnerPreEntrustWebResponse
        )

    def h5_entrust_web(
        self, **fields: Unpack[models.PartnerH5EntrustWebRequest]
    ) -> models.PartnerH5EntrustWebResponse:
        """H5 纯签约.

        GET /papay/partner/h5entrustweb。

        Args:
            **fields: PartnerH5EntrustWebRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.h5EntrustWeb", fields, models.PartnerH5EntrustWebResponse
        )

    @overload
    def delete(
        self, **fields: Unpack[models.PartnerDeleteContractByContractIdRequest]
    ) -> models.PartnerDeleteContractResponse: ...
    @overload
    def delete(
        self,
        **fields: Unpack[models.PartnerDeleteContractByPlanIdAndContractCodeRequest],
    ) -> models.PartnerDeleteContractResponse: ...
    def delete(
        self, **fields: Unpack[models.PartnerDeleteContractRequest]
    ) -> models.PartnerDeleteContractResponse:
        """申请解约.

        POST /papay/deletecontract。

        Args:
            **fields: PartnerDeleteContractRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.deleteContract", fields, models.PartnerDeleteContractResponse
        )

    @overload
    def query(
        self, **fields: Unpack[models.PartnerQueryContractByContractIdRequest]
    ) -> models.PartnerQueryContractResponse: ...
    @overload
    def query(
        self,
        **fields: Unpack[models.PartnerQueryContractByPlanIdAndContractCodeRequest],
    ) -> models.PartnerQueryContractResponse: ...
    def query(
        self, **fields: Unpack[models.PartnerQueryContractRequest]
    ) -> models.PartnerQueryContractResponse:
        """查询签约关系.

        POST /papay/partner/querycontract。

        Args:
            **fields: PartnerQueryContractRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._client._invoke(
            "papay.queryContract", fields, models.PartnerQueryContractResponse
        )
