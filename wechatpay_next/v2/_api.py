"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from functools import cached_property

from typing_extensions import Unpack, overload

from . import models
from ._client import (
    AsyncResource,
    AsyncSandboxSession,
    AsyncSession,
    Resource,
    SandboxSession,
    Session,
)


class Client(Session):
    """微信支付 V2 Client."""

    @cached_property
    def pay(self) -> "PayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return PayAPI(self)

    @cached_property
    def secapi(self) -> "SecapiAPI":
        """返回绑定到当前客户端的 secapi 资源."""
        return SecapiAPI(self)

    @cached_property
    def tools(self) -> "ToolsAPI":
        """返回绑定到当前客户端的 tools 资源."""
        return ToolsAPI(self)

    @cached_property
    def payitil(self) -> "PayitilAPI":
        """返回绑定到当前客户端的 payitil 资源."""
        return PayitilAPI(self)

    @cached_property
    def mmpaymkttransfers(self) -> "MmpaymkttransfersAPI":
        """返回绑定到当前客户端的 mmpaymkttransfers 资源."""
        return MmpaymkttransfersAPI(self)

    @cached_property
    def cgi_bin(self) -> "CgiBinAPI":
        """返回绑定到当前客户端的 cgi_bin 资源."""
        return CgiBinAPI(self)

    @cached_property
    def face(self) -> "FaceAPI":
        """返回绑定到当前客户端的 face 资源."""
        return FaceAPI(self)

    @cached_property
    def papay(self) -> "PapayAPI":
        """返回绑定到当前客户端的 papay 资源."""
        return PapayAPI(self)

    @cached_property
    def risk(self) -> "RiskAPI":
        """返回绑定到当前客户端的 risk 资源."""
        return RiskAPI(self)

    @cached_property
    def mmpaysptrans(self) -> "MmpaysptransAPI":
        """返回绑定到当前客户端的 mmpaysptrans 资源."""
        return MmpaysptransAPI(self)


