"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ._requests_shared import RefundSource


class RefundRequestAmount(TypedDict):
    """RefundRequestAmount 请求字段.

    Attributes:
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必填。
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必填。
        currency: 金额币种，境内人民币使用 CNY。必填。
        from_: 各出资账户及其承担的金额明细。选填。
    """

    refund: int
    total: int
    currency: Literal["CNY"]
    from_: NotRequired[list[RefundSource]]


class RefundGoods(TypedDict):
    """RefundGoods 请求字段.

    Attributes:
        merchant_goods_id: 商户系统中的商品编码。必填，最多 32 个字符。
        wechatpay_goods_id: 微信支付分配的商品编码。选填，最多 32 个字符。
        goods_name: 商品或服务名称。选填，最多 256 个字符。
        unit_price: 商品单价，单位为分。必填。
        refund_amount: 该商品对应的退款金额，单位为分。必填。
        refund_quantity: 本次退款涉及的商品件数。必填。
    """

    merchant_goods_id: str
    wechatpay_goods_id: NotRequired[str]
    goods_name: NotRequired[str]
    unit_price: int
    refund_amount: int
    refund_quantity: int


class RefundCreateParams(TypedDict):
    """RefundCreateParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。与 transaction_id 必须且只能选一项。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。与 out_trade_no 必须且只能选一项。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        funds_account: 退款出资的资金账户类型。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
    """

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED"]]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]


class RefundGetParams(TypedDict):
    """RefundGetParams 请求字段.

    Attributes:
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
    """

    out_refund_no: str


class PartnerRefundCreateParams(TypedDict):
    """PartnerRefundCreateParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。与 transaction_id 必须且只能选一项。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。与 out_trade_no 必须且只能选一项。
        out_refund_no: 商户退款单号，同一服务商号下跨子商户唯一，同一笔退款保持不变。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        funds_account: 指定退款资金来源。PREPAID 仅适用于有相应权限的服务商预付订单。选填。
    """

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]
    sub_mchid: str
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]


class PartnerRefundGetParams(TypedDict):
    """PartnerRefundGetParams 请求字段.

    Attributes:
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    out_refund_no: str
    sub_mchid: str


class AbnormalRefundParams(TypedDict):
    """AbnormalRefundParams 请求字段.

    Attributes:
        refund_id: 原异常退款单的微信支付退款号，用于请求路径。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        type: 退款至用户银行卡时须提供银行类型、卡号和姓名。必填。
        bank_type: 退款收款银行卡的开户银行编码。选填。
        bank_account: 退款收款人的银行卡号，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
        real_name: 退款收款人的真实姓名，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
    """

    refund_id: str
    out_refund_no: str
    type: Literal["USER_BANK_CARD", "MERCHANT_BANK_CARD"]
    bank_type: NotRequired[
        Literal[
            "CMB_DEBIT",
            "COMM_DEBIT",
            "ABC_DEBIT",
            "CCB_DEBIT",
            "ICBC_DEBIT",
            "BOC_DEBIT",
            "PAB_DEBIT",
            "SPDB_DEBIT",
            "CITIC_DEBIT",
            "CEB_DEBIT",
            "CMBC_DEBIT",
            "CIB_DEBIT",
            "GDB_DEBIT",
            "PSBC_DEBIT",
            "NBCB_DEBIT",
        ]
    ]
    bank_account: NotRequired[str]
    real_name: NotRequired[str]


class PartnerAbnormalRefundParams(TypedDict):
    """PartnerAbnormalRefundParams 请求字段.

    Attributes:
        refund_id: 原异常退款单的微信支付退款号，用于请求路径。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        type: 退款至用户银行卡时须提供银行类型、卡号和姓名。必填。
        bank_type: 退款收款银行卡的开户银行编码。选填。
        bank_account: 退款收款人的银行卡号，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
        real_name: 退款收款人的真实姓名，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    refund_id: str
    out_refund_no: str
    type: Literal["USER_BANK_CARD", "MERCHANT_BANK_CARD"]
    bank_type: NotRequired[
        Literal[
            "CMB_DEBIT",
            "COMM_DEBIT",
            "ABC_DEBIT",
            "CCB_DEBIT",
            "ICBC_DEBIT",
            "BOC_DEBIT",
            "PAB_DEBIT",
            "SPDB_DEBIT",
            "CITIC_DEBIT",
            "CEB_DEBIT",
            "CMBC_DEBIT",
            "CIB_DEBIT",
            "GDB_DEBIT",
            "PSBC_DEBIT",
            "NBCB_DEBIT",
        ]
    ]
    bank_account: NotRequired[str]
    real_name: NotRequired[str]
    sub_mchid: str


