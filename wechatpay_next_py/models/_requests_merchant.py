"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class PartnerMediaUploadParams(TypedDict):
    """PartnerMediaUploadParams 请求字段.

    Attributes:
        filename: 含扩展名的文件名，不含路径。图片或视频最大 5 MiB，进件 PDF 最大 7.5 MiB。必填，最多 128 个字符。
        file: 文件原始字节，可直接传 Buffer。SDK 计算 SHA-256，使用 meta 签名。必填。
    """

    filename: str
    file: bytes


class EcommerceBalanceGetParams(TypedDict):
    """EcommerceBalanceGetParams 请求字段.

    Attributes:
        account_type: 平台账户类型。BASIC 为基本账户，OPERATION 为运营账户，FEES 为手续费账户。必填。
    """

    account_type: Literal["BASIC", "OPERATION", "FEES"]


class EcommerceBalanceDayEndParams(TypedDict):
    """EcommerceBalanceDayEndParams 请求字段.

    Attributes:
        account_type: 平台账户类型。BASIC 为基本账户，OPERATION 为运营账户，FEES 为手续费账户。必填。
        date: 平台日终余额日期，YYYY-MM-DD。可查近 90 天，建议次日上午 10 点后查询。选填，最多 10 个字符。
    """

    account_type: Literal["BASIC", "OPERATION", "FEES"]
    date: NotRequired[str]


class EcommerceWithdrawalCreateParams(TypedDict):
    """EcommerceWithdrawalCreateParams 请求字段.

    Attributes:
        out_request_no: 商户预约提现单号，1 至 32 位字母或数字。提交前保存原单号和全部参数，结果不明时按原单号查询。必填。
        amount: 预约提现金额，单位分，最大 8 亿元。必填。
        remark: 商户提现备注，最多 56 个字符。选填。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。选填，最多 32 个字符。
        account_type: 出款账户类型。BASIC 为基本账户，FEES 为手续费账户，OPERATION 为运营账户。必填。
        notify_url: 提现结果通知地址，须为公网可访问的 HTTPS 地址，不能带查询参数。选填，最多 256 个字符。
    """

    out_request_no: str
    amount: int
    remark: NotRequired[str]
    bank_memo: NotRequired[str]
    account_type: Literal["BASIC", "FEES", "OPERATION"]
    notify_url: NotRequired[str]


class EcommerceWithdrawalGetParams(TypedDict):
    """EcommerceWithdrawalGetParams 请求字段.

    Attributes:
        out_request_no: 发起预约时使用的商户单号，可查询 90 日内的单据。与 withdraw_id 必须且只能选一项。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。与 out_request_no 必须且只能选一项，最多 128 个字符。
    """

    out_request_no: NotRequired[str]
    withdraw_id: NotRequired[str]


class EcommerceExceptionBillParams(TypedDict):
    """EcommerceExceptionBillParams 请求字段.

    Attributes:
        bill_type: NO_SUCC 包括平台与二级商户提现失败和银行退票。必填。
        bill_date: 提现状态变为异常的日期。格式 YYYY-MM-DD，支持 90 天内的记录。必填，最多 10 个字符。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    bill_type: Literal["NO_SUCC"]
    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]


class EcommerceWithdrawalGetByOutRequestNoParams(TypedDict):
    """EcommerceWithdrawalGetByOutRequestNoParams 请求字段.

    Attributes:
        out_request_no: 发起预约时使用的商户单号，可查询 90 日内的单据。必填。
    """

    out_request_no: str


class EcommerceWithdrawalGetByWithdrawIdParams(TypedDict):
    """EcommerceWithdrawalGetByWithdrawIdParams 请求字段.

    Attributes:
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必填，最多 128 个字符。
    """

    withdraw_id: str


for _model in (
    PartnerMediaUploadParams,
    EcommerceBalanceGetParams,
    EcommerceBalanceDayEndParams,
    EcommerceWithdrawalCreateParams,
    EcommerceWithdrawalGetParams,
    EcommerceExceptionBillParams,
    EcommerceWithdrawalGetByOutRequestNoParams,
    EcommerceWithdrawalGetByWithdrawIdParams,
):
    _model.__module__ = f"{__package__}.requests"
