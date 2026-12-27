"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from typing import Any, ClassVar, Literal, Union

from typing_extensions import NotRequired, TypedDict

from ._protocol import Result


class UnifiedOrderRequest(TypedDict):
    """统一下单的请求字段，金额单位为分."""

    body: str
    version: NotRequired[Literal["1.0"]]
    out_trade_no: str
    total_fee: int
    spbill_create_ip: str
    fee_type: NotRequired[Literal["CNY"]]
    device_info: NotRequired[str]
    detail: NotRequired[Union[str, dict[str, Any], list[dict[str, Any]]]]
    attach: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    goods_tag: NotRequired[str]
    receipt: NotRequired[Literal["Y", "N"]]
    profit_sharing: NotRequired[Literal["Y", "N"]]
    scene_info: NotRequired[Union[str, dict[str, Any]]]
    trade_type: Literal["JSAPI", "NATIVE", "APP", "MWEB"]
    notify_url: str
    product_id: NotRequired[str]
    openid: NotRequired[str]
    limit_pay: NotRequired[Literal["no_credit"]]


class UnifiedOrderResponse(Result):
    """统一下单的响应，保留 XML 字段原文."""

    return_code: str
    trade_type: str
    prepay_id: str
    sign: str
    result_code: str


class OrderQueryRequest(TypedDict):
    """查询订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    version: NotRequired[Literal["1.0"]]


class OrderQueryByOutTradeNoRequest(TypedDict):
    """查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    out_trade_no: str


class OrderQueryByTransactionIdRequest(TypedDict):
    """查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    transaction_id: str


class OrderQueryResponse(Result):
    """查询订单的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_state: str
    sign: str
    result_code: str


class CloseOrderRequest(TypedDict):
    """关闭订单的请求字段."""

    out_trade_no: str


class CloseOrderResponse(Result):
    """关闭订单的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    result_code: str


class MicroPayRequest(TypedDict):
    """付款码支付的请求字段，金额单位为分."""

    body: str
    version: NotRequired[Literal["1.0"]]
    out_trade_no: str
    total_fee: int
    spbill_create_ip: str
    fee_type: NotRequired[Literal["CNY"]]
    device_info: NotRequired[str]
    detail: NotRequired[Union[str, dict[str, Any], list[dict[str, Any]]]]
    attach: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    goods_tag: NotRequired[str]
    receipt: NotRequired[Literal["Y", "N"]]
    profit_sharing: NotRequired[Literal["Y", "N"]]
    scene_info: NotRequired[Union[str, dict[str, Any]]]
    auth_code: str


class MicroPayResponse(Result):
    """付款码支付的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    transaction_id: str
    total_fee: str
    openid: str
    cash_fee: str
    trade_type: str
    sign: str
    result_code: str


class ReverseRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]


class ReverseByOutTradeNoRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    out_trade_no: str


class ReverseByTransactionIdRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    transaction_id: str


class ReverseResponse(Result):
    """撤销付款码订单的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    result_code: str


class RefundRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]


class RefundByOutTradeNoRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    out_trade_no: str


class RefundByTransactionIdRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    transaction_id: str


class RefundResponse(Result):
    """申请退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    out_refund_no: str
    refund_id: str
    refund_fee: str
    total_fee: str
    sign: str
    result_code: str


class RefundQueryRequest(TypedDict):
    """查询退款的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: NotRequired[str]
    refund_id: NotRequired[str]
    offset: NotRequired[int]


class RefundQueryByOutTradeNoRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    out_trade_no: str


class RefundQueryByTransactionIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    transaction_id: str


class RefundQueryByOutRefundNoRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    out_refund_no: str


class RefundQueryByRefundIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    refund_id: str


class RefundQueryByTransactionIdAndRefundIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    transaction_id: str
    refund_id: str


class RefundQueryResponse(Result):
    """查询退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    refund_count: str
    total_fee: str
    sign: str
    result_code: str


class DownloadBillRequest(TypedDict):
    """下载交易账单的请求字段."""

    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]
    bill_type: NotRequired[Literal["ALL", "SUCCESS", "REFUND", "RECHARGE_REFUND"]]


class DownloadFundFlowRequest(TypedDict):
    """下载资金账单的请求字段."""

    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]
    account_type: Literal["Basic", "Operation", "Fees"]


class AuthCodeToOpenIdRequest(TypedDict):
    """付款码换取 OpenID的请求字段."""

    auth_code: str


class AuthCodeToOpenIdResponse(Result):
    """付款码换取 OpenID的响应，保留 XML 字段原文."""

    return_code: str
    openid: str
    sign: str
    result_code: str


class ReportRequest(TypedDict):
    """交易保障上报的请求字段."""

    interface_url: str
    user_ip: str
    device_info: NotRequired[str]
    execute_time_: NotRequired[int]
    return_msg: NotRequired[str]
    return_code: NotRequired[Literal["SUCCESS", "FAIL"]]
    result_code: NotRequired[Literal["SUCCESS", "FAIL"]]
    err_code: NotRequired[str]
    err_code_des: NotRequired[str]
    out_trade_no: NotRequired[str]
    time: NotRequired[str]
    trades: NotRequired[list[dict[str, Any]]]


class ReportResponse(Result):
    """交易保障上报的响应，保留 XML 字段原文."""

    return_code: str
    result_code: str