class PayAPI(Resource):
    """微信支付 V2 PayAPI."""

    def unified_order(
        self, **fields: Unpack[models.UnifiedOrderRequest]
    ) -> models.UnifiedOrderResponse:
        """统一下单.

        POST /pay/unifiedorder。

        Args:
            **fields: UnifiedOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.unifiedOrder", fields, models.UnifiedOrderResponse
        )

    @overload
    def order_query(
        self, **fields: Unpack[models.OrderQueryByOutTradeNoRequest]
    ) -> models.OrderQueryResponse: ...
    @overload
    def order_query(
        self, **fields: Unpack[models.OrderQueryByTransactionIdRequest]
    ) -> models.OrderQueryResponse: ...
    def order_query(
        self, **fields: Unpack[models.OrderQueryRequest]
    ) -> models.OrderQueryResponse:
        """查询订单.

        POST /pay/orderquery。

        Args:
            **fields: OrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.orderQuery", fields, models.OrderQueryResponse
        )

    def close_order(
        self, **fields: Unpack[models.CloseOrderRequest]
    ) -> models.CloseOrderResponse:
        """关闭订单.

        POST /pay/closeorder。

        Args:
            **fields: CloseOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.closeOrder", fields, models.CloseOrderResponse
        )

    def micro_pay(
        self, **fields: Unpack[models.MicroPayRequest]
    ) -> models.MicroPayResponse:
        """付款码支付.

        POST /pay/micropay。

        Args:
            **fields: MicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke("pay.microPay", fields, models.MicroPayResponse)

    @overload
    def refund_query(
        self, **fields: Unpack[models.RefundQueryByOutTradeNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def refund_query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def refund_query(
        self, **fields: Unpack[models.RefundQueryByOutRefundNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def refund_query(
        self, **fields: Unpack[models.RefundQueryByRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    def refund_query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdAndRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    def refund_query(
        self, **fields: Unpack[models.RefundQueryRequest]
    ) -> models.RefundQueryResponse:
        """查询退款.

        POST /pay/refundquery。

        Args:
            **fields: RefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.refundQuery", fields, models.RefundQueryResponse
        )

    def download_bill(self, **fields: Unpack[models.DownloadBillRequest]) -> bytes:
        """下载交易账单.

        POST /pay/downloadbill。

        Args:
            **fields: DownloadBillRequest 的关键字参数。

        Returns:
            账单文件原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke("pay.downloadBill", fields, bytes)

    def download_fund_flow(
        self, **fields: Unpack[models.DownloadFundFlowRequest]
    ) -> bytes:
        """下载资金账单.

        POST /pay/downloadfundflow。需要商户双向证书。

        Args:
            **fields: DownloadFundFlowRequest 的关键字参数。

        Returns:
            已核对摘要、笔数和金额的资金账单原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke("pay.downloadFundFlow", fields, bytes)

    def profit_sharing_query(
        self, **fields: Unpack[models.ProfitSharingQueryRequest]
    ) -> models.ProfitSharingQueryResponse:
        """查询分账结果.

        POST /pay/profitsharingquery。

        Args:
            **fields: ProfitSharingQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.profitSharingQuery", fields, models.ProfitSharingQueryResponse
        )

    def profit_sharing_add_receiver(
        self, **fields: Unpack[models.ProfitSharingAddReceiverRequest]
    ) -> models.ProfitSharingAddReceiverResponse:
        """添加分账接收方.

        POST /pay/profitsharingaddreceiver。

        Args:
            **fields: ProfitSharingAddReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.profitSharingAddReceiver",
            fields,
            models.ProfitSharingAddReceiverResponse,
        )

    def profit_sharing_remove_receiver(
        self, **fields: Unpack[models.ProfitSharingRemoveReceiverRequest]
    ) -> models.ProfitSharingRemoveReceiverResponse:
        """删除分账接收方.

        POST /pay/profitsharingremovereceiver。

        Args:
            **fields: ProfitSharingRemoveReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.profitSharingRemoveReceiver",
            fields,
            models.ProfitSharingRemoveReceiverResponse,
        )

    def profit_sharing_order_amount_query(
        self, **fields: Unpack[models.ProfitSharingOrderAmountQueryRequest]
    ) -> models.ProfitSharingOrderAmountQueryResponse:
        """查询订单待分账金额.

        POST /pay/profitsharingorderamountquery。

        Args:
            **fields: ProfitSharingOrderAmountQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.profitSharingOrderAmountQuery",
            fields,
            models.ProfitSharingOrderAmountQueryResponse,
        )

    @overload
    def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOrderIdRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    @overload
    def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryRequest]
    ) -> models.ProfitSharingReturnQueryResponse:
        """查询分账回退结果.

        POST /pay/profitsharingreturnquery。

        Args:
            **fields: ProfitSharingReturnQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.profitSharingReturnQuery",
            fields,
            models.ProfitSharingReturnQueryResponse,
        )

    def contract_order(
        self, **fields: Unpack[models.ContractOrderRequest]
    ) -> models.ContractOrderResponse:
        """支付中签约.

        POST /pay/contractorder。

        Args:
            **fields: ContractOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.contractOrder", fields, models.ContractOrderResponse
        )

    def pap_pay_apply(
        self, **fields: Unpack[models.PapPayApplyRequest]
    ) -> models.PapPayApplyResponse:
        """申请扣款.

        POST /pay/pappayapply。

        Args:
            **fields: PapPayApplyRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "pay.papPayApply", fields, models.PapPayApplyResponse
        )


class SecapiAPI(Resource):
    """微信支付 V2 SecapiAPI."""

    @cached_property
    def pay(self) -> "SecapiPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return SecapiPayAPI(self._session)


class SecapiPayAPI(Resource):
    """微信支付 V2 SecapiPayAPI."""

    @overload
    def reverse(
        self, **fields: Unpack[models.ReverseByOutTradeNoRequest]
    ) -> models.ReverseResponse: ...
    @overload
    def reverse(
        self, **fields: Unpack[models.ReverseByTransactionIdRequest]
    ) -> models.ReverseResponse: ...
    def reverse(
        self, **fields: Unpack[models.ReverseRequest]
    ) -> models.ReverseResponse:
        """撤销付款码订单.

        POST /secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: ReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "secapi.pay.reverse", fields, models.ReverseResponse
        )

    @overload
    def refund(
        self, **fields: Unpack[models.RefundByOutTradeNoRequest]
    ) -> models.RefundResponse: ...
    @overload
    def refund(
        self, **fields: Unpack[models.RefundByTransactionIdRequest]
    ) -> models.RefundResponse: ...
    def refund(self, **fields: Unpack[models.RefundRequest]) -> models.RefundResponse:
        """申请退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: RefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke("secapi.pay.refund", fields, models.RefundResponse)

    def profit_sharing(
        self, **fields: Unpack[models.ProfitSharingRequest]
    ) -> models.ProfitSharingResponse:
        """请求单次分账.

        POST /secapi/pay/profitsharing。需要商户双向证书。

        Args:
            **fields: ProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "secapi.pay.profitSharing", fields, models.ProfitSharingResponse
        )

    def multi_profit_sharing(
        self, **fields: Unpack[models.MultiProfitSharingRequest]
    ) -> models.MultiProfitSharingResponse:
        """请求多次分账.

        POST /secapi/pay/multiprofitsharing。需要商户双向证书。

        Args:
            **fields: MultiProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "secapi.pay.multiProfitSharing", fields, models.MultiProfitSharingResponse
        )

    def profit_sharing_finish(
        self, **fields: Unpack[models.ProfitSharingFinishRequest]
    ) -> models.ProfitSharingFinishResponse:
        """完结分账.

        POST /secapi/pay/profitsharingfinish。需要商户双向证书。

        Args:
            **fields: ProfitSharingFinishRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "secapi.pay.profitSharingFinish", fields, models.ProfitSharingFinishResponse
        )

    @overload
    def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnByOrderIdRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    @overload
    def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnRequest]
    ) -> models.ProfitSharingReturnResponse:
        """分账回退.

        POST /secapi/pay/profitsharingreturn。需要商户双向证书。

        Args:
            **fields: ProfitSharingReturnRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "secapi.pay.profitSharingReturn", fields, models.ProfitSharingReturnResponse
        )


