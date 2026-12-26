"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class LegacyBatchItem(TypedDict):
    """LegacyBatchItem 请求字段.

    Attributes:
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必填，最多 32 个字符。
        transfer_amount: 单笔金额以分计。全局范围 10 至 2000000 分，实际限额按商户与场景核定。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        openid: 收款用户在发起转账应用下的 OpenID。必填，最多 64 个字符。
        user_name: 收款人真实姓名，传入明文。单笔低于 30 分时禁止填写，达到 200000 分时必须填写，整批明细的填写方式须一致。最多 1024 个字符，由 SDK 按接口要求加密。
    """

    out_detail_no: str
    transfer_amount: int
    transfer_remark: str
    openid: str
    user_name: NotRequired[str]


class LegacyBatchCreateParams(TypedDict):
    """LegacyBatchCreateParams 请求字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必填，最多 32 个字符。
        batch_name: 商家为本次批量转账设置的名称。必填，最多 32 个字符。
        batch_remark: 整批转账的用途说明。必填，最多 32 个字符。
        total_amount: 单位为分，必须等于各笔明细金额之和。必填。
        total_num: 批次明细总笔数，1 至 1000 笔。必填。
        transfer_detail_list: 逐笔转账明细，笔数和金额合计应与批次汇总一致。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。选填，最多 36 个字符。
        notify_url: 接收批量转账结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
    """

    out_batch_no: str
    batch_name: str
    batch_remark: str
    total_amount: int
    total_num: int
    transfer_detail_list: list[LegacyBatchItem]
    transfer_scene_id: NotRequired[str]
    notify_url: NotRequired[str]


class LegacyBatchGetParams(TypedDict):
    """LegacyBatchGetParams 请求字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。与 batch_id 必须且只能选一项，最多 32 个字符。
        batch_id: 微信批次单号，与商家批次单号分开。与 out_batch_no 必须且只能选一项，最多 64 个字符。
        need_query_detail: 仅已完成的批次可返回明细。传 true 时需指定 detail_status。必填。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页 20 至 100 条，默认 20。选填。
        detail_status: 按转账明细状态筛选，ALL 表示全部状态。选填。
    """

    out_batch_no: NotRequired[str]
    batch_id: NotRequired[str]
    need_query_detail: bool
    offset: NotRequired[int]
    limit: NotRequired[int]
    detail_status: NotRequired[Literal["ALL", "SUCCESS", "FAIL", "WAIT_PAY"]]


class LegacyBatchDetailParams(TypedDict):
    """LegacyBatchDetailParams 请求字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。与 batch_id 必须且只能选一项，最多 32 个字符，与 out_detail_no 成对填写。
        batch_id: 微信批次单号，与商家批次单号分开。与 out_batch_no 必须且只能选一项，最多 64 个字符，与 detail_id 成对填写。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。选填，最多 32 个字符，与 out_batch_no 成对填写。
        detail_id: 微信明细单号，查询时配套微信批次单号。选填，最多 64 个字符，与 batch_id 成对填写。
    """

    out_batch_no: NotRequired[str]
    batch_id: NotRequired[str]
    out_detail_no: NotRequired[str]
    detail_id: NotRequired[str]


class LegacyBatchReceiptParams(TypedDict):
    """LegacyBatchReceiptParams 请求字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必填，最多 32 个字符。
    """

    out_batch_no: str


class LegacyBatchGetByBatchIdParams(TypedDict):
    """LegacyBatchGetByBatchIdParams 请求字段.

    Attributes:
        need_query_detail: 仅已完成的批次可返回明细。传 true 时需指定 detail_status。必填。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页 20 至 100 条，默认 20。选填。
        detail_status: 按转账明细状态筛选，ALL 表示全部状态。选填。
        batch_id: 微信批次单号，与商家批次单号分开。必填，最多 64 个字符。
    """

    need_query_detail: bool
    offset: NotRequired[int]
    limit: NotRequired[int]
    detail_status: NotRequired[Literal["ALL", "SUCCESS", "FAIL", "WAIT_PAY"]]
    batch_id: str


class LegacyBatchGetByOutBatchNoParams(TypedDict):
    """LegacyBatchGetByOutBatchNoParams 请求字段.

    Attributes:
        need_query_detail: 仅已完成的批次可返回明细。传 true 时需指定 detail_status。必填。
        offset: 分页起始偏移量，从 0 开始。选填。
        limit: 每页 20 至 100 条，默认 20。选填。
        detail_status: 按转账明细状态筛选，ALL 表示全部状态。选填。
        out_batch_no: 原商家批次单号，按商户号保持唯一。必填，最多 32 个字符。
    """

    need_query_detail: bool
    offset: NotRequired[int]
    limit: NotRequired[int]
    detail_status: NotRequired[Literal["ALL", "SUCCESS", "FAIL", "WAIT_PAY"]]
    out_batch_no: str


class LegacyBatchDetailByBatchIdParams(TypedDict):
    """LegacyBatchDetailByBatchIdParams 请求字段.

    Attributes:
        batch_id: 微信批次单号，与商家批次单号分开。必填，最多 64 个字符，与 detail_id 成对填写。
        detail_id: 微信明细单号，查询时配套微信批次单号。必填，最多 64 个字符，与 batch_id 成对填写。
    """

    batch_id: str
    detail_id: str


class LegacyBatchDetailByOutBatchNoParams(TypedDict):
    """LegacyBatchDetailByOutBatchNoParams 请求字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必填，最多 32 个字符，与 out_detail_no 成对填写。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必填，最多 32 个字符，与 out_batch_no 成对填写。
    """

    out_batch_no: str
    out_detail_no: str


for _model in (
    LegacyBatchItem,
    LegacyBatchCreateParams,
    LegacyBatchGetParams,
    LegacyBatchDetailParams,
    LegacyBatchReceiptParams,
    LegacyBatchGetByBatchIdParams,
    LegacyBatchGetByOutBatchNoParams,
    LegacyBatchDetailByBatchIdParams,
    LegacyBatchDetailByOutBatchNoParams,
):
    _model.__module__ = f"{__package__}.requests"
