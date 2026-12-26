"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class TransferGetParams(TypedDict):
    """TransferGetParams 请求字段.

    Attributes:
        out_bill_no: 商户转账单号。与 transfer_bill_no 必须且只能选一项。
        transfer_bill_no: 微信转账单号。与 out_bill_no 必须且只能选一项，最多 64 个字符。
    """

    out_bill_no: NotRequired[str]
    transfer_bill_no: NotRequired[str]


class TransferSceneReportInfo(TypedDict):
    """TransferSceneReportInfo 请求字段.

    Attributes:
        info_type: 转账场景要求的报备信息名称，如活动名称。必填，最多 15 个字符。
        info_content: 与报备信息名称对应的实际业务内容。必填，最多 32 个字符。
    """

    info_type: str
    info_content: str


class TransferReceiveStyle(TypedDict):
    """TransferReceiveStyle 请求字段.

    Attributes:
        type: 默认 CONFIRM_PAGE。仅开通相应场景且金额不超过 200 元时可传 RED_PACKET。必填。
    """

    type: Literal["CONFIRM_PAGE", "RED_PACKET"]


class TransferCreateParams(TypedDict):
    """TransferCreateParams 请求字段.

    Attributes:
        out_bill_no: 商户系统内唯一，仅含数字和大小写字母，最长 32 位。提交结果不明时用原号查询。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        openid: 收款人在客户端配置的 AppID 下的 OpenID。必填，最多 64 个字符。
        user_name: 收款人真实姓名，传入明文。转账金额低于 30 分时禁止填写，达到 200000 分时必须填写。由 SDK 按接口要求加密。
        transfer_amount: 单笔转账金额，以正整数分表示。红包样式单笔最多 20000 分。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        notify_url: 公网可访问的 HTTPS 通知地址，不能携带查询参数。选填，最多 256 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填。
        transfer_scene_report_infos: 按实际开通场景填写。现金营销需分别提供活动名称与奖励说明。必填。
        user_recv_style: 用户确认收款时的页面展示样式。选填。
    """

    out_bill_no: str
    transfer_scene_id: str
    openid: str
    user_name: NotRequired[str]
    transfer_amount: int
    transfer_remark: str
    notify_url: NotRequired[str]
    user_recv_perception: NotRequired[str]
    transfer_scene_report_infos: list[TransferSceneReportInfo]
    user_recv_style: NotRequired[TransferReceiveStyle]


class TransferCancelParams(TypedDict):
    """TransferCancelParams 请求字段.

    Attributes:
        out_bill_no: 商户转账单号。必填。
    """

    out_bill_no: str


class TransferAuthorizationInfo(TypedDict):
    """TransferAuthorizationInfo 请求字段.

    Attributes:
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。必填，最多 32 个字符。
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必填，最多 32 个字符。
        authorization_notify_url: 免确认收款授权结果通知地址。需为公网可访问的 HTTPS 地址且不带查询参数。必填，最多 256 个字符。
    """

    user_display_name: str
    out_authorization_no: str
    authorization_notify_url: str


class TransferCreateWithAuthorizationParams(TypedDict):
    """TransferCreateWithAuthorizationParams 请求字段.

    Attributes:
        out_bill_no: 商户系统内唯一，仅含数字和大小写字母，最长 32 位。提交结果不明时用原号查询。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        openid: 收款人在客户端配置的 AppID 下的 OpenID。必填，最多 64 个字符。
        user_name: 收款人真实姓名，传入明文。转账金额低于 30 分时禁止填写，达到 200000 分时必须填写。由 SDK 按接口要求加密。
        transfer_amount: 商家转账金额，单位为分。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        notify_url: 接收转账结果通知的公网 HTTPS 地址，授权通知地址另行设置。选填，最多 256 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填。
        transfer_scene_report_infos: 转账场景要求的报备信息列表。选填。
        authorization_info: 需要引导用户在收款时一并授权才填写。转账成功不保证授权成功，请独立核对授权状态。选填。
    """

    out_bill_no: str
    transfer_scene_id: str
    openid: str
    user_name: NotRequired[str]
    transfer_amount: int
    transfer_remark: str
    notify_url: NotRequired[str]
    user_recv_perception: NotRequired[str]
    transfer_scene_report_infos: NotRequired[list[TransferSceneReportInfo]]
    authorization_info: NotRequired[TransferAuthorizationInfo]


