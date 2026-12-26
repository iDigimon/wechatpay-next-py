"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response
from ._responses_shared import TransferAuthorizationCloseInfo


class Transfer(Response):
    """Transfer 响应字段.

    Attributes:
        mch_id: 发起转账的商户号，核对时应与签名商户一致。必返。
        out_bill_no: 商户转账单号。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        appid: 发起转账所用的 AppID，收款人 OpenID 应归属该应用。必返。
        state: 以查单或通知为准。终态为 SUCCESS、FAIL 或 CANCELLED。必返。
        transfer_amount: 商家转账金额，单位为分。必返。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必返，最多 32 个字符。
        fail_reason: 转账失败原因，排查时应结合转账单状态。可省略。
        openid: 收款用户在转账应用下的 OpenID，授权后转账未提供时可能缺失。可省略，最多 64 个字符。
        user_name: 平台返回姓名时，SDK 验签解密后返回明文，请勿记录。可省略。
        create_time: 微信支付创建转账单的时间，是否到账请核对转账单状态。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    mch_id: str
    out_bill_no: str
    transfer_bill_no: str
    appid: str
    state: str
    transfer_amount: int
    transfer_remark: str
    fail_reason: Optional[str] = None
    openid: Optional[str] = None
    user_name: Optional[str] = None
    create_time: str
    update_time: str


class TransferCreateResponse(Response):
    """TransferCreateResponse 响应字段.

    Attributes:
        out_bill_no: 商户转账单号。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        create_time: 微信支付创建转账单的时间，是否到账请核对转账单状态。必返。
        state: 受理状态。WAIT_USER_CONFIRM 需要用户确认，SUCCESS 才表示已转账成功。必返。
        package_info: 仅待用户确认时返回。确认状态后用 frontend.transfer 生成客户端参数。可省略，最多 1024 个字符。
    """

    out_bill_no: str
    transfer_bill_no: str
    create_time: str
    state: str
    package_info: Optional[str] = None


class TransferCancelResponse(Response):
    """TransferCancelResponse 响应字段.

    Attributes:
        out_bill_no: 商户转账单号。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        state: CANCELING 仍在撤销中，继续查单至终态。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    out_bill_no: str
    transfer_bill_no: str
    state: Literal["CANCELING", "CANCELLED"]
    update_time: str


class TransferCreateWithAuthorizationResponse(Response):
    """TransferCreateWithAuthorizationResponse 响应字段.

    Attributes:
        out_bill_no: 商户转账单号。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        create_time: 微信支付创建转账单的时间，是否到账请核对转账单状态。必返。
        state: 转账单状态。授权是否生效请独立查询。必返。
        package_info: 仅待用户确认时返回。确认状态后用 frontend.transfer 生成客户端参数。可省略，最多 1024 个字符。
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。可省略，最多 32 个字符。
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。可省略，最多 32 个字符。
    """

    out_bill_no: str
    transfer_bill_no: str
    create_time: str
    state: str
    package_info: Optional[str] = None
    user_display_name: Optional[str] = None
    out_authorization_no: Optional[str] = None


class TransferAuthorizationCreateResponse(Response):
    """TransferAuthorizationCreateResponse 响应字段.

    Attributes:
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必返，最多 32 个字符。
        state: 免确认收款授权申请状态，WAIT_USER_CONFIRM 表示仍待用户确认。必返。
        create_time: 微信支付创建免确认收款授权单的时间。必返。
        package_info: 待用户确认授权时，使用申请返回的原值调起授权页面。申请有效期 24 小时。必返，最多 1024 个字符。
    """

    out_authorization_no: str
    state: Literal["WAIT_USER_CONFIRM"]
    create_time: str
    package_info: str


class ClosedTransferAuthorization(Response):
    """ClosedTransferAuthorization 响应字段.

    Attributes:
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必返，最多 32 个字符。
        appid: 用户授予免确认收款权限的应用 AppID。必返。
        openid: 收款人在客户端配置的 AppID 下的 OpenID。必返，最多 64 个字符。
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。必返，最多 32 个字符。
        authorization_id: 微信免确认收款授权单号。授权成功后请和商户侧授权单号一起保存。可省略，最多 32 个字符。
        state: 免确认收款授权关闭后的状态。必返。
        authorize_time: 用户确认免确认收款授权的时间。可省略。
        close_info: 授权关闭的时间和原因。可省略。
        transfer_scene_id: 使用已开通的商家转账场景 ID。可省略，最多 36 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。可省略，最多 256 个字符。
        create_time: 微信支付创建免确认收款授权单的时间。可省略。
    """

    out_authorization_no: str
    appid: str
    openid: str
    user_display_name: str
    authorization_id: Optional[str] = None
    state: Literal["CLOSED"]
    authorize_time: Optional[str] = None
    close_info: Optional[TransferAuthorizationCloseInfo] = None
    transfer_scene_id: Optional[str] = None
    user_recv_perception: Optional[str] = None
    create_time: Optional[str] = None


