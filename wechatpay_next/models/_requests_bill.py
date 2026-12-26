"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class TradeBillParams(TypedDict):
    """TradeBillParams 请求字段.

    Attributes:
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        bill_type: 交易账单类型，默认 ALL。选填。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    bill_date: str
    bill_type: NotRequired[Literal["ALL", "SUCCESS", "REFUND"]]
    tar_type: NotRequired[Literal["GZIP"]]


class PartnerTradeBillParams(TypedDict):
    """PartnerTradeBillParams 请求字段.

    Attributes:
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        sub_mchid: 按子商户筛选。省略时申请所有子商户的交易账单。选填。
        bill_type: 交易账单类型，默认 ALL。选填。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    bill_date: str
    sub_mchid: NotRequired[str]
    bill_type: NotRequired[Literal["ALL", "SUCCESS", "REFUND"]]
    tar_type: NotRequired[Literal["GZIP"]]


class FundFlowBillParams(TypedDict):
    """FundFlowBillParams 请求字段.

    Attributes:
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        account_type: 资金或结算账户类型。选填。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    bill_date: str
    account_type: NotRequired[Literal["BASIC", "OPERATION", "FEES"]]
    tar_type: NotRequired[Literal["GZIP"]]


class SubMerchantFundFlowBillParams(TypedDict):
    """SubMerchantFundFlowBillParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        account_type: 资金或结算账户类型。必填。
        algorithm: 账单分片加密算法。使用 SM4_GCM 解密时，cryptography 的后端需支持 SM4-GCM。必填。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    sub_mchid: str
    bill_date: str
    account_type: Literal["BASIC", "OPERATION", "FEES", "DEPOSIT"]
    algorithm: Literal["AEAD_AES_256_GCM", "SM4_GCM"]
    tar_type: NotRequired[Literal["GZIP"]]


for _model in (
    TradeBillParams,
    PartnerTradeBillParams,
    FundFlowBillParams,
    SubMerchantFundFlowBillParams,
):
    _model.__module__ = f"{__package__}.requests"