class SendRedPackRequest(TypedDict):
    """发放普通红包的请求字段，金额单位为分."""

    mch_billno: str
    re_openid: str
    total_amount: int
    wishing: str
    act_name: str
    remark: str
    scene_id: NotRequired[
        Literal[
            "PRODUCT_1",
            "PRODUCT_2",
            "PRODUCT_3",
            "PRODUCT_4",
            "PRODUCT_5",
            "PRODUCT_6",
            "PRODUCT_7",
            "PRODUCT_8",
        ]
    ]
    total_num: Literal[1]
    send_name: str
    client_ip: str
    risk_info: NotRequired[str]


class SendRedPackResponse(Result):
    """发放普通红包的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    wxappid: str
    mch_billno: str
    re_openid: str
    total_amount: str
    send_listid: str
    result_code: str


class GetHbInfoRequest(TypedDict):
    """查询红包记录的请求字段."""

    mch_billno: str
    bill_type: NotRequired[Literal["MCHT"]]


class GetHbInfoResponse(Result):
    """查询红包记录的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    mch_billno: str
    detail_id: str
    status: str
    total_amount: str
    result_code: str


class SendWorkWxRedPackRequest(TypedDict):
    """发放企业红包的请求字段，金额单位为分."""

    mch_billno: str
    re_openid: str
    total_amount: int
    wishing: str
    act_name: str
    remark: str
    scene_id: NotRequired[str]
    sender_name: NotRequired[str]
    agentid: NotRequired[int]


class SendWorkWxRedPackResponse(Result):
    """发放企业红包的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    wxappid: str
    mch_billno: str
    re_openid: str
    total_amount: str
    sign: str
    result_code: str


class QueryWorkWxRedPackRequest(TypedDict):
    """查询企业红包的请求字段."""

    mch_billno: str


class QueryWorkWxRedPackResponse(Result):
    """查询企业红包的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    mch_billno: str
    detail_id: str
    status: str
    sign: str
    result_code: str


class PayWwSpTrans2PocketRequest(TypedDict):
    """向员工付款的请求字段，金额单位为分."""

    partner_trade_no: str
    openid: str
    amount: int
    desc: str
    check_name: Literal["FORCE_CHECK", "NO_CHECK"]
    spbill_create_ip: str
    ww_msg_type: Literal["NORMAL_MSG", "APPROVAL_MSG"]
    act_name: str
    re_user_name: NotRequired[str]
    approval_number: NotRequired[str]
    approval_type: NotRequired[Literal[1]]


class PayWwSpTrans2PocketResponse(Result):
    """向员工付款的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    appid: str
    partner_trade_no: str
    payment_no: str
    payment_time: str
    result_code: str


class QueryWwSpTrans2PocketRequest(TypedDict):
    """查询员工付款的请求字段."""

    partner_trade_no: str


class QueryWwSpTrans2PocketResponse(Result):
    """查询员工付款的响应，保留 XML 字段原文."""

    return_code: str
    partner_trade_no: str
    detail_id: str
    status: str
    result_code: str


class CustomDeclareOrderRequest(TypedDict):
    """提交报关的请求字段."""

    transaction_id: str
    out_trade_no: str
    customs: str
    mch_customs_no: NotRequired[str]
    duty: NotRequired[int]
    action_type: NotRequired[Literal["ADD", "MODIFY"]]
    sub_order_no: NotRequired[str]
    fee_type: NotRequired[Literal["CNY"]]
    order_fee: NotRequired[int]
    transport_fee: NotRequired[int]
    product_fee: NotRequired[int]
    cert_type: NotRequired[Literal["IDCARD"]]
    cert_id: NotRequired[str]
    name: NotRequired[str]


class CustomDeclareOrderResponse(Result):
    """提交报关的响应，保留 XML 字段原文."""

    return_code: str
    state: str
    transaction_id: str
    out_trade_no: str
    sign: str
    result_code: str


class CustomDeclareQueryRequest(TypedDict):
    """查询报关的请求字段."""

    customs: str
    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_order_no: NotRequired[str]
    sub_order_id: NotRequired[str]


class CustomDeclareQueryByOutTradeNoRequest(TypedDict):
    """查询报关的请求字段."""

    customs: str
    out_trade_no: str


class CustomDeclareQueryByTransactionIdRequest(TypedDict):
    """查询报关的请求字段."""

    customs: str
    transaction_id: str


class CustomDeclareQueryBySubOrderNoRequest(TypedDict):
    """查询报关的请求字段."""

    customs: str
    sub_order_no: str


class CustomDeclareQueryBySubOrderIdRequest(TypedDict):
    """查询报关的请求字段."""

    customs: str
    sub_order_id: str


class CustomDeclareQueryResponse(Result):
    """查询报关的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    count: str
    verify_department: str
    verify_department_trade_id: str
    sign: str
    result_code: str


class CustomDeclareRedeclareRequest(TypedDict):
    """重新报关的请求字段."""

    customs: str
    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_order_no: NotRequired[str]
    sub_order_id: NotRequired[str]
    mch_customs_no: NotRequired[str]


class CustomDeclareRedeclareByOutTradeNoRequest(TypedDict):
    """重新报关的请求字段."""

    customs: str
    sub_order_no: NotRequired[str]
    sub_order_id: NotRequired[str]
    mch_customs_no: NotRequired[str]
    out_trade_no: str