class TransferAuthorization(Response):
    """TransferAuthorization 响应字段.

    Attributes:
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必返，最多 32 个字符。
        appid: 用户授予免确认收款权限的应用 AppID。必返。
        openid: 收款人在客户端配置的 AppID 下的 OpenID。必返，最多 64 个字符。
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。必返，最多 32 个字符。
        authorization_id: 微信免确认收款授权单号。授权成功后请和商户侧授权单号一起保存。可省略，最多 32 个字符。
        authorize_time: 用户确认免确认收款授权的时间。可省略。
        close_info: 授权已关闭时返回，用户未确认即过期也可能关闭。可省略。
        transfer_scene_id: 使用已开通的商家转账场景 ID。可省略，最多 36 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。可省略，最多 256 个字符。
        create_time: 微信支付创建免确认收款授权单的时间。可省略。
        state: WAIT_USER_CONFIRM 待确认，TAKING_EFFECT 生效中，CLOSED 已关闭。仅可向已生效的授权账户转账。必返。
        package_info: 生效中授权的信息页参数，有效期 10 分钟。过期后重新查询。可省略，最多 512 个字符。
    """

    out_authorization_no: str
    appid: str
    openid: str
    user_display_name: str
    authorization_id: Optional[str] = None
    authorize_time: Optional[str] = None
    close_info: Optional[TransferAuthorizationCloseInfo] = None
    transfer_scene_id: Optional[str] = None
    user_recv_perception: Optional[str] = None
    create_time: Optional[str] = None
    state: str
    package_info: Optional[str] = None


class AuthorizedTransfer(Response):
    """AuthorizedTransfer 响应字段.

    Attributes:
        mch_id: 发起转账的商户号，核对时应与签名商户一致。必返。
        out_bill_no: 商户转账单号。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        appid: 发起转账所用的 AppID，收款人 OpenID 应归属该应用。必返。
        state: 仅 SUCCESS 表示转账成功，其他结果须保留原单并进一步核实。必返。
        transfer_amount: 商家转账金额，单位为分。必返。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必返，最多 32 个字符。
        fail_reason: 转账失败原因，排查时应结合转账单状态。可省略。
        user_name: 平台返回姓名时，SDK 验签解密后返回明文，请勿记录。可省略。
        create_time: 微信支付创建转账单的时间，是否到账请核对转账单状态。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
    """

    mch_id: str
    out_bill_no: str
    transfer_bill_no: str
    appid: str
    state: str
    transfer_amount: int
    transfer_remark: str
    fail_reason: Optional[str] = None
    user_name: Optional[str] = None
    create_time: str
    update_time: str


class TransferReceiptApplication(Response):
    """TransferReceiptApplication 响应字段.

    Attributes:
        state: 受理状态。即使返回 FINISHED，仍须查询电子回单以取得下载地址和摘要。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
    """

    state: str
    create_time: str


class TransferReceipt(Response):
    """TransferReceipt 响应字段.

    Attributes:
        state: 仅 FINISHED 可下载。GENERATING 时建议至少 2 分钟后再查，FAILED 时停止轮询并排查原因。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
        hash_type: 文件摘要算法。运行环境须支持该算法。可省略。
        hash_value: 回单原始字节摘要，SDK 校验成功后才返回文件。可省略，最多 512 个字符。
        download_url: 仅 FINISHED 时返回。10 分钟内用同一客户端传入查询结果原对象下载，过期后重新查询。可省略，最多 3000 个字符。
    """

    state: str
    create_time: str
    update_time: str
    hash_type: Optional[Literal["SHA256", "SM3", "SHA1"]] = None
    hash_value: Optional[str] = None
    download_url: Optional[str] = None


for _model in (
    Transfer,
    TransferCreateResponse,
    TransferCancelResponse,
    TransferCreateWithAuthorizationResponse,
    TransferAuthorizationCreateResponse,
    ClosedTransferAuthorization,
    TransferAuthorization,
    AuthorizedTransfer,
    TransferReceiptApplication,
    TransferReceipt,
):
    _model.__module__ = f"{__package__}.responses"
