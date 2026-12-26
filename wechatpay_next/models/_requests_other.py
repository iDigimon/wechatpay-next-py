"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import NotRequired, TypedDict

from ._requests_shared import CombineAmount, SettleInfo


class CombineGoodsOrder(TypedDict):
    """CombineGoodsOrder 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
        description: 支付账单中向用户展示的实际商品或服务说明。必填，最多 127 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。必填，最多 128 个字符。
        amount: 订单金额明细，人民币金额以分为单位。必填。
        settle_info: 订单结算及分账设置。选填。
        goods_tag: 订单优惠标记，用于匹配优惠活动。选填，最多 32 个字符。
    """

    out_trade_no: str
    description: str
    attach: str
    amount: CombineAmount
    settle_info: NotRequired[SettleInfo]
    goods_tag: NotRequired[str]


for _model in (CombineGoodsOrder,):
    _model.__module__ = f"{__package__}.requests"