class ToolsAPI(Resource):
    """微信支付 V2 ToolsAPI."""

    def auth_code_to_open_id(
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
        return self._session._invoke(
            "tools.authCodeToOpenId", fields, models.AuthCodeToOpenIdResponse
        )

    def short_url(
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
        return self._session._invoke("tools.shortUrl", fields, models.ShortUrlResponse)


class PayitilAPI(Resource):
    """微信支付 V2 PayitilAPI."""

    def report(self, **fields: Unpack[models.ReportRequest]) -> models.ReportResponse:
        """交易保障上报.

        POST /payitil/report。

        Args:
            **fields: ReportRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke("payitil.report", fields, models.ReportResponse)


class MmpaymkttransfersAPI(Resource):
    """微信支付 V2 MmpaymkttransfersAPI."""

    @cached_property
    def promotion(self) -> "MmpaymkttransfersPromotionAPI":
        """返回绑定到当前客户端的 promotion 资源."""
        return MmpaymkttransfersPromotionAPI(self._session)

    def send_red_pack(
        self, **fields: Unpack[models.SendRedPackRequest]
    ) -> models.SendRedPackResponse:
        """发放普通红包.

        POST /mmpaymkttransfers/sendredpack。需要商户双向证书。

        Args:
            **fields: SendRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.sendRedPack", fields, models.SendRedPackResponse
        )

    def get_hb_info(
        self, **fields: Unpack[models.GetHbInfoRequest]
    ) -> models.GetHbInfoResponse:
        """查询红包记录.

        POST /mmpaymkttransfers/gethbinfo。需要商户双向证书。

        Args:
            **fields: GetHbInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.getHbInfo", fields, models.GetHbInfoResponse
        )

    def send_work_wx_red_pack(
        self, **fields: Unpack[models.SendWorkWxRedPackRequest]
    ) -> models.SendWorkWxRedPackResponse:
        """发放企业红包.

        POST /mmpaymkttransfers/sendworkwxredpack。需要商户双向证书。

        Args:
            **fields: SendWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.sendWorkWxRedPack",
            fields,
            models.SendWorkWxRedPackResponse,
        )

    def query_work_wx_red_pack(
        self, **fields: Unpack[models.QueryWorkWxRedPackRequest]
    ) -> models.QueryWorkWxRedPackResponse:
        """查询企业红包.

        POST /mmpaymkttransfers/queryworkwxredpack。需要商户双向证书。

        Args:
            **fields: QueryWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.queryWorkWxRedPack",
            fields,
            models.QueryWorkWxRedPackResponse,
        )

    def send_mini_program_hb(
        self, **fields: Unpack[models.SendMiniProgramHbRequest]
    ) -> models.SendMiniProgramHbResponse:
        """发放小程序红包（存量商户）.

        POST /mmpaymkttransfers/sendminiprogramhb。需要商户双向证书。

        Args:
            **fields: SendMiniProgramHbRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.sendMiniProgramHb",
            fields,
            models.SendMiniProgramHbResponse,
        )


class MmpaymkttransfersPromotionAPI(Resource):
    """微信支付 V2 MmpaymkttransfersPromotionAPI."""

    def pay_ww_sp_trans2_pocket(
        self, **fields: Unpack[models.PayWwSpTrans2PocketRequest]
    ) -> models.PayWwSpTrans2PocketResponse:
        """向员工付款.

        POST /mmpaymkttransfers/promotion/paywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: PayWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.promotion.payWwSpTrans2Pocket",
            fields,
            models.PayWwSpTrans2PocketResponse,
        )

    def query_ww_sp_trans2_pocket(
        self, **fields: Unpack[models.QueryWwSpTrans2PocketRequest]
    ) -> models.QueryWwSpTrans2PocketResponse:
        """查询员工付款.

        POST /mmpaymkttransfers/promotion/querywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: QueryWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaymkttransfers.promotion.queryWwSpTrans2Pocket",
            fields,
            models.QueryWwSpTrans2PocketResponse,
        )


class CgiBinAPI(Resource):
    """微信支付 V2 CgiBinAPI."""

    @cached_property
    def mch(self) -> "CgiBinMchAPI":
        """返回绑定到当前客户端的 mch 资源."""
        return CgiBinMchAPI(self._session)


class CgiBinMchAPI(Resource):
    """微信支付 V2 CgiBinMchAPI."""

    @cached_property
    def customs(self) -> "CgiBinMchCustomsAPI":
        """返回绑定到当前客户端的 customs 资源."""
        return CgiBinMchCustomsAPI(self._session)

    @cached_property
    def new_customs(self) -> "CgiBinMchNewCustomsAPI":
        """返回绑定到当前客户端的 new_customs 资源."""
        return CgiBinMchNewCustomsAPI(self._session)


class CgiBinMchCustomsAPI(Resource):
    """微信支付 V2 CgiBinMchCustomsAPI."""

    def custom_declare_order(
        self, **fields: Unpack[models.CustomDeclareOrderRequest]
    ) -> models.CustomDeclareOrderResponse:
        """提交报关.

        POST /cgi-bin/mch/customs/customdeclareorder。

        Args:
            **fields: CustomDeclareOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "cgiBin.mch.customs.customDeclareOrder",
            fields,
            models.CustomDeclareOrderResponse,
        )

    @overload
    def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryByOutTradeNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryByTransactionIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryRequest]
    ) -> models.CustomDeclareQueryResponse:
        """查询报关.

        POST /cgi-bin/mch/customs/customdeclarequery。

        Args:
            **fields: CustomDeclareQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "cgiBin.mch.customs.customDeclareQuery",
            fields,
            models.CustomDeclareQueryResponse,
        )