class CustomDeclareRedeclareByTransactionIdRequest(TypedDict):
    """重新报关的请求字段."""

    customs: str
    sub_order_no: NotRequired[str]
    sub_order_id: NotRequired[str]
    mch_customs_no: NotRequired[str]
    transaction_id: str


class CustomDeclareRedeclareResponse(Result):
    """重新报关的响应，保留 XML 字段原文."""

    return_code: str
    state: str
    transaction_id: str
    out_trade_no: str
    sign: str
    result_code: str


class GetWxPayFaceAuthInfoRequest(TypedDict):
    """获取刷脸终端调用凭证的请求字段."""

    store_id: str
    store_name: str
    device_id: str
    rawdata: str
    attach: NotRequired[Union[str, dict[str, Any]]]


class GetWxPayFaceAuthInfoResponse(Result):
    """获取刷脸终端调用凭证的响应，保留 XML 字段原文."""

    return_code: str
    authinfo: str
    appid: str
    nonce_str: str
    sign: str


class ShortUrlRequest(TypedDict):
    """转换 Native 短链接的请求字段."""

    long_url: str


class ShortUrlResponse(Result):
    """转换 Native 短链接的响应，保留 XML 字段原文."""

    return_code: str
    short_url: str
    sign: str
    result_code: str


class ProfitSharingRequest(TypedDict):
    """请求单次分账的请求字段，金额单位为分."""

    transaction_id: str
    out_order_no: str
    receivers: list[dict[str, Any]]


class ProfitSharingResponse(Result):
    """请求单次分账的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "merchant"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    result_code: str


class MultiProfitSharingRequest(TypedDict):
    """请求多次分账的请求字段，金额单位为分."""

    transaction_id: str
    out_order_no: str
    receivers: list[dict[str, Any]]


class MultiProfitSharingResponse(Result):
    """请求多次分账的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "merchant"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    result_code: str


class ProfitSharingQueryRequest(TypedDict):
    """查询分账结果的请求字段."""

    transaction_id: str
    out_order_no: str


class ProfitSharingQueryResponse(Result):
    """查询分账结果的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "query"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    result_code: str


class ProfitSharingAddReceiverRequest(TypedDict):
    """添加分账接收方的请求字段."""

    receiver: dict[str, Any]


class ProfitSharingAddReceiverResponse(Result):
    """添加分账接收方的响应，保留 XML 字段原文."""

    return_code: str
    receiver: str
    sign: str
    result_code: str


class ProfitSharingRemoveReceiverRequest(TypedDict):
    """删除分账接收方的请求字段."""

    receiver: dict[str, Any]


class ProfitSharingRemoveReceiverResponse(Result):
    """删除分账接收方的响应，保留 XML 字段原文."""

    return_code: str
    receiver: str
    sign: str
    result_code: str


class ProfitSharingFinishRequest(TypedDict):
    """完结分账的请求字段."""

    transaction_id: str
    out_order_no: str
    description: str


class ProfitSharingFinishResponse(Result):
    """完结分账的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    sign: str
    result_code: str


class ProfitSharingOrderAmountQueryRequest(TypedDict):
    """查询订单待分账金额的请求字段."""

    transaction_id: str


class ProfitSharingOrderAmountQueryResponse(Result):
    """查询订单待分账金额的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    unsplit_amount: str
    sign: str


class ProfitSharingReturnRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str


class ProfitSharingReturnByOrderIdRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str
    order_id: str


class ProfitSharingReturnByOutOrderNoRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str
    out_order_no: str


class ProfitSharingReturnResponse(Result):
    """分账回退的响应，保留 XML 字段原文."""

    return_code: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_account_type: str
    return_account: str
    return_amount: str
    description: str
    result: str
    sign: str


class ProfitSharingReturnQueryRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str


class ProfitSharingReturnQueryByOrderIdRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    out_return_no: str
    order_id: str


class ProfitSharingReturnQueryByOutOrderNoRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    out_return_no: str
    out_order_no: str


class ProfitSharingReturnQueryResponse(Result):
    """查询分账回退结果的响应，保留 XML 字段原文."""

    return_code: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_account_type: str
    return_account: str
    return_amount: str
    description: str
    result: str
    sign: str


class PreEntrustWebRequest(TypedDict):
    """APP 纯签约预签约的请求字段."""

    plan_id: str
    contract_code: str
    request_serial: Union[int, str]
    contract_display_account: str
    notify_url: str
    return_app: NotRequired[Literal["Y"]]


class PreEntrustWebResponse(Result):
    """APP 纯签约预签约的响应，保留 XML 字段原文."""

    return_code: str
    pre_entrustweb_id: str
    sign: str
    result_code: str


class H5EntrustWebRequest(TypedDict):
    """H5 纯签约的请求字段."""

    plan_id: str
    contract_code: str
    request_serial: Union[int, str]
    contract_display_account: str
    notify_url: str
    clientip: str
    return_appid: NotRequired[str]


class H5EntrustWebResponse(Result):
    """H5 纯签约的响应，保留 XML 字段原文."""

    return_code: str
    redirect_url: str
    result_code: str


class ContractOrderRequest(TypedDict):
    """支付中签约的请求字段，金额单位为分."""

    body: str
    out_trade_no: str
    total_fee: int
    notify_url: str
    detail: NotRequired[str]
    attach: NotRequired[str]
    goods_tag: NotRequired[str]
    plan_id: int
    contract_code: str
    request_serial: Union[int, str]
    contract_display_account: str
    contract_notify_url: str
    trade_type: Literal["JSAPI", "NATIVE", "APP", "MWEB"]
    spbill_create_ip: str
    device_info: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    product_id: NotRequired[str]
    openid: NotRequired[str]


class ContractOrderResponse(Result):
    """支付中签约的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_type: str
    prepay_id: str
    contract_result_code: str
    sign: str
    result_code: str