class PayScoreRefundGoods(TypedDict):
    """PayScoreRefundGoods 请求字段.

    Attributes:
        wechatpay_goods_id: 微信支付分配的商品编码。选填，最多 32 个字符。
        goods_name: 商品或服务名称。选填，最多 256 个字符。
        unit_price: 商品单价，单位为分。必填。
        refund_amount: 该商品对应的退款金额，单位为分。必填。
        refund_quantity: 本次退款涉及的商品件数。必填。
        merchant_goods_id: 商户系统中的商品编码。必填。
    """

    wechatpay_goods_id: NotRequired[str]
    goods_name: NotRequired[str]
    unit_price: int
    refund_amount: int
    refund_quantity: int
    merchant_goods_id: str


class PayScoreRefundCreateParams(TypedDict):
    """PayScoreRefundCreateParams 请求字段.

    Attributes:
        transaction_id: 原支付分订单收款明细中支付成功的微信扣款单号。不可传支付分商户订单号。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        funds_account: 退款出资的资金账户类型。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
    """

    transaction_id: str
    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    funds_account: NotRequired[Literal["AVAILABLE"]]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[PayScoreRefundGoods]]


class PartnerPayScoreRefundRequestAmount(TypedDict):
    """PartnerPayScoreRefundRequestAmount 请求字段.

    Attributes:
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必填。
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必填。
        currency: 固定为 CNY，普通服务商可省略。选填。
        from_: 各出资账户及其承担的金额明细。选填。
    """

    refund: int
    total: int
    currency: NotRequired[Literal["CNY"]]
    from_: NotRequired[list[RefundSource]]


class PartnerPayScoreRefundCreateParams(TypedDict):
    """PartnerPayScoreRefundCreateParams 请求字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        funds_account: 退款出资的资金账户类型。选填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
    """

    transaction_id: str
    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    sub_mchid: str
    amount: PartnerPayScoreRefundRequestAmount
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]
    goods_detail: NotRequired[list[RefundGoods]]


class RefundCreateByOutTradeNoParams(TypedDict):
    """RefundCreateByOutTradeNoParams 请求字段.

    Attributes:
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        funds_account: 退款出资的资金账户类型。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED"]]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]
    out_trade_no: str


class RefundCreateByTransactionIdParams(TypedDict):
    """RefundCreateByTransactionIdParams 请求字段.

    Attributes:
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        funds_account: 退款出资的资金账户类型。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED"]]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]
    transaction_id: str


class PartnerRefundCreateByOutTradeNoParams(TypedDict):
    """PartnerRefundCreateByOutTradeNoParams 请求字段.

    Attributes:
        out_refund_no: 商户退款单号，同一服务商号下跨子商户唯一，同一笔退款保持不变。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        funds_account: 指定退款资金来源。PREPAID 仅适用于有相应权限的服务商预付订单。选填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]
    sub_mchid: str
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]
    out_trade_no: str


class PartnerRefundCreateByTransactionIdParams(TypedDict):
    """PartnerRefundCreateByTransactionIdParams 请求字段.

    Attributes:
        out_refund_no: 商户退款单号，同一服务商号下跨子商户唯一，同一笔退款保持不变。必填。
        reason: 申请退款的原因。选填，最多 80 个 UTF-8 字节。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        goods_detail: 本次退款涉及的单品、退回件数与退款金额。选填。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        funds_account: 指定退款资金来源。PREPAID 仅适用于有相应权限的服务商预付订单。选填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    out_refund_no: str
    reason: NotRequired[str]
    notify_url: NotRequired[str]
    amount: RefundRequestAmount
    goods_detail: NotRequired[list[RefundGoods]]
    sub_mchid: str
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]
    transaction_id: str


for _model in (
    RefundRequestAmount,
    RefundGoods,
    RefundCreateParams,
    RefundGetParams,
    PartnerRefundCreateParams,
    PartnerRefundGetParams,
    AbnormalRefundParams,
    PartnerAbnormalRefundParams,
    PayScoreRefundCreateParams,
    PartnerPayScoreRefundRequestAmount,
    PartnerPayScoreRefundCreateParams,
    PayScoreRefundGoods,
    RefundCreateByOutTradeNoParams,
    RefundCreateByTransactionIdParams,
    PartnerRefundCreateByOutTradeNoParams,
    PartnerRefundCreateByTransactionIdParams,
):
    _model.__module__ = f"{__package__}.requests"