class CgiBinMchNewCustomsAPI(Resource):
    """微信支付 V2 CgiBinMchNewCustomsAPI."""

    @overload
    def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByOutTradeNoRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    @overload
    def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByTransactionIdRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareRequest]
    ) -> models.CustomDeclareRedeclareResponse:
        """重新报关.

        POST /cgi-bin/mch/newcustoms/customdeclareredeclare。

        Args:
            **fields: CustomDeclareRedeclareRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "cgiBin.mch.newCustoms.customDeclareRedeclare",
            fields,
            models.CustomDeclareRedeclareResponse,
        )


class FaceAPI(Resource):
    """微信支付 V2 FaceAPI."""

    def get_wx_pay_face_auth_info(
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
        return self._session._invoke(
            "face.getWxPayFaceAuthInfo", fields, models.GetWxPayFaceAuthInfoResponse
        )


class PapayAPI(Resource):
    """微信支付 V2 PapayAPI."""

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
        return self._session._invoke(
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
        return self._session._invoke(
            "papay.h5EntrustWeb", fields, models.H5EntrustWebResponse
        )

    @overload
    def delete_contract(
        self, **fields: Unpack[models.DeleteContractByContractIdRequest]
    ) -> models.DeleteContractResponse: ...
    @overload
    def delete_contract(
        self, **fields: Unpack[models.DeleteContractByPlanIdAndContractCodeRequest]
    ) -> models.DeleteContractResponse: ...
    def delete_contract(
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
        return self._session._invoke(
            "papay.deleteContract", fields, models.DeleteContractResponse
        )

    @overload
    def query_contract(
        self, **fields: Unpack[models.QueryContractByContractIdRequest]
    ) -> models.QueryContractResponse: ...
    @overload
    def query_contract(
        self, **fields: Unpack[models.QueryContractByPlanIdAndContractCodeRequest]
    ) -> models.QueryContractResponse: ...
    def query_contract(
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
        return self._session._invoke(
            "papay.queryContract", fields, models.QueryContractResponse
        )


class RiskAPI(Resource):
    """微信支付 V2 RiskAPI."""

    def get_public_key(self) -> models.GetPublicKeyResponse:
        """获取银行卡付款 RSA 公钥.

        POST /risk/getpublickey。需要商户双向证书。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "risk.getPublicKey", {}, models.GetPublicKeyResponse
        )


class MmpaysptransAPI(Resource):
    """微信支付 V2 MmpaysptransAPI."""

    def pay_bank(
        self, **fields: Unpack[models.PayBankRequest]
    ) -> models.PayBankResponse:
        """付款到银行卡.

        POST /mmpaysptrans/pay_bank。需要商户双向证书。

        Args:
            **fields: PayBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaysptrans.payBank", fields, models.PayBankResponse
        )

    def query_bank(
        self, **fields: Unpack[models.QueryBankRequest]
    ) -> models.QueryBankResponse:
        """查询付款到银行卡结果.

        POST /mmpaysptrans/query_bank。需要商户双向证书。

        Args:
            **fields: QueryBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "mmpaysptrans.queryBank", fields, models.QueryBankResponse
        )


class AsyncClient(AsyncSession):
    """微信支付 V2 AsyncClient."""

    @cached_property
    def pay(self) -> "AsyncPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return AsyncPayAPI(self)

    @cached_property
    def secapi(self) -> "AsyncSecapiAPI":
        """返回绑定到当前客户端的 secapi 资源."""
        return AsyncSecapiAPI(self)

    @cached_property
    def tools(self) -> "AsyncToolsAPI":
        """返回绑定到当前客户端的 tools 资源."""
        return AsyncToolsAPI(self)

    @cached_property
    def payitil(self) -> "AsyncPayitilAPI":
        """返回绑定到当前客户端的 payitil 资源."""
        return AsyncPayitilAPI(self)

    @cached_property
    def mmpaymkttransfers(self) -> "AsyncMmpaymkttransfersAPI":
        """返回绑定到当前客户端的 mmpaymkttransfers 资源."""
        return AsyncMmpaymkttransfersAPI(self)

    @cached_property
    def cgi_bin(self) -> "AsyncCgiBinAPI":
        """返回绑定到当前客户端的 cgi_bin 资源."""
        return AsyncCgiBinAPI(self)

    @cached_property
    def face(self) -> "AsyncFaceAPI":
        """返回绑定到当前客户端的 face 资源."""
        return AsyncFaceAPI(self)

    @cached_property
    def papay(self) -> "AsyncPapayAPI":
        """返回绑定到当前客户端的 papay 资源."""
        return AsyncPapayAPI(self)

    @cached_property
    def risk(self) -> "AsyncRiskAPI":
        """返回绑定到当前客户端的 risk 资源."""
        return AsyncRiskAPI(self)

    @cached_property
    def mmpaysptrans(self) -> "AsyncMmpaysptransAPI":
        """返回绑定到当前客户端的 mmpaysptrans 资源."""
        return AsyncMmpaysptransAPI(self)


