"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class EcommerceExchangeBillParams(TypedDict):
    """EcommerceExchangeBillParams 请求字段.

    Attributes:
        bill_date: 购付汇账单出账日期，格式 YYYY-MM-DD。只包含已成功出境的记录。必填，最多 10 个字符。
        sub_mchid: 指定二级商户号，最长 20 位。省略则获取平台全量购付汇账单。选填。
    """

    bill_date: str
    sub_mchid: NotRequired[str]


class EcommerceOverseasRemainingParams(TypedDict):
    """EcommerceOverseasRemainingParams 请求字段.

    Attributes:
        transaction_id: 微信支付订单号，最多 32 个字符。必填。
        sub_mchid: 查询额度的二级商户号，最多 32 位数字。必填。
    """

    transaction_id: str
    sub_mchid: str


class EcommerceOverseasGetParams(TypedDict):
    """EcommerceOverseasGetParams 请求字段.

    Attributes:
        out_order_id: 申请时使用的商户出境单号。必填，最多 64 个字符。
        sub_mchid: 申请时使用的二级商户号，最多 64 位数字。必填。
        transaction_id: 原微信支付订单号，最多 64 个字符。必填。
    """

    out_order_id: str
    sub_mchid: str
    transaction_id: str


class EcommerceOverseasGoods(TypedDict):
    """EcommerceOverseasGoods 请求字段.

    Attributes:
        goods_name: 商品名称，不能含英文逗号或竖线。必填，最多 128 个字符。
        goods_category: 一至二级类目，层级间用 / 分隔，不能含英文逗号或竖线。必填，最多 32 个字符。
        goods_unit_price: 商品单价，单位为人民币分。必填。
        goods_quantity: 该商品的购买件数，须为正整数。必填。
    """

    goods_name: str
    goods_category: str
    goods_unit_price: int
    goods_quantity: int


class EcommerceOverseasSeller(TypedDict):
    """EcommerceOverseasSeller 请求字段.

    Attributes:
        oversea_business_name: 境外经营主体名称。必填，最多 256 个字符。
        oversea_shop_name: 境外店铺名称。必填，最多 256 个字符。
        seller_id: 平台内的境外卖家标识。必填，最多 128 个字符。
    """

    oversea_business_name: str
    oversea_shop_name: str
    seller_id: str


class EcommerceOverseasExpress(TypedDict):
    """EcommerceOverseasExpress 请求字段.

    Attributes:
        courier_number: 物流运单号。必填，最多 256 个字符。
        express_company_name: 承运的快递公司名称。必填，最多 256 个字符。
    """

    courier_number: str
    express_company_name: str


class EcommerceOverseasPayee(TypedDict):
    """EcommerceOverseasPayee 请求字段.

    Attributes:
        payee_id: 微信支付分配的收款人识别号，须与币种匹配。必填，最多 128 个字符。
    """

    payee_id: str


class EcommerceOverseasPresale(TypedDict):
    """EcommerceOverseasPresale 请求字段.

    Attributes:
        type: 预售订单款项类型，区分定金和尾款。必填。
        total_amount: 该笔预售商品的实际总价，单位为人民币分。必填。
        deposit_transaction_id: 尾款出境时必填关联定金的微信支付订单号。最多 64 个字符。
        balance_transaction_id: 定金出境时关联尾款的微信支付订单号。无物流且定金单独出境时省略。选填，最多 64 个字符。
    """

    type: Literal["DEPOSIT", "BALANCE"]
    total_amount: int
    deposit_transaction_id: NotRequired[str]
    balance_transaction_id: NotRequired[str]


class EcommerceOverseasCreateParams(TypedDict):
    """EcommerceOverseasCreateParams 请求字段.

    Attributes:
        out_order_id: 同一商户下唯一，限 1–64 位字母、数字、下划线或连字符。超时用原单号查询。必填，最多 64 个字符。
        sub_mchid: 申请资金出境的二级商户号，最多 64 位数字。必填。
        transaction_id: 微信支付订单号，最多 64 个字符。必填。
        amount: 本次申请金额，单位为人民币分。多次申请前先查剩余额度。必填。
        foreign_currency: 境外收款币种，须与收款人关联币种一致。必填，最多 20 个字符。
        goods_info: 出境商品明细，必填 1 至 10 项。
        seller_info: 跨境交易的卖家信息。必填。
        express_info: 仅无物流且定金单独出境时可省略。选填。
        payee_info: 跨境交易的境外收款方信息。必填。
        presale_info: 定金和尾款须在 1096 天内且支付人一致，调用方须用本地支付记录核对。选填。
    """

    out_order_id: str
    sub_mchid: str
    transaction_id: str
    amount: int
    foreign_currency: str
    goods_info: list[EcommerceOverseasGoods]
    seller_info: EcommerceOverseasSeller
    express_info: NotRequired[EcommerceOverseasExpress]
    payee_info: EcommerceOverseasPayee
    presale_info: NotRequired[EcommerceOverseasPresale]


for _model in (
    EcommerceExchangeBillParams,
    EcommerceOverseasRemainingParams,
    EcommerceOverseasGetParams,
    EcommerceOverseasGoods,
    EcommerceOverseasSeller,
    EcommerceOverseasExpress,
    EcommerceOverseasPayee,
    EcommerceOverseasPresale,
    EcommerceOverseasCreateParams,
):
    _model.__module__ = f"{__package__}.requests"