class PapPayApplyRequest(TypedDict):
    """申请扣款的请求字段，金额单位为分."""

    body: str
    out_trade_no: str
    total_fee: int
    notify_url: str
    detail: NotRequired[str]
    attach: NotRequired[str]
    goods_tag: NotRequired[str]
    contract_id: str
    trade_type: NotRequired[Literal["PAP"]]
    fee_type: NotRequired[Literal["CNY"]]
    spbill_create_ip: NotRequired[str]


class PapPayApplyResponse(Result):
    """申请扣款的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    result_code: str


class PapayOrderQueryRequest(TypedDict):
    """查询代扣订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]


class PapayOrderQueryByOutTradeNoRequest(TypedDict):
    """查询代扣订单的请求字段."""

    out_trade_no: str


class PapayOrderQueryByTransactionIdRequest(TypedDict):
    """查询代扣订单的请求字段."""

    transaction_id: str


class PapayOrderQueryResponse(Result):
    """查询代扣订单的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_state: str
    sign: str
    result_code: str


class PapayRefundRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]


class PapayRefundByOutTradeNoRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    out_trade_no: str


class PapayRefundByTransactionIdRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    transaction_id: str


class PapayRefundResponse(Result):
    """申请代扣退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    out_refund_no: str
    refund_id: str
    refund_fee: str
    total_fee: str
    cash_fee: str
    sign: str
    result_code: str


class PapayRefundQueryRequest(TypedDict):
    """查询代扣退款的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: NotRequired[str]
    refund_id: NotRequired[str]
    offset: NotRequired[int]


class PapayRefundQueryByOutTradeNoRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    out_trade_no: str


class PapayRefundQueryByTransactionIdRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    transaction_id: str


class PapayRefundQueryByOutRefundNoRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    out_refund_no: str


class PapayRefundQueryByRefundIdRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    refund_id: str


class PapayRefundQueryResponse(Result):
    """查询代扣退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    refund_count: str
    total_fee: str
    cash_fee: str
    sign: str
    result_code: str


class DeleteContractRequest(TypedDict):
    """申请解约的请求字段."""

    contract_id: NotRequired[str]
    plan_id: NotRequired[str]
    contract_code: NotRequired[str]
    contract_termination_remark: str


class DeleteContractByContractIdRequest(TypedDict):
    """申请解约的请求字段."""

    contract_termination_remark: str
    contract_id: str


class DeleteContractByPlanIdAndContractCodeRequest(TypedDict):
    """申请解约的请求字段."""

    contract_termination_remark: str
    plan_id: str
    contract_code: str


class DeleteContractResponse(Result):
    """申请解约的响应，保留 XML 字段原文."""

    return_code: str
    contract_id: str
    plan_id: str
    contract_code: str
    sign: str
    result_code: str


class QueryContractRequest(TypedDict):
    """查询签约关系的请求字段."""

    contract_id: NotRequired[str]
    plan_id: NotRequired[str]
    contract_code: NotRequired[str]


class QueryContractByContractIdRequest(TypedDict):
    """查询签约关系的请求字段."""

    contract_id: str


class QueryContractByPlanIdAndContractCodeRequest(TypedDict):
    """查询签约关系的请求字段."""

    plan_id: str
    contract_code: str


class QueryContractResponse(Result):
    """查询签约关系的响应，保留 XML 字段原文."""

    return_code: str
    contract_id: str
    plan_id: str
    contract_code: str
    request_serial: str
    contract_display_account: str
    contract_state: str
    contract_signed_time: str
    contract_expired_time: str
    openid: str
    sign: str
    result_code: str


class SendMiniProgramHbRequest(TypedDict):
    """发放小程序红包（存量商户）的请求字段，金额单位为分."""

    mch_billno: str
    re_openid: str
    total_amount: int
    wishing: str
    act_name: str
    remark: str
    scene_id: NotRequired[
        Literal[
            "PRODUCT_1",
            "PRODUCT_2",
            "PRODUCT_3",
            "PRODUCT_4",
            "PRODUCT_5",
            "PRODUCT_6",
            "PRODUCT_7",
            "PRODUCT_8",
        ]
    ]
    send_name: str


