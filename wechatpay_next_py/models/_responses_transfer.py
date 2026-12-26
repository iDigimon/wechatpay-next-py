"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class LegacyBatchCreated(Response):
    """LegacyBatchCreated 响应字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必返，最多 32 个字符。
        batch_id: 微信批次单号，与商家批次单号分开。必返，最多 64 个字符。
        create_time: 微信支付创建转账批次的时间。必返。
        batch_status: 转账批次处理状态，批次完成后还需核对每笔明细的结果。可省略。
    """

    out_batch_no: str
    batch_id: str
    create_time: str
    batch_status: Optional[
        Literal["ACCEPTED", "WAIT_PAY", "PROCESSING", "FINISHED", "CLOSED"]
    ] = None


class LegacyBatchSummary(Response):
    """LegacyBatchSummary 响应字段.

    Attributes:
        mchid: 发起批量转账的商户号。必返。
        out_batch_no: 原商家批次单号，按商户号保持唯一。必返，最多 32 个字符。
        batch_id: 微信批次单号，与商家批次单号分开。必返，最多 64 个字符。
        appid: 发起批量转账所用的 AppID，收款人 OpenID 应归属该应用。必返。
        batch_status: FINISHED 表示处理完成，仍须逐笔核对明细状态及金额。必返。
        batch_type: 转账批次的发起渠道，区分接口和商户平台。必返。
        batch_name: 商家为本次批量转账设置的名称。必返，最多 32 个字符。
        batch_remark: 整批转账的用途说明。必返，最多 32 个字符。
        close_reason: 转账批次关闭的原因。可省略。
        total_amount: 转账批次总金额，单位为分，包含成功与失败明细。必返。
        total_num: 总笔数。查询历史批次最多 3000 笔，新发起最多 1000 笔。必返。
        create_time: 微信支付创建转账批次的时间。可省略。
        update_time: 平台最近一次更新该记录的时间。可省略。
        success_amount: 该批次中转账成功的金额合计，单位为分。可省略。
        success_num: 该批次中转账成功的笔数。可省略。
        fail_amount: 该批次中转账失败的金额合计，单位为分。可省略。
        fail_num: 该批次中转账失败的笔数。可省略。
        transfer_scene_id: 使用已开通的商家转账场景 ID。可省略，最多 36 个字符。
    """

    mchid: str
    out_batch_no: str
    batch_id: str
    appid: str
    batch_status: Literal["ACCEPTED", "WAIT_PAY", "PROCESSING", "FINISHED", "CLOSED"]
    batch_type: Literal["API", "WEB"]
    batch_name: str
    batch_remark: str
    close_reason: Optional[str] = None
    total_amount: int
    total_num: int
    create_time: Optional[str] = None
    update_time: Optional[str] = None
    success_amount: Optional[int] = None
    success_num: Optional[int] = None
    fail_amount: Optional[int] = None
    fail_num: Optional[int] = None
    transfer_scene_id: Optional[str] = None


class LegacyBatchDetailStatus(Response):
    """LegacyBatchDetailStatus 响应字段.

    Attributes:
        detail_id: 微信明细单号，查询时配套微信批次单号。必返，最多 64 个字符。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必返，最多 32 个字符。
        detail_status: 该笔转账明细的当前状态，仅 SUCCESS 表示该笔已成功。必返。
    """

    detail_id: str
    out_detail_no: str
    detail_status: Literal["INIT", "WAIT_PAY", "PROCESSING", "SUCCESS", "FAIL"]


class LegacyBatchQuery(Response):
    """LegacyBatchQuery 响应字段.

    Attributes:
        transfer_batch: 转账批次汇总，含商户归属、处理状态及金额笔数。必返。
        transfer_detail_list: 逐笔转账明细，笔数和金额合计应与批次汇总一致。可省略。
    """

    transfer_batch: LegacyBatchSummary
    transfer_detail_list: Optional[list[LegacyBatchDetailStatus]] = None


class LegacyBatchDetail(Response):
    """LegacyBatchDetail 响应字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必返，最多 32 个字符。
        batch_id: 微信批次单号，与商家批次单号分开。必返，最多 64 个字符。
        mchid: 发起批量转账的商户号。必返。
        appid: 发起批量转账所用的 AppID，收款人 OpenID 应归属该应用。必返。
        detail_id: 微信明细单号，查询时配套微信批次单号。必返，最多 64 个字符。
        out_detail_no: 商家明细单号，查询时配套商家批次单号。必返，最多 32 个字符。
        detail_status: 该笔转账明细的当前状态，仅 SUCCESS 表示该笔已成功。必返。
        transfer_amount: 该笔转账明细的金额，单位为分。必返。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必返，最多 32 个字符。
        fail_reason: 保留平台新增的失败原因，确认后再处理单笔失败。可省略。
        openid: 收款用户在发起转账应用下的 OpenID，须与原明细一致。必返，最多 64 个字符。
        user_name: 平台返回的收款姓名，已验签解密，不得记录。可省略，最多 1024 个字符。
        initiate_time: 商户发起该笔转账明细的时间。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    out_batch_no: str
    batch_id: str
    mchid: str
    appid: str
    detail_id: str
    out_detail_no: str
    detail_status: Literal["INIT", "WAIT_PAY", "PROCESSING", "SUCCESS", "FAIL"]
    transfer_amount: int
    transfer_remark: str
    fail_reason: Optional[str] = None
    openid: str
    user_name: Optional[str] = None
    initiate_time: str
    update_time: str


class LegacyBatchReceipt(Response):
    """LegacyBatchReceipt 响应字段.

    Attributes:
        out_batch_no: 原商家批次单号，按商户号保持唯一。必返，最多 32 个字符。
        signature_no: 电子回单的签章编号。必返，最多 256 个字符。
        signature_status: 电子回单签章状态，仅 FINISHED 的完整原始响应可用于下载。可省略。
        hash_type: 校验下载文件所用的摘要算法。可省略。
        hash_value: 平台给出的文件摘要，按指定算法与下载内容比对。可省略，最多 1000 个字符。
        download_url: 仅在 FINISHED 时用同一客户端传入原对象下载。10 分钟内有效，过期后重新查询。可省略，最多 3000 个字符。
        create_time: 业务记录创建时间，不代表处理成功。可省略。
        update_time: 平台最近一次更新该记录的时间。可省略。
    """

    out_batch_no: str
    signature_no: str
    signature_status: Optional[Literal["ACCEPTED", "FINISHED"]] = None
    hash_type: Optional[Literal["SHA1", "SHA256", "SM3"]] = None
    hash_value: Optional[str] = None
    download_url: Optional[str] = None
    create_time: Optional[str] = None
    update_time: Optional[str] = None


for _model in (
    LegacyBatchCreated,
    LegacyBatchSummary,
    LegacyBatchDetailStatus,
    LegacyBatchQuery,
    LegacyBatchDetail,
    LegacyBatchReceipt,
):
    _model.__module__ = f"{__package__}.responses"