class AsyncPayAPI(AsyncResource):
    """微信支付 V2 AsyncPayAPI."""

    async def unified_order(
        self, **fields: Unpack[models.UnifiedOrderRequest]
    ) -> models.UnifiedOrderResponse:
        """统一下单.

        POST /pay/unifiedorder。

        Args:
            **fields: UnifiedOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.unifiedOrder", fields, models.UnifiedOrderResponse
        )

    @overload
    async def order_query(
        self, **fields: Unpack[models.OrderQueryByOutTradeNoRequest]
    ) -> models.OrderQueryResponse: ...
    @overload
    async def order_query(
        self, **fields: Unpack[models.OrderQueryByTransactionIdRequest]
    ) -> models.OrderQueryResponse: ...
    async def order_query(
        self, **fields: Unpack[models.OrderQueryRequest]
    ) -> models.OrderQueryResponse:
        """查询订单.

        POST /pay/orderquery。

        Args:
            **fields: OrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.orderQuery", fields, models.OrderQueryResponse
        )

    async def close_order(
        self, **fields: Unpack[models.CloseOrderRequest]
    ) -> models.CloseOrderResponse:
        """关闭订单.

        POST /pay/closeorder。

        Args:
            **fields: CloseOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.closeOrder", fields, models.CloseOrderResponse
        )

    async def micro_pay(
        self, **fields: Unpack[models.MicroPayRequest]
    ) -> models.MicroPayResponse:
        """付款码支付.

        POST /pay/micropay。

        Args:
            **fields: MicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.microPay", fields, models.MicroPayResponse
        )

    @overload
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryByOutTradeNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryByOutRefundNoRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryByRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    @overload
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryByTransactionIdAndRefundIdRequest]
    ) -> models.RefundQueryResponse: ...
    async def refund_query(
        self, **fields: Unpack[models.RefundQueryRequest]
    ) -> models.RefundQueryResponse:
        """查询退款.

        POST /pay/refundquery。

        Args:
            **fields: RefundQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.refundQuery", fields, models.RefundQueryResponse
        )

    async def download_bill(
        self, **fields: Unpack[models.DownloadBillRequest]
    ) -> bytes:
        """下载交易账单.

        POST /pay/downloadbill。

        Args:
            **fields: DownloadBillRequest 的关键字参数。

        Returns:
            账单文件原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke("pay.downloadBill", fields, bytes)

    async def download_fund_flow(
        self, **fields: Unpack[models.DownloadFundFlowRequest]
    ) -> bytes:
        """下载资金账单.

        POST /pay/downloadfundflow。需要商户双向证书。

        Args:
            **fields: DownloadFundFlowRequest 的关键字参数。

        Returns:
            已核对摘要、笔数和金额的资金账单原始字节。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke("pay.downloadFundFlow", fields, bytes)

    async def profit_sharing_query(
        self, **fields: Unpack[models.ProfitSharingQueryRequest]
    ) -> models.ProfitSharingQueryResponse:
        """查询分账结果.

        POST /pay/profitsharingquery。

        Args:
            **fields: ProfitSharingQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.profitSharingQuery", fields, models.ProfitSharingQueryResponse
        )

    async def profit_sharing_add_receiver(
        self, **fields: Unpack[models.ProfitSharingAddReceiverRequest]
    ) -> models.ProfitSharingAddReceiverResponse:
        """添加分账接收方.

        POST /pay/profitsharingaddreceiver。

        Args:
            **fields: ProfitSharingAddReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.profitSharingAddReceiver",
            fields,
            models.ProfitSharingAddReceiverResponse,
        )

    async def profit_sharing_remove_receiver(
        self, **fields: Unpack[models.ProfitSharingRemoveReceiverRequest]
    ) -> models.ProfitSharingRemoveReceiverResponse:
        """删除分账接收方.

        POST /pay/profitsharingremovereceiver。

        Args:
            **fields: ProfitSharingRemoveReceiverRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.profitSharingRemoveReceiver",
            fields,
            models.ProfitSharingRemoveReceiverResponse,
        )

    async def profit_sharing_order_amount_query(
        self, **fields: Unpack[models.ProfitSharingOrderAmountQueryRequest]
    ) -> models.ProfitSharingOrderAmountQueryResponse:
        """查询订单待分账金额.

        POST /pay/profitsharingorderamountquery。

        Args:
            **fields: ProfitSharingOrderAmountQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.profitSharingOrderAmountQuery",
            fields,
            models.ProfitSharingOrderAmountQueryResponse,
        )

    @overload
    async def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOrderIdRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    @overload
    async def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnQueryResponse: ...
    async def profit_sharing_return_query(
        self, **fields: Unpack[models.ProfitSharingReturnQueryRequest]
    ) -> models.ProfitSharingReturnQueryResponse:
        """查询分账回退结果.

        POST /pay/profitsharingreturnquery。

        Args:
            **fields: ProfitSharingReturnQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.profitSharingReturnQuery",
            fields,
            models.ProfitSharingReturnQueryResponse,
        )

    async def contract_order(
        self, **fields: Unpack[models.ContractOrderRequest]
    ) -> models.ContractOrderResponse:
        """支付中签约.

        POST /pay/contractorder。

        Args:
            **fields: ContractOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.contractOrder", fields, models.ContractOrderResponse
        )

    async def pap_pay_apply(
        self, **fields: Unpack[models.PapPayApplyRequest]
    ) -> models.PapPayApplyResponse:
        """申请扣款.

        POST /pay/pappayapply。

        Args:
            **fields: PapPayApplyRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "pay.papPayApply", fields, models.PapPayApplyResponse
        )


class AsyncSecapiAPI(AsyncResource):
    """微信支付 V2 AsyncSecapiAPI."""

    @cached_property
    def pay(self) -> "AsyncSecapiPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return AsyncSecapiPayAPI(self._session)


class AsyncSecapiPayAPI(AsyncResource):
    """微信支付 V2 AsyncSecapiPayAPI."""

    @overload
    async def reverse(
        self, **fields: Unpack[models.ReverseByOutTradeNoRequest]
    ) -> models.ReverseResponse: ...
    @overload
    async def reverse(
        self, **fields: Unpack[models.ReverseByTransactionIdRequest]
    ) -> models.ReverseResponse: ...
    async def reverse(
        self, **fields: Unpack[models.ReverseRequest]
    ) -> models.ReverseResponse:
        """撤销付款码订单.

        POST /secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: ReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.reverse", fields, models.ReverseResponse
        )

    @overload
    async def refund(
        self, **fields: Unpack[models.RefundByOutTradeNoRequest]
    ) -> models.RefundResponse: ...
    @overload
    async def refund(
        self, **fields: Unpack[models.RefundByTransactionIdRequest]
    ) -> models.RefundResponse: ...
    async def refund(
        self, **fields: Unpack[models.RefundRequest]
    ) -> models.RefundResponse:
        """申请退款.

        POST /secapi/pay/refund。需要商户双向证书。

        Args:
            **fields: RefundRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.refund", fields, models.RefundResponse
        )

    async def profit_sharing(
        self, **fields: Unpack[models.ProfitSharingRequest]
    ) -> models.ProfitSharingResponse:
        """请求单次分账.

        POST /secapi/pay/profitsharing。需要商户双向证书。

        Args:
            **fields: ProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.profitSharing", fields, models.ProfitSharingResponse
        )

    async def multi_profit_sharing(
        self, **fields: Unpack[models.MultiProfitSharingRequest]
    ) -> models.MultiProfitSharingResponse:
        """请求多次分账.

        POST /secapi/pay/multiprofitsharing。需要商户双向证书。

        Args:
            **fields: MultiProfitSharingRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.multiProfitSharing", fields, models.MultiProfitSharingResponse
        )

    async def profit_sharing_finish(
        self, **fields: Unpack[models.ProfitSharingFinishRequest]
    ) -> models.ProfitSharingFinishResponse:
        """完结分账.

        POST /secapi/pay/profitsharingfinish。需要商户双向证书。

        Args:
            **fields: ProfitSharingFinishRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.profitSharingFinish", fields, models.ProfitSharingFinishResponse
        )

    @overload
    async def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnByOrderIdRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    @overload
    async def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnByOutOrderNoRequest]
    ) -> models.ProfitSharingReturnResponse: ...
    async def profit_sharing_return(
        self, **fields: Unpack[models.ProfitSharingReturnRequest]
    ) -> models.ProfitSharingReturnResponse:
        """分账回退.

        POST /secapi/pay/profitsharingreturn。需要商户双向证书。

        Args:
            **fields: ProfitSharingReturnRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "secapi.pay.profitSharingReturn", fields, models.ProfitSharingReturnResponse
        )


