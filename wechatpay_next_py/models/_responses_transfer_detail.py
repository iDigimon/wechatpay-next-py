"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class LegacyDetailReceipt(Response):
    """LegacyDetailReceipt 响应字段.

    Attributes:
        accept_type: 电子回单对应的原转账业务类型。必返。
        out_batch_no: 原商家批次单号，按商户号保持唯一。可省略，最多 32 个字符。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必返，最多 32 个字符。
        signature_no: 电子回单的签章编号。必返，最多 256 个字符。
        signature_status: 电子回单签章状态，仅 FINISHED 的完整原始响应可用于下载。可省略。
        hash_type: 校验下载文件所用的摘要算法。可省略。
        hash_value: 平台给出的文件摘要，按指定算法与下载内容比对。可省略，最多 1000 个字符。
        download_url: 仅在 FINISHED 时用同一客户端传入原对象下载。10 分钟内有效，过期后重新查询。可省略，最多 3000 个字符。
    """

    accept_type: Literal["BATCH_TRANSFER", "TRANSFER_TO_POCKET", "TRANSFER_TO_BANK"]
    out_batch_no: Optional[str] = None
    out_detail_no: str
    signature_no: str
    signature_status: Optional[Literal["ACCEPTED", "FINISHED"]] = None
    hash_type: Optional[Literal["SHA1", "SHA256", "SM3"]] = None
    hash_value: Optional[str] = None
    download_url: Optional[str] = None


for _model in (LegacyDetailReceipt,):
    _model.__module__ = f"{__package__}.responses"