class SendMiniProgramHbResponse(Result):
    """发放小程序红包（存量商户）的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    wxappid: str
    mch_billno: str
    re_openid: str
    total_amount: str
    send_listid: str
    package: str
    result_code: str


class GetPublicKeyResponse(Result):
    """获取银行卡付款 RSA 公钥的响应，保留 XML 字段原文."""

    return_code: str
    return_msg: str
    mch_id: str
    pub_key: str
    result_code: str


class PayBankRequest(TypedDict):
    """付款到银行卡的请求字段，金额单位为分."""

    partner_trade_no: str
    bank_code: Literal[
        "1002",
        "1005",
        "1003",
        "1026",
        "1020",
        "1001",
        "1066",
        "1006",
        "1010",
        "1021",
        "1004",
        "1009",
        "1022",
        "1027",
        "1025",
        "1056",
        "4836",
        "1024",
        "1054",
        "4755",
        "4216",
        "4051",
        "4753",
        "4761",
        "4036",
        "4752",
        "4756",
        "4767",
        "4115",
        "4150",
        "4156",
        "4166",
        "4157",
        "4153",
        "4113",
        "4108",
        "4076",
        "4052",
        "4764",
        "4217",
        "4072",
        "4769",
        "4778",
        "4766",
        "4758",
        "4763",
    ]
    bank_no: str
    true_name: str
    amount: int
    desc: NotRequired[str]
    public_key: GetPublicKeyResponse


class PayBankResponse(Result):
    """付款到银行卡的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    partner_trade_no: str
    amount: str
    nonce_str: str
    payment_no: str
    cmms_amt: str
    result_code: str


class QueryBankRequest(TypedDict):
    """查询付款到银行卡结果的请求字段."""

    partner_trade_no: str


class QueryBankResponse(Result):
    """查询付款到银行卡结果的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    partner_trade_no: str
    payment_no: str
    bank_no_md5: str
    true_name_md5: str
    amount: str
    status: str
    cmms_amt: str
    create_time: str
    result_code: str


class PartnerUnifiedOrderRequest(TypedDict):
    """统一下单的请求字段，金额单位为分."""

    body: str
    version: NotRequired[Literal["1.0"]]
    out_trade_no: str
    total_fee: int
    spbill_create_ip: str
    fee_type: NotRequired[Literal["CNY"]]
    device_info: NotRequired[str]
    detail: NotRequired[Union[str, dict[str, Any], list[dict[str, Any]]]]
    attach: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    goods_tag: NotRequired[str]
    receipt: NotRequired[Literal["Y", "N"]]
    profit_sharing: NotRequired[Literal["Y", "N"]]
    scene_info: NotRequired[Union[str, dict[str, Any]]]
    trade_type: Literal["JSAPI", "NATIVE", "APP", "MWEB"]
    notify_url: str
    product_id: NotRequired[str]
    openid: NotRequired[str]
    limit_pay: NotRequired[Literal["no_credit"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    sub_openid: NotRequired[str]


class PartnerUnifiedOrderResponse(Result):
    """统一下单的响应，保留 XML 字段原文."""

    return_code: str
    trade_type: str
    prepay_id: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerOrderQueryRequest(TypedDict):
    """查询订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    version: NotRequired[Literal["1.0"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerOrderQueryByOutTradeNoRequest(TypedDict):
    """查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerOrderQueryByTransactionIdRequest(TypedDict):
    """查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerOrderQueryResponse(Result):
    """查询订单的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_state: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerCloseOrderRequest(TypedDict):
    """关闭订单的请求字段."""

    out_trade_no: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerCloseOrderResponse(Result):
    """关闭订单的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerMicroPayRequest(TypedDict):
    """付款码支付的请求字段，金额单位为分."""

    body: str
    version: NotRequired[Literal["1.0"]]
    out_trade_no: str
    total_fee: int
    spbill_create_ip: str
    fee_type: NotRequired[Literal["CNY"]]
    device_info: NotRequired[str]
    detail: NotRequired[Union[str, dict[str, Any], list[dict[str, Any]]]]
    attach: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    goods_tag: NotRequired[str]
    receipt: NotRequired[Literal["Y", "N"]]
    profit_sharing: NotRequired[Literal["Y", "N"]]
    scene_info: NotRequired[Union[str, dict[str, Any]]]
    auth_code: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerMicroPayResponse(Result):
    """付款码支付的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    transaction_id: str
    total_fee: str
    openid: str
    cash_fee: str
    trade_type: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerReverseRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerReverseByOutTradeNoRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerReverseByTransactionIdRequest(TypedDict):
    """撤销付款码订单的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerReverseResponse(Result):
    """撤销付款码订单的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerRefundRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerRefundByOutTradeNoRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerRefundByTransactionIdRequest(TypedDict):
    """申请退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerRefundResponse(Result):
    """申请退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    out_refund_no: str
    refund_id: str
    refund_fee: str
    total_fee: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerRefundQueryRequest(TypedDict):
    """查询退款的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: NotRequired[str]
    refund_id: NotRequired[str]
    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerRefundQueryByOutTradeNoRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerRefundQueryByTransactionIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerRefundQueryByOutRefundNoRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_refund_no: str


class PartnerRefundQueryByRefundIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    refund_id: str


class PartnerRefundQueryByTransactionIdAndRefundIdRequest(TypedDict):
    """查询退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str
    refund_id: str


class PartnerRefundQueryResponse(Result):
    """查询退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    refund_count: str
    total_fee: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerDownloadBillRequest(TypedDict):
    """下载交易账单的请求字段."""

    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]
    bill_type: NotRequired[Literal["ALL", "SUCCESS", "REFUND", "RECHARGE_REFUND"]]
    sub_mch_id: NotRequired[str]
    sub_appid: NotRequired[str]


class PartnerDownloadFundFlowRequest(TypedDict):
    """下载资金账单的请求字段."""

    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]
    account_type: Literal["Basic", "Operation", "Fees"]