class AsyncToolsAPI(AsyncResource):
    """微信支付 V2 AsyncToolsAPI."""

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
        return await self._session._invoke(
            "tools.authCodeToOpenId", fields, models.AuthCodeToOpenIdResponse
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
        return await self._session._invoke(
            "tools.shortUrl", fields, models.ShortUrlResponse
        )


class AsyncPayitilAPI(AsyncResource):
    """微信支付 V2 AsyncPayitilAPI."""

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
        return await self._session._invoke(
            "payitil.report", fields, models.ReportResponse
        )


class AsyncMmpaymkttransfersAPI(AsyncResource):
    """微信支付 V2 AsyncMmpaymkttransfersAPI."""

    @cached_property
    def promotion(self) -> "AsyncMmpaymkttransfersPromotionAPI":
        """返回绑定到当前客户端的 promotion 资源."""
        return AsyncMmpaymkttransfersPromotionAPI(self._session)

    async def send_red_pack(
        self, **fields: Unpack[models.SendRedPackRequest]
    ) -> models.SendRedPackResponse:
        """发放普通红包.

        POST /mmpaymkttransfers/sendredpack。需要商户双向证书。

        Args:
            **fields: SendRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.sendRedPack", fields, models.SendRedPackResponse
        )

    async def get_hb_info(
        self, **fields: Unpack[models.GetHbInfoRequest]
    ) -> models.GetHbInfoResponse:
        """查询红包记录.

        POST /mmpaymkttransfers/gethbinfo。需要商户双向证书。

        Args:
            **fields: GetHbInfoRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.getHbInfo", fields, models.GetHbInfoResponse
        )

    async def send_work_wx_red_pack(
        self, **fields: Unpack[models.SendWorkWxRedPackRequest]
    ) -> models.SendWorkWxRedPackResponse:
        """发放企业红包.

        POST /mmpaymkttransfers/sendworkwxredpack。需要商户双向证书。

        Args:
            **fields: SendWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.sendWorkWxRedPack",
            fields,
            models.SendWorkWxRedPackResponse,
        )

    async def query_work_wx_red_pack(
        self, **fields: Unpack[models.QueryWorkWxRedPackRequest]
    ) -> models.QueryWorkWxRedPackResponse:
        """查询企业红包.

        POST /mmpaymkttransfers/queryworkwxredpack。需要商户双向证书。

        Args:
            **fields: QueryWorkWxRedPackRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.queryWorkWxRedPack",
            fields,
            models.QueryWorkWxRedPackResponse,
        )

    async def send_mini_program_hb(
        self, **fields: Unpack[models.SendMiniProgramHbRequest]
    ) -> models.SendMiniProgramHbResponse:
        """发放小程序红包（存量商户）.

        POST /mmpaymkttransfers/sendminiprogramhb。需要商户双向证书。

        Args:
            **fields: SendMiniProgramHbRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.sendMiniProgramHb",
            fields,
            models.SendMiniProgramHbResponse,
        )


class AsyncMmpaymkttransfersPromotionAPI(AsyncResource):
    """微信支付 V2 AsyncMmpaymkttransfersPromotionAPI."""

    async def pay_ww_sp_trans2_pocket(
        self, **fields: Unpack[models.PayWwSpTrans2PocketRequest]
    ) -> models.PayWwSpTrans2PocketResponse:
        """向员工付款.

        POST /mmpaymkttransfers/promotion/paywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: PayWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.promotion.payWwSpTrans2Pocket",
            fields,
            models.PayWwSpTrans2PocketResponse,
        )

    async def query_ww_sp_trans2_pocket(
        self, **fields: Unpack[models.QueryWwSpTrans2PocketRequest]
    ) -> models.QueryWwSpTrans2PocketResponse:
        """查询员工付款.

        POST /mmpaymkttransfers/promotion/querywwsptrans2pocket。需要商户双向证书。

        Args:
            **fields: QueryWwSpTrans2PocketRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaymkttransfers.promotion.queryWwSpTrans2Pocket",
            fields,
            models.QueryWwSpTrans2PocketResponse,
        )


class AsyncCgiBinAPI(AsyncResource):
    """微信支付 V2 AsyncCgiBinAPI."""

    @cached_property
    def mch(self) -> "AsyncCgiBinMchAPI":
        """返回绑定到当前客户端的 mch 资源."""
        return AsyncCgiBinMchAPI(self._session)


class AsyncCgiBinMchAPI(AsyncResource):
    """微信支付 V2 AsyncCgiBinMchAPI."""

    @cached_property
    def customs(self) -> "AsyncCgiBinMchCustomsAPI":
        """返回绑定到当前客户端的 customs 资源."""
        return AsyncCgiBinMchCustomsAPI(self._session)

    @cached_property
    def new_customs(self) -> "AsyncCgiBinMchNewCustomsAPI":
        """返回绑定到当前客户端的 new_customs 资源."""
        return AsyncCgiBinMchNewCustomsAPI(self._session)


class AsyncCgiBinMchCustomsAPI(AsyncResource):
    """微信支付 V2 AsyncCgiBinMchCustomsAPI."""

    async def custom_declare_order(
        self, **fields: Unpack[models.CustomDeclareOrderRequest]
    ) -> models.CustomDeclareOrderResponse:
        """提交报关.

        POST /cgi-bin/mch/customs/customdeclareorder。

        Args:
            **fields: CustomDeclareOrderRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "cgiBin.mch.customs.customDeclareOrder",
            fields,
            models.CustomDeclareOrderResponse,
        )

    @overload
    async def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryByOutTradeNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryByTransactionIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderNoRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    @overload
    async def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryBySubOrderIdRequest]
    ) -> models.CustomDeclareQueryResponse: ...
    async def custom_declare_query(
        self, **fields: Unpack[models.CustomDeclareQueryRequest]
    ) -> models.CustomDeclareQueryResponse:
        """查询报关.

        POST /cgi-bin/mch/customs/customdeclarequery。

        Args:
            **fields: CustomDeclareQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "cgiBin.mch.customs.customDeclareQuery",
            fields,
            models.CustomDeclareQueryResponse,
        )


class AsyncCgiBinMchNewCustomsAPI(AsyncResource):
    """微信支付 V2 AsyncCgiBinMchNewCustomsAPI."""

    @overload
    async def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByOutTradeNoRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    @overload
    async def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareByTransactionIdRequest]
    ) -> models.CustomDeclareRedeclareResponse: ...
    async def custom_declare_redeclare(
        self, **fields: Unpack[models.CustomDeclareRedeclareRequest]
    ) -> models.CustomDeclareRedeclareResponse:
        """重新报关.

        POST /cgi-bin/mch/newcustoms/customdeclareredeclare。

        Args:
            **fields: CustomDeclareRedeclareRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "cgiBin.mch.newCustoms.customDeclareRedeclare",
            fields,
            models.CustomDeclareRedeclareResponse,
        )