class TransferAuthorizationScene(TypedDict):
    """TransferAuthorizationScene 请求字段.

    Attributes:
        client_ip: 发起收款授权操作的用户端 IP 地址。选填。
        device_id: 商户侧终端设备标识。选填，最多 128 个字符。
        device_type: 用户授权时所用设备的系统类型。选填。
    """

    client_ip: NotRequired[str]
    device_id: NotRequired[str]
    device_type: NotRequired[Literal["IOS", "ANDROID", "HARMONY", "OTHER"]]


class TransferAuthorizationCreateParams(TypedDict):
    """TransferAuthorizationCreateParams 请求字段.

    Attributes:
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。必填，最多 32 个字符。
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必填，最多 32 个字符。
        authorization_notify_url: 免确认收款授权结果通知地址。需为公网可访问的 HTTPS 地址且不带查询参数。必填，最多 256 个字符。
        openid: 收款人在客户端配置的 AppID 下的 OpenID。必填，最多 64 个字符。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填，最多 256 个字符。
        scene_info: 申请授权的用户设备和网络信息。选填。
    """

    user_display_name: str
    out_authorization_no: str
    authorization_notify_url: str
    openid: str
    transfer_scene_id: str
    user_recv_perception: NotRequired[str]
    scene_info: NotRequired[TransferAuthorizationScene]


class TransferAuthorizationCloseParams(TypedDict):
    """TransferAuthorizationCloseParams 请求字段.

    Attributes:
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必填，最多 32 个字符。
    """

    out_authorization_no: str


class TransferAuthorizationGetParams(TypedDict):
    """TransferAuthorizationGetParams 请求字段.

    Attributes:
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必填，最多 32 个字符。
        is_display_authorization: 传 true 时可在授权生效后取得授权信息页的 package_info。选填。
    """

    out_authorization_no: str
    is_display_authorization: NotRequired[bool]


class TransferCreateAuthorizedParams(TypedDict):
    """TransferCreateAuthorizedParams 请求字段.

    Attributes:
        out_bill_no: 商户系统内唯一，仅含数字和大小写字母，最长 32 位。提交结果不明时用原号查询。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        user_name: 收款人真实姓名，传入明文。转账金额低于 30 分时禁止填写，达到 200000 分时必须填写。由 SDK 按接口要求加密。
        transfer_amount: 商家转账金额，单位为分。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填。
        transfer_scene_report_infos: 转账场景要求的报备信息列表。必填。
        authorization_id: 微信免确认收款授权单号。授权成功后请和商户侧授权单号一起保存。与 out_authorization_no 必须且只能选一项，最多 32 个字符。
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。与 authorization_id 必须且只能选一项，最多 32 个字符。
    """

    out_bill_no: str
    transfer_scene_id: str
    user_name: NotRequired[str]
    transfer_amount: int
    transfer_remark: str
    user_recv_perception: NotRequired[str]
    transfer_scene_report_infos: list[TransferSceneReportInfo]
    authorization_id: NotRequired[str]
    out_authorization_no: NotRequired[str]


class TransferReceiptParams(TypedDict):
    """TransferReceiptParams 请求字段.

    Attributes:
        out_bill_no: 商户转账单号。与 transfer_bill_no 必须且只能选一项。
        transfer_bill_no: 微信转账单号。与 out_bill_no 必须且只能选一项，最多 64 个字符。
    """

    out_bill_no: NotRequired[str]
    transfer_bill_no: NotRequired[str]


class TransferGetByOutBillNoParams(TypedDict):
    """TransferGetByOutBillNoParams 请求字段.

    Attributes:
        out_bill_no: 商户转账单号。必填。
    """

    out_bill_no: str