class PartnerAuthCodeToOpenIdRequest(TypedDict):
    """付款码换取 OpenID的请求字段."""

    auth_code: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerAuthCodeToOpenIdResponse(Result):
    """付款码换取 OpenID的响应，保留 XML 字段原文."""

    return_code: str
    openid: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerReportRequest(TypedDict):
    """交易保障上报的请求字段."""

    interface_url: str
    device_info: NotRequired[str]
    execute_time_: NotRequired[int]
    return_msg: NotRequired[str]
    return_code: NotRequired[Literal["SUCCESS", "FAIL"]]
    result_code: NotRequired[Literal["SUCCESS", "FAIL"]]
    err_code: NotRequired[str]
    err_code_des: NotRequired[str]
    out_trade_no: NotRequired[str]
    time: NotRequired[str]
    trades: NotRequired[list[dict[str, Any]]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    user_ip: NotRequired[str]


class PartnerReportResponse(Result):
    """交易保障上报的响应，保留 XML 字段原文."""

    return_code: str
    result_code: str


class PartnerSendRedPackRequest(TypedDict):
    """发放普通红包的请求字段，金额单位为分."""

    mch_billno: str
    re_openid: str
    total_amount: int
    wishing: str
    act_name: str
    remark: str
    scene_id: NotRequired[
        Literal[
            "PRODUCT_1",
            "PRODUCT_2",
            "PRODUCT_3",
            "PRODUCT_4",
            "PRODUCT_5",
            "PRODUCT_6",
            "PRODUCT_7",
            "PRODUCT_8",
        ]
    ]
    total_num: Literal[1]
    send_name: str
    client_ip: str
    risk_info: NotRequired[str]
    sub_mch_id: str
    msgappid: str


class PartnerSendRedPackResponse(Result):
    """发放普通红包的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    wxappid: str
    mch_billno: str
    re_openid: str
    total_amount: str
    send_listid: str
    result_code: str


class PartnerGetHbInfoRequest(TypedDict):
    """查询红包记录的请求字段."""

    mch_billno: str
    bill_type: NotRequired[Literal["MCHT"]]


class PartnerGetHbInfoResponse(Result):
    """查询红包记录的响应，保留 XML 字段原文."""

    return_code: str
    mch_id: str
    mch_billno: str
    detail_id: str
    status: str
    total_amount: str
    result_code: str


class PartnerGetWxPayFaceAuthInfoRequest(TypedDict):
    """获取刷脸终端调用凭证的请求字段."""

    store_id: str
    store_name: str
    device_id: str
    rawdata: str
    attach: NotRequired[Union[str, dict[str, Any]]]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerGetWxPayFaceAuthInfoResponse(Result):
    """获取刷脸终端调用凭证的响应，保留 XML 字段原文."""

    return_code: str
    authinfo: str
    appid: str
    nonce_str: str
    sign: str
    sub_mch_id: str


class PartnerShortUrlRequest(TypedDict):
    """转换 Native 短链接的请求字段."""

    long_url: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerShortUrlResponse(Result):
    """转换 Native 短链接的响应，保留 XML 字段原文."""

    return_code: str
    short_url: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerProfitSharingRequest(TypedDict):
    """请求单次分账的请求字段，金额单位为分."""

    transaction_id: str
    out_order_no: str
    receivers: list[dict[str, Any]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    brand_mch_id: NotRequired[str]


class PartnerProfitSharingResponse(Result):
    """请求单次分账的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "partner"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerMultiProfitSharingRequest(TypedDict):
    """请求多次分账的请求字段，金额单位为分."""

    transaction_id: str
    out_order_no: str
    receivers: list[dict[str, Any]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    brand_mch_id: NotRequired[str]


class PartnerMultiProfitSharingResponse(Result):
    """请求多次分账的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "partner"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerProfitSharingQueryRequest(TypedDict):
    """查询分账结果的请求字段."""

    transaction_id: str
    out_order_no: str
    sub_mch_id: str


class PartnerProfitSharingQueryResponse(Result):
    """查询分账结果的响应，保留 XML 字段原文."""

    _sharing_format: ClassVar[str] = "query"
    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerProfitSharingAddReceiverRequest(TypedDict):
    """添加分账接收方的请求字段."""

    receiver: dict[str, Any]
    sub_mch_id: NotRequired[str]
    sub_appid: NotRequired[str]
    brand_mch_id: NotRequired[str]


class PartnerProfitSharingAddReceiverBySubMchIdRequest(TypedDict):
    """添加分账接收方的请求字段."""

    receiver: dict[str, Any]
    sub_appid: NotRequired[str]
    sub_mch_id: str


class PartnerProfitSharingAddReceiverByBrandMchIdRequest(TypedDict):
    """添加分账接收方的请求字段."""

    receiver: dict[str, Any]
    brand_mch_id: str


class PartnerProfitSharingAddReceiverResponse(Result):
    """添加分账接收方的响应，保留 XML 字段原文."""

    return_code: str
    receiver: str
    sign: str
    result_code: str


class PartnerProfitSharingRemoveReceiverRequest(TypedDict):
    """删除分账接收方的请求字段."""

    receiver: dict[str, Any]
    sub_mch_id: NotRequired[str]
    sub_appid: NotRequired[str]
    brand_mch_id: NotRequired[str]


class PartnerProfitSharingRemoveReceiverBySubMchIdRequest(TypedDict):
    """删除分账接收方的请求字段."""

    receiver: dict[str, Any]
    sub_appid: NotRequired[str]
    sub_mch_id: str


class PartnerProfitSharingRemoveReceiverByBrandMchIdRequest(TypedDict):
    """删除分账接收方的请求字段."""

    receiver: dict[str, Any]
    brand_mch_id: str


class PartnerProfitSharingRemoveReceiverResponse(Result):
    """删除分账接收方的响应，保留 XML 字段原文."""

    return_code: str
    receiver: str
    sign: str
    result_code: str


class PartnerProfitSharingFinishRequest(TypedDict):
    """完结分账的请求字段."""

    transaction_id: str
    out_order_no: str
    description: str
    sub_mch_id: str
    brand_mch_id: NotRequired[str]


class PartnerProfitSharingFinishResponse(Result):
    """完结分账的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_order_no: str
    order_id: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerProfitSharingOrderAmountQueryRequest(TypedDict):
    """查询订单待分账金额的请求字段."""

    transaction_id: str


class PartnerProfitSharingOrderAmountQueryResponse(Result):
    """查询订单待分账金额的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    unsplit_amount: str
    sign: str


class PartnerProfitSharingReturnRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerProfitSharingReturnByOrderIdRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str
    sub_mch_id: str
    sub_appid: NotRequired[str]
    order_id: str


class PartnerProfitSharingReturnByOutOrderNoRequest(TypedDict):
    """分账回退的请求字段，金额单位为分."""

    out_return_no: str
    return_account_type: Literal["MERCHANT_ID"]
    return_account: str
    return_amount: int
    description: str
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_order_no: str


class PartnerProfitSharingReturnResponse(Result):
    """分账回退的响应，保留 XML 字段原文."""

    return_code: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_account_type: str
    return_account: str
    return_amount: str
    description: str
    result: str
    sign: str
    sub_mch_id: str


class PartnerProfitSharingReturnQueryRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str
    sub_mch_id: str


class PartnerProfitSharingReturnQueryByOrderIdRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    out_return_no: str
    sub_mch_id: str
    order_id: str


class PartnerProfitSharingReturnQueryByOutOrderNoRequest(TypedDict):
    """查询分账回退结果的请求字段."""

    out_return_no: str
    sub_mch_id: str
    out_order_no: str


class PartnerProfitSharingReturnQueryResponse(Result):
    """查询分账回退结果的响应，保留 XML 字段原文."""

    return_code: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_account_type: str
    return_account: str
    return_amount: str
    description: str
    result: str
    sign: str
    sub_mch_id: str


class PartnerPreEntrustWebRequest(TypedDict):
    """APP 纯签约预签约的请求字段."""

    plan_id: str
    contract_code: str
    request_serial: Union[int, str]
    contract_display_account: str
    notify_url: str
    return_app: NotRequired[Literal["Y"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerPreEntrustWebResponse(Result):
    """APP 纯签约预签约的响应，保留 XML 字段原文."""

    return_code: str
    pre_entrustweb_id: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerH5EntrustWebRequest(TypedDict):
    """H5 纯签约的请求字段."""

    plan_id: str
    contract_code: str
    request_serial: Union[int, str]
    contract_display_account: str
    notify_url: str
    clientip: str
    return_appid: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerH5EntrustWebResponse(Result):
    """H5 纯签约的响应，保留 XML 字段原文."""

    return_code: str
    redirect_url: str
    result_code: str


class PartnerPapPayApplyRequest(TypedDict):
    """申请扣款的请求字段，金额单位为分."""

    body: str
    out_trade_no: str
    total_fee: int
    notify_url: str
    detail: NotRequired[str]
    attach: NotRequired[str]
    goods_tag: NotRequired[str]
    contract_id: str
    trade_type: NotRequired[Literal["PAP"]]
    fee_type: NotRequired[Literal["CNY"]]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    spbill_create_ip: str
    receipt: NotRequired[Literal["Y"]]


class PartnerPapPayApplyResponse(Result):
    """申请扣款的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerPapayOrderQueryRequest(TypedDict):
    """查询代扣订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerPapayOrderQueryByOutTradeNoRequest(TypedDict):
    """查询代扣订单的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerPapayOrderQueryByTransactionIdRequest(TypedDict):
    """查询代扣订单的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerPapayOrderQueryResponse(Result):
    """查询代扣订单的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_state: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerPapayRefundRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerPapayRefundByOutTradeNoRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerPapayRefundByTransactionIdRequest(TypedDict):
    """申请代扣退款的请求字段，金额单位为分."""

    out_refund_no: str
    total_fee: int
    refund_fee: int
    refund_fee_type: NotRequired[Literal["CNY"]]
    refund_desc: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_UNSETTLED_FUNDS", "REFUND_SOURCE_RECHARGE_FUNDS"]
    ]
    notify_url: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerPapayRefundResponse(Result):
    """申请代扣退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    out_refund_no: str
    refund_id: str
    refund_fee: str
    total_fee: str
    cash_fee: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerPapayRefundQueryRequest(TypedDict):
    """查询代扣退款的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: NotRequired[str]
    refund_id: NotRequired[str]
    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerPapayRefundQueryByOutTradeNoRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_trade_no: str


class PartnerPapayRefundQueryByTransactionIdRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    transaction_id: str


class PartnerPapayRefundQueryByOutRefundNoRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    out_refund_no: str


class PartnerPapayRefundQueryByRefundIdRequest(TypedDict):
    """查询代扣退款的请求字段."""

    offset: NotRequired[int]
    sub_mch_id: str
    sub_appid: NotRequired[str]
    refund_id: str


class PartnerPapayRefundQueryResponse(Result):
    """查询代扣退款的响应，保留 XML 字段原文."""

    return_code: str
    transaction_id: str
    out_trade_no: str
    refund_count: str
    total_fee: str
    cash_fee: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerDeleteContractRequest(TypedDict):
    """申请解约的请求字段."""

    contract_id: NotRequired[str]
    plan_id: NotRequired[str]
    contract_code: NotRequired[str]
    contract_termination_remark: str
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerDeleteContractByContractIdRequest(TypedDict):
    """申请解约的请求字段."""

    contract_termination_remark: str
    sub_mch_id: str
    sub_appid: NotRequired[str]
    contract_id: str


class PartnerDeleteContractByPlanIdAndContractCodeRequest(TypedDict):
    """申请解约的请求字段."""

    contract_termination_remark: str
    sub_mch_id: str
    sub_appid: NotRequired[str]
    plan_id: str
    contract_code: str


class PartnerDeleteContractResponse(Result):
    """申请解约的响应，保留 XML 字段原文."""

    return_code: str
    contract_id: str
    plan_id: str
    contract_code: str
    sign: str
    sub_mch_id: str
    result_code: str


class PartnerQueryContractRequest(TypedDict):
    """查询签约关系的请求字段."""

    contract_id: NotRequired[str]
    plan_id: NotRequired[str]
    contract_code: NotRequired[str]
    sub_mch_id: str
    sub_appid: NotRequired[str]


class PartnerQueryContractByContractIdRequest(TypedDict):
    """查询签约关系的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    contract_id: str


class PartnerQueryContractByPlanIdAndContractCodeRequest(TypedDict):
    """查询签约关系的请求字段."""

    sub_mch_id: str
    sub_appid: NotRequired[str]
    plan_id: str
    contract_code: str


class PartnerQueryContractResponse(Result):
    """查询签约关系的响应，保留 XML 字段原文."""

    return_code: str
    contract_id: str
    plan_id: str
    contract_code: str
    request_serial: str
    contract_display_account: str
    contract_state: str
    contract_signed_time: str
    contract_expired_time: str
    openid: str
    sign: str
    sub_mch_id: str
    result_code: str


class SandboxMicroPayRequest(TypedDict):
    """仿真付款码支付的请求字段，金额单位为分."""

    body: str
    version: NotRequired[Literal["1.0"]]
    out_trade_no: str
    total_fee: int
    spbill_create_ip: str
    fee_type: NotRequired[Literal["CNY"]]
    device_info: NotRequired[str]
    detail: NotRequired[Union[str, dict[str, Any], list[dict[str, Any]]]]
    attach: NotRequired[str]
    time_start: NotRequired[str]
    time_expire: NotRequired[str]
    goods_tag: NotRequired[str]
    receipt: NotRequired[Literal["Y", "N"]]
    profit_sharing: NotRequired[Literal["Y", "N"]]
    scene_info: NotRequired[Union[str, dict[str, Any]]]
    auth_code: str


class SandboxMicroPayResponse(Result):
    """仿真付款码支付的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    transaction_id: str
    total_fee: str
    openid: str
    cash_fee: str
    trade_type: str
    sign: str
    result_code: str
    sandbox: Literal[True] = True


class SandboxOrderQueryRequest(TypedDict):
    """仿真查询订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    version: NotRequired[Literal["1.0"]]


class SandboxOrderQueryByOutTradeNoRequest(TypedDict):
    """仿真查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    out_trade_no: str


class SandboxOrderQueryByTransactionIdRequest(TypedDict):
    """仿真查询订单的请求字段."""

    version: NotRequired[Literal["1.0"]]
    transaction_id: str


class SandboxOrderQueryResponse(Result):
    """仿真查询订单的响应，保留 XML 字段原文."""

    return_code: str
    out_trade_no: str
    trade_state: str
    sign: str
    result_code: str
    sandbox: Literal[True] = True


class SandboxReverseRequest(TypedDict):
    """仿真撤销付款码订单的请求字段."""

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]


class SandboxReverseByOutTradeNoRequest(TypedDict):
    """仿真撤销付款码订单的请求字段."""

    out_trade_no: str


class SandboxReverseByTransactionIdRequest(TypedDict):
    """仿真撤销付款码订单的请求字段."""

    transaction_id: str


class SandboxReverseResponse(Result):
    """仿真撤销付款码订单的响应，保留 XML 字段原文."""

    return_code: str
    sign: str
    result_code: str
    sandbox: Literal[True] = True