class AsyncFaceAPI(AsyncResource):
    """微信支付 V2 AsyncFaceAPI."""

    async def get_wx_pay_face_auth_info(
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
        return await self._session._invoke(
            "face.getWxPayFaceAuthInfo", fields, models.GetWxPayFaceAuthInfoResponse
        )


class AsyncPapayAPI(AsyncResource):
    """微信支付 V2 AsyncPapayAPI."""

    async def pre_entrust_web(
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
        return await self._session._invoke(
            "papay.preEntrustWeb", fields, models.PreEntrustWebResponse
        )

    async def h5_entrust_web(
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
        return await self._session._invoke(
            "papay.h5EntrustWeb", fields, models.H5EntrustWebResponse
        )

    @overload
    async def delete_contract(
        self, **fields: Unpack[models.DeleteContractByContractIdRequest]
    ) -> models.DeleteContractResponse: ...
    @overload
    async def delete_contract(
        self, **fields: Unpack[models.DeleteContractByPlanIdAndContractCodeRequest]
    ) -> models.DeleteContractResponse: ...
    async def delete_contract(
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
        return await self._session._invoke(
            "papay.deleteContract", fields, models.DeleteContractResponse
        )

    @overload
    async def query_contract(
        self, **fields: Unpack[models.QueryContractByContractIdRequest]
    ) -> models.QueryContractResponse: ...
    @overload
    async def query_contract(
        self, **fields: Unpack[models.QueryContractByPlanIdAndContractCodeRequest]
    ) -> models.QueryContractResponse: ...
    async def query_contract(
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
        return await self._session._invoke(
            "papay.queryContract", fields, models.QueryContractResponse
        )


class AsyncRiskAPI(AsyncResource):
    """微信支付 V2 AsyncRiskAPI."""

    async def get_public_key(self) -> models.GetPublicKeyResponse:
        """获取银行卡付款 RSA 公钥.

        POST /risk/getpublickey。需要商户双向证书。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "risk.getPublicKey", {}, models.GetPublicKeyResponse
        )


class AsyncMmpaysptransAPI(AsyncResource):
    """微信支付 V2 AsyncMmpaysptransAPI."""

    async def pay_bank(
        self, **fields: Unpack[models.PayBankRequest]
    ) -> models.PayBankResponse:
        """付款到银行卡.

        POST /mmpaysptrans/pay_bank。需要商户双向证书。

        Args:
            **fields: PayBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaysptrans.payBank", fields, models.PayBankResponse
        )

    async def query_bank(
        self, **fields: Unpack[models.QueryBankRequest]
    ) -> models.QueryBankResponse:
        """查询付款到银行卡结果.

        POST /mmpaysptrans/query_bank。需要商户双向证书。

        Args:
            **fields: QueryBankRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "mmpaysptrans.queryBank", fields, models.QueryBankResponse
        )


class SandboxClient(SandboxSession):
    """微信支付 V2 SandboxClient."""

    @cached_property
    def pay(self) -> "SandboxPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return SandboxPayAPI(self)

    @cached_property
    def secapi(self) -> "SandboxSecapiAPI":
        """返回绑定到当前客户端的 secapi 资源."""
        return SandboxSecapiAPI(self)

    def get_sign_key(self) -> None:
        """仿真获取签名密钥.

        POST /xdc/apiv2getsignkey/sign/getsignkey。

        Returns:
            密钥保存在当前仿真客户端，返回 None。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._invoke("xdc.apiV2GetSignKey.sign.getSignKey", {}, None)


class SandboxPayAPI(Resource):
    """微信支付 V2 SandboxPayAPI."""

    def micro_pay(
        self, **fields: Unpack[models.SandboxMicroPayRequest]
    ) -> models.SandboxMicroPayResponse:
        """仿真付款码支付.

        POST /xdc/apiv2sandbox/pay/micropay。

        Args:
            **fields: SandboxMicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "xdc.apiV2Sandbox.pay.microPay", fields, models.SandboxMicroPayResponse
        )

    @overload
    def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryByOutTradeNoRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    @overload
    def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryByTransactionIdRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryRequest]
    ) -> models.SandboxOrderQueryResponse:
        """仿真查询订单.

        POST /xdc/apiv2sandbox/pay/orderquery。

        Args:
            **fields: SandboxOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "xdc.apiV2Sandbox.pay.orderQuery", fields, models.SandboxOrderQueryResponse
        )


class SandboxSecapiAPI(Resource):
    """微信支付 V2 SandboxSecapiAPI."""

    @cached_property
    def pay(self) -> "SandboxSecapiPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return SandboxSecapiPayAPI(self._session)


class SandboxSecapiPayAPI(Resource):
    """微信支付 V2 SandboxSecapiPayAPI."""

    @overload
    def reverse(
        self, **fields: Unpack[models.SandboxReverseByOutTradeNoRequest]
    ) -> models.SandboxReverseResponse: ...
    @overload
    def reverse(
        self, **fields: Unpack[models.SandboxReverseByTransactionIdRequest]
    ) -> models.SandboxReverseResponse: ...
    def reverse(
        self, **fields: Unpack[models.SandboxReverseRequest]
    ) -> models.SandboxReverseResponse:
        """仿真撤销付款码订单.

        POST /xdc/apiv2sandbox/secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: SandboxReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return self._session._invoke(
            "xdc.apiV2Sandbox.secapi.pay.reverse", fields, models.SandboxReverseResponse
        )


class AsyncSandboxClient(AsyncSandboxSession):
    """微信支付 V2 AsyncSandboxClient."""

    @cached_property
    def pay(self) -> "AsyncSandboxPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return AsyncSandboxPayAPI(self)

    @cached_property
    def secapi(self) -> "AsyncSandboxSecapiAPI":
        """返回绑定到当前客户端的 secapi 资源."""
        return AsyncSandboxSecapiAPI(self)

    async def get_sign_key(self) -> None:
        """仿真获取签名密钥.

        POST /xdc/apiv2getsignkey/sign/getsignkey。

        Returns:
            密钥保存在当前仿真客户端，返回 None。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._invoke("xdc.apiV2GetSignKey.sign.getSignKey", {}, None)


class AsyncSandboxPayAPI(AsyncResource):
    """微信支付 V2 AsyncSandboxPayAPI."""

    async def micro_pay(
        self, **fields: Unpack[models.SandboxMicroPayRequest]
    ) -> models.SandboxMicroPayResponse:
        """仿真付款码支付.

        POST /xdc/apiv2sandbox/pay/micropay。

        Args:
            **fields: SandboxMicroPayRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "xdc.apiV2Sandbox.pay.microPay", fields, models.SandboxMicroPayResponse
        )

    @overload
    async def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryByOutTradeNoRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    @overload
    async def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryByTransactionIdRequest]
    ) -> models.SandboxOrderQueryResponse: ...
    async def order_query(
        self, **fields: Unpack[models.SandboxOrderQueryRequest]
    ) -> models.SandboxOrderQueryResponse:
        """仿真查询订单.

        POST /xdc/apiv2sandbox/pay/orderquery。

        Args:
            **fields: SandboxOrderQueryRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "xdc.apiV2Sandbox.pay.orderQuery", fields, models.SandboxOrderQueryResponse
        )


class AsyncSandboxSecapiAPI(AsyncResource):
    """微信支付 V2 AsyncSandboxSecapiAPI."""

    @cached_property
    def pay(self) -> "AsyncSandboxSecapiPayAPI":
        """返回绑定到当前客户端的 pay 资源."""
        return AsyncSandboxSecapiPayAPI(self._session)


class AsyncSandboxSecapiPayAPI(AsyncResource):
    """微信支付 V2 AsyncSandboxSecapiPayAPI."""

    @overload
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseByOutTradeNoRequest]
    ) -> models.SandboxReverseResponse: ...
    @overload
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseByTransactionIdRequest]
    ) -> models.SandboxReverseResponse: ...
    async def reverse(
        self, **fields: Unpack[models.SandboxReverseRequest]
    ) -> models.SandboxReverseResponse:
        """仿真撤销付款码订单.

        POST /xdc/apiv2sandbox/secapi/pay/reverse。需要商户双向证书。

        Args:
            **fields: SandboxReverseRequest 的关键字参数。

        Returns:
            经协议校验的响应，需另核对业务状态。

        Raises:
            WeChatPayError: 参数、网络、验签或业务响应异常。
        """
        return await self._session._invoke(
            "xdc.apiV2Sandbox.secapi.pay.reverse", fields, models.SandboxReverseResponse
        )
