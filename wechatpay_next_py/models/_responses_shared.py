"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class AppPrepayResponse(Response):
    """AppPrepayResponse 响应字段.

    Attributes:
        prepay_id: 预支付会话标识，交给 frontend.payment 生成调起参数。必返。
    """

    prepay_id: str


class H5PrepayResponse(Response):
    """H5PrepayResponse 响应字段.

    Attributes:
        h5_url: 微信支付收银台跳转链接，原样返回。有效期 5 分钟，回跳后需查单确认。必返。
    """

    h5_url: str


class NativePrepayResponse(Response):
    """NativePrepayResponse 响应字段.

    Attributes:
        code_url: 用于展示支付二维码的链接。必返。
    """

    code_url: str


class JsapiPrepayResponse(Response):
    """JsapiPrepayResponse 响应字段.

    Attributes:
        prepay_id: 预支付会话标识，交给 frontend.payment 生成调起参数。必返。
    """

    prepay_id: str


class TransactionPayer(Response):
    """TransactionPayer 响应字段.

    Attributes:
        openid: 付款人在下单 AppID 下的 OpenID。可省略。
    """

    openid: Optional[str] = None


class TransactionScene(Response):
    """TransactionScene 响应字段.

    Attributes:
        device_id: 商户侧终端设备标识。可省略。
    """

    device_id: Optional[str] = None


class DeviceScene(Response):
    """DeviceScene 响应字段.

    Attributes:
        device_id: 商户侧终端设备标识。必返。
    """

    device_id: str


class DiscountGoods(Response):
    """DiscountGoods 响应字段.

    Attributes:
        goods_id: 优惠关联的商品编号。必返。
        quantity: 商品数量，以件为单位。必返。
        unit_price: 商品单价，单位为分。必返。
        discount_amount: 该商品或券对应的优惠金额，单位为分。必返。
        goods_remark: 优惠商品的补充说明。可省略。
    """

    goods_id: str
    quantity: int
    unit_price: int
    discount_amount: int
    goods_remark: Optional[str] = None


class Promotion(Response):
    """Promotion 响应字段.

    Attributes:
        coupon_id: 本次交易使用的优惠券标识。必返。
        name: 订单使用的优惠券名称。必返。
        scope: 优惠适用的商品范围。可省略。
        type: 代金券的资金类型，区分预充值与免充值。可省略。
        amount: 优惠券面额，单位为分。必返。
        stock_id: 优惠券的发放批次标识。可省略。
        wechatpay_contribute: 微信支付承担的优惠金额，单位为分。可省略。
        merchant_contribute: 商户承担的优惠金额，单位为分。可省略。
        other_contribute: 其他出资方承担的优惠金额，单位为分。可省略。
        currency: 金额币种，境内人民币使用 CNY。可省略。
        goods_detail: 享受本次优惠的单品及各自抵扣金额。可省略。
    """

    coupon_id: str
    name: str
    scope: Optional[str] = None
    type: Optional[str] = None
    amount: int
    stock_id: Optional[str] = None
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    goods_detail: Optional[list[DiscountGoods]] = None


class PaymentPromotion(Response):
    """PaymentPromotion 响应字段.

    Attributes:
        coupon_id: 本次交易使用的优惠券标识。必返。
        scope: 优惠适用的商品范围。可省略。
        type: 代金券的资金类型，区分预充值与免充值。可省略。
        amount: 优惠券面额，单位为分。必返。
        stock_id: 优惠券的发放批次标识。可省略。
        wechatpay_contribute: 微信支付承担的优惠金额，单位为分。可省略。
        merchant_contribute: 商户承担的优惠金额，单位为分。可省略。
        other_contribute: 其他出资方承担的优惠金额，单位为分。可省略。
        currency: 金额币种，境内人民币使用 CNY。可省略。
        goods_detail: 享受本次优惠的单品及各自抵扣金额。可省略。
        name: 订单使用的优惠券名称。可省略。
    """

    coupon_id: str
    scope: Optional[str] = None
    type: Optional[str] = None
    amount: int
    stock_id: Optional[str] = None
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    goods_detail: Optional[list[DiscountGoods]] = None
    name: Optional[str] = None


class PaidCombineAmount(Response):
    """PaidCombineAmount 响应字段.

    Attributes:
        total_amount: 商品单标价总额，单位为分。必返。
        currency: 金额币种，境内人民币使用 CNY。必返。
        payer_amount: 商品单实际支付金额，单位为分，可为零。必返。
        settlement_rate: 标价币种与结算币种的汇率，数值按实际汇率放大一亿倍。可省略。
        payer_currency: 用户实际支付金额的币种。必返。
    """

    total_amount: int
    currency: Literal["CNY"]
    payer_amount: int
    settlement_rate: Optional[int] = None
    payer_currency: Literal["CNY"]


class Bill(Response):
    """Bill 响应字段.

    Attributes:
        hash_type: 校验下载文件所用的摘要算法。必返。
        hash_value: 平台给出的文件摘要，按指定算法与下载内容比对。必返，最多 40 个字符。
        download_url: 五分钟内有效。请把完整的申请结果传给同一客户端的下载方法，勿记录链接。必返，最多 2048 个字符。
    """

    hash_type: Literal["SHA1"]
    hash_value: str
    download_url: str


class BillPart(Response):
    """BillPart 响应字段.

    Attributes:
        bill_sequence: 子商户资金账单分片序号，从 1 开始。必返。
        hash_type: 校验下载文件所用的摘要算法。必返。
        hash_value: 平台给出的文件摘要，按指定算法与下载内容比对。必返，最多 40 个字符。
        download_url: 五分钟内有效。请把完整的申请结果传给同一客户端的下载方法，勿记录链接。必返，最多 2048 个字符。
        encrypt_key: 使用商户公钥加密的分片密钥，勿记录。必返，最多 512 个字符。
        nonce: 用于解密该账单分片的随机串。必返，最多 16 个字符。
    """

    bill_sequence: int
    hash_type: Literal["SHA1"]
    hash_value: str
    download_url: str
    encrypt_key: str
    nonce: str


class SubMerchantBill(Response):
    """SubMerchantBill 响应字段.

    Attributes:
        download_bill_count: 可下载的资金账单分片总数。必返。
        download_bill_list: 各账单分片的下载和校验信息。可省略。
    """

    download_bill_count: int
    download_bill_list: Optional[list[BillPart]] = None


class TransferAuthorizationCloseInfo(Response):
    """TransferAuthorizationCloseInfo 响应字段.

    Attributes:
        close_time: 免确认收款授权关闭的时间。必返。
        close_reason: 关闭原因，如商户解除、用户主动关闭或超期未确认。必返。
    """

    close_time: str
    close_reason: str


for _model in (
    AppPrepayResponse,
    H5PrepayResponse,
    NativePrepayResponse,
    JsapiPrepayResponse,
    TransactionPayer,
    TransactionScene,
    DeviceScene,
    DiscountGoods,
    Promotion,
    PaymentPromotion,
    PaidCombineAmount,
    Bill,
    SubMerchantBill,
    BillPart,
    TransferAuthorizationCloseInfo,
):
    _model.__module__ = f"{__package__}.responses"