class TransferGetByTransferBillNoParams(TypedDict):
    """TransferGetByTransferBillNoParams 请求字段.

    Attributes:
        transfer_bill_no: 微信转账单号。必填，最多 64 个字符。
    """

    transfer_bill_no: str


class TransferCreateAuthorizedByAuthorizationIdParams(TypedDict):
    """TransferCreateAuthorizedByAuthorizationIdParams 请求字段.

    Attributes:
        out_bill_no: 商户系统内唯一，仅含数字和大小写字母，最长 32 位。提交结果不明时用原号查询。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        user_name: 收款人真实姓名，传入明文。转账金额低于 30 分时禁止填写，达到 200000 分时必须填写。由 SDK 按接口要求加密。
        transfer_amount: 商家转账金额，单位为分。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填。
        transfer_scene_report_infos: 转账场景要求的报备信息列表。必填。
        authorization_id: 微信免确认收款授权单号。授权成功后请和商户侧授权单号一起保存。必填，最多 32 个字符。
    """

    out_bill_no: str
    transfer_scene_id: str
    user_name: NotRequired[str]
    transfer_amount: int
    transfer_remark: str
    user_recv_perception: NotRequired[str]
    transfer_scene_report_infos: list[TransferSceneReportInfo]
    authorization_id: str


class TransferCreateAuthorizedByOutAuthorizationNoParams(TypedDict):
    """TransferCreateAuthorizedByOutAuthorizationNoParams 请求字段.

    Attributes:
        out_bill_no: 商户系统内唯一，仅含数字和大小写字母，最长 32 位。提交结果不明时用原号查询。必填。
        transfer_scene_id: 使用已开通的商家转账场景 ID。必填，最多 36 个字符。
        user_name: 收款人真实姓名，传入明文。转账金额低于 30 分时禁止填写，达到 200000 分时必须填写。由 SDK 按接口要求加密。
        transfer_amount: 商家转账金额，单位为分。必填。
        transfer_remark: 收款人可见的转账备注，用于说明款项用途。必填，最多 32 个字符。
        user_recv_perception: 用户收款时展示的款项用途，应符合已开通场景的要求。选填。
        transfer_scene_report_infos: 转账场景要求的报备信息列表。必填。
        out_authorization_no: 商户侧授权单号，同一用户账户仅应关联一个生效中的授权。必填，最多 32 个字符。
    """

    out_bill_no: str
    transfer_scene_id: str
    user_name: NotRequired[str]
    transfer_amount: int
    transfer_remark: str
    user_recv_perception: NotRequired[str]
    transfer_scene_report_infos: list[TransferSceneReportInfo]
    out_authorization_no: str


class TransferReceiptByOutBillNoParams(TypedDict):
    """TransferReceiptByOutBillNoParams 请求字段.

    Attributes:
        out_bill_no: 商户转账单号。必填。
    """

    out_bill_no: str


class TransferReceiptByTransferBillNoParams(TypedDict):
    """TransferReceiptByTransferBillNoParams 请求字段.

    Attributes:
        transfer_bill_no: 微信转账单号。必填，最多 64 个字符。
    """

    transfer_bill_no: str


for _model in (
    TransferGetParams,
    TransferSceneReportInfo,
    TransferReceiveStyle,
    TransferCreateParams,
    TransferCancelParams,
    TransferAuthorizationInfo,
    TransferCreateWithAuthorizationParams,
    TransferAuthorizationScene,
    TransferAuthorizationCreateParams,
    TransferAuthorizationCloseParams,
    TransferAuthorizationGetParams,
    TransferCreateAuthorizedParams,
    TransferReceiptParams,
    TransferGetByOutBillNoParams,
    TransferGetByTransferBillNoParams,
    TransferCreateAuthorizedByAuthorizationIdParams,
    TransferCreateAuthorizedByOutAuthorizationNoParams,
    TransferReceiptByOutBillNoParams,
    TransferReceiptByTransferBillNoParams,
):
    _model.__module__ = f"{__package__}.requests"
