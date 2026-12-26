"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class LegacyBatchDetailReceiptParams(TypedDict):
    """LegacyBatchDetailReceiptParams 请求字段.

    Attributes:
        accept_type: 批量转账明细、企业付款到零钱或企业付款至银行。仅批量转账传 out_batch_no。必填。
        out_batch_no: 原商家批次单号，按商户号保持唯一。选填，最多 32 个字符。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必填，最多 32 个字符。
    """

    accept_type: Literal["BATCH_TRANSFER", "TRANSFER_TO_POCKET", "TRANSFER_TO_BANK"]
    out_batch_no: NotRequired[str]
    out_detail_no: str


for _model in (LegacyBatchDetailReceiptParams,):
    _model.__module__ = f"{__package__}.requests"
