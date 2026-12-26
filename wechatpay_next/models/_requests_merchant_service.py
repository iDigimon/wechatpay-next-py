"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class ComplaintListParams(TypedDict):
    """ComplaintListParams 请求字段.

    Attributes:
        limit: 每页 1 至 50 条。选填。
        offset: 从 0 开始的查询位置。选填。
        begin_date: 投诉发生的开始日期，格式 YYYY-MM-DD。必填，最多 10 个字符。
        end_date: 投诉发生的结束日期，日期跨度不超过 30 天。必填，最多 10 个字符。
        complainted_mchid: 合作伙伴查询指定子商户时填写，省略时查询全部。直连仅可填自己的商户号。选填。
    """

    limit: NotRequired[int]
    offset: NotRequired[int]
    begin_date: str
    end_date: str
    complainted_mchid: NotRequired[str]


class ComplaintGetParams(TypedDict):
    """ComplaintGetParams 请求字段.

    Attributes:
        complaint_id: 投诉单号。按可信商户记录选择，不接受商户号作为查询参数。必填。
    """

    complaint_id: str


class ComplaintHistoryParams(TypedDict):
    """ComplaintHistoryParams 请求字段.

    Attributes:
        complaint_id: 投诉单号。按可信商户记录选择，不接受商户号作为查询参数。必填。
        limit: 每页 1 至 300 条。选填。
        offset: 从 0 开始的查询位置。选填。
    """

    complaint_id: str
    limit: NotRequired[int]
    offset: NotRequired[int]


class ComplaintNotificationAddressParams(TypedDict):
    """ComplaintNotificationAddressParams 请求字段.

    Attributes:
        url: 由服务端配置的 HTTPS 地址，最长 255 个字符。合作伙伴会收到名下所有子商户的投诉通知。必填，最多 255 个字符。
    """

    url: str


class ComplaintNotificationEmptyParams(TypedDict):
    """ComplaintNotificationEmptyParams 请求字段."""


class ComplaintCompleteParams(TypedDict):
    """ComplaintCompleteParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        complainted_mchid: 被诉商户号。直连传当前商户号，合作伙伴按投诉详情传子商户号。必填。
    """

    complaint_id: str
    complainted_mchid: str


class ComplaintMiniProgram(TypedDict):
    """ComplaintMiniProgram 请求字段.

    Attributes:
        appid: 目标小程序的 AppID。必填。
        path: 小程序内的目标页面路径。必填。
        text: 消息中展示的文字。必填。
    """

    appid: str
    path: str
    text: str


class ComplaintRespondParams(TypedDict):
    """ComplaintRespondParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        complainted_mchid: 被诉商户号。直连传当前商户号，合作伙伴按投诉详情传子商户号。必填。
        response_content: 具体处理方案，最多 500 个字符。首次回复后，待处理投诉进入处理中。必填。
        response_images: 最多 4 个投诉图片上传返回的 media_id。选填。
        jump_url: HTTPS 客诉处理链接。与 jump_url_text 一起传入，仅对已开通商户生效。选填，最多 512 个字符。
        jump_url_text: 与 jump_url 成对传入，最多 10 个字符。选填。
        mini_program_jump_info: 跳转到商户客诉处理小程序，需开通对应权限。选填。
    """

    complaint_id: str
    complainted_mchid: str
    response_content: str
    response_images: NotRequired[list[str]]
    jump_url: NotRequired[str]
    jump_url_text: NotRequired[str]
    mini_program_jump_info: NotRequired[ComplaintMiniProgram]


class ComplaintUpdateRefundProgressParams(TypedDict):
    """ComplaintUpdateRefundProgressParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        launch_refund_day: 同意退款时必填，预计多少个工作日内发起退款，0 表示当天。与 reject_reason 必须且只能选一项。
        reject_reason: 拒绝退款时必填，最多 200 个字符。与 launch_refund_day 必须且只能选一项。
        reject_media_list: 仅拒绝时可提供，最多 4 个投诉举证图片的 media_id。选填。
        remark: 给微信支付客服的备注，最多 200 个字符。选填。
        action: 仅适用于申请退款的投诉。同意退款后还须单独发起原路退款。必填。
    """

    complaint_id: str
    launch_refund_day: NotRequired[int]
    reject_reason: NotRequired[str]
    reject_media_list: NotRequired[list[str]]
    remark: NotRequired[str]
    action: Literal["APPROVE", "REJECT"]


class ComplaintMessageText(TypedDict):
    """ComplaintMessageText 请求字段.

    Attributes:
        text: 消息中展示的文字。必填。
        color: 消息文字的颜色样式。选填。
        is_bold: 是否加粗显示文字。选填。
    """

    text: str
    color: NotRequired[Literal["DEFAULT", "SECONDARY"]]
    is_bold: NotRequired[bool]


class ComplaintMessageImage(TypedDict):
    """ComplaintMessageImage 请求字段.

    Attributes:
        media_id: 调用本客户端投诉图片上传接口返回的标识。必填。
        image_style_type: 消息图片的宽窄样式。选填。
    """

    media_id: str
    image_style_type: NotRequired[
        Literal["IMAGE_STYLE_TYPE_NARROW", "IMAGE_STYLE_TYPE_WIDE"]
    ]


class ComplaintMessageMiniProgram(TypedDict):
    """ComplaintMessageMiniProgram 请求字段.

    Attributes:
        appid: 目标小程序的 AppID。必填。
        path: 小程序内的目标页面路径。必填。
    """

    appid: str
    path: str


class ComplaintMessageInfo(TypedDict):
    """ComplaintMessageInfo 请求字段.

    Attributes:
        content: 用户点击后发送的消息正文。必填。
        custom_data: 随消息传递的商户自定义数据。选填。
    """

    content: str
    custom_data: NotRequired[str]


class ComplaintMessageAction(TypedDict):
    """ComplaintMessageAction 请求字段.

    Attributes:
        action_id: 商户定义的交互动作标识。选填。
        jump_url: 点击后打开的网页地址。与 message_info、mini_program_jump_info 必须且只能选一项。
        mini_program_jump_info: 跳转小程序所需的应用标识和页面路径。与 message_info、jump_url 必须且只能选一项。
        message_info: 点击控件后发送的消息信息。与 jump_url、mini_program_jump_info 必须且只能选一项。
        action_type: 用户点击时发送消息、打开链接或跳转小程序，传入对应的动作内容。必填。
    """

    action_id: NotRequired[str]
    jump_url: NotRequired[str]
    mini_program_jump_info: NotRequired[ComplaintMessageMiniProgram]
    message_info: NotRequired[ComplaintMessageInfo]
    action_type: Literal[
        "ACTION_TYPE_SEND_MESSAGE",
        "ACTION_TYPE_JUMP_URL",
        "ACTION_TYPE_JUMP_MINI_PROGRAM",
    ]


class ComplaintMessageInvalidInfo(TypedDict):
    """ComplaintMessageInvalidInfo 请求字段.

    Attributes:
        expired_time: 失效时间，采用 RFC 3339 格式。选填。
        multi_clickable: 是否允许用户重复点击。选填。
    """

    expired_time: NotRequired[str]
    multi_clickable: NotRequired[bool]


class ComplaintMessageButton(TypedDict):
    """ComplaintMessageButton 请求字段.

    Attributes:
        text: 消息中展示的文字。必填。
        action: 点击控件后执行的动作。必填。
    """

    text: str
    action: ComplaintMessageAction


class ComplaintMessageControl(TypedDict):
    """ComplaintMessageControl 请求字段.

    Attributes:
        text: 消息中展示的文字。必填。
        action: 点击控件后执行的动作。必填。
        invalid_info: 控件的失效及重复点击规则。选填。
    """

    text: str
    action: ComplaintMessageAction
    invalid_info: NotRequired[ComplaintMessageInvalidInfo]


class ComplaintMessageFaq(TypedDict):
    """ComplaintMessageFaq 请求字段.

    Attributes:
        faq_id: 常见问题的唯一标识。选填。
        faq_title: 用户可见的问题标题。必填。
        action: 点击控件后执行的动作。必填。
    """

    faq_id: NotRequired[str]
    faq_title: str
    action: ComplaintMessageAction


class ComplaintMessageFaqList(TypedDict):
    """ComplaintMessageFaqList 请求字段.

    Attributes:
        faqs: 常见问题及对应操作列表。必填。
    """

    faqs: list[ComplaintMessageFaq]


class ComplaintMessageButtonGroup(TypedDict):
    """ComplaintMessageButtonGroup 请求字段.

    Attributes:
        buttons: 同组按钮的配置列表。必填。
        button_layout: 按钮组的横向或纵向排列方式。选填。
        invalid_info: 控件的失效及重复点击规则。选填。
    """

    buttons: list[ComplaintMessageButton]
    button_layout: NotRequired[
        Literal["LAYOUT_HORIZONTAL", "LAYOUT_VERTICAL", "LAYOUT_UNKNOWN"]
    ]
    invalid_info: NotRequired[ComplaintMessageInvalidInfo]


class ComplaintMessageBlock(TypedDict):
    """ComplaintMessageBlock 请求字段.

    Attributes:
        text: 消息中展示的文字。与 image、link、faq_list、button、button_group 必须且只能选一项。
        image: 消息中的图片内容。与 text、link、faq_list、button、button_group 必须且只能选一项。
        link: 消息中的可点击链接及其动作。与 text、image、faq_list、button、button_group 必须且只能选一项。
        faq_list: 消息中的常见问题列表。与 text、image、link、button、button_group 必须且只能选一项。
        button: 消息中的操作按钮。与 text、image、link、faq_list、button_group 必须且只能选一项。
        button_group: 消息中的一组操作按钮。与 text、image、link、faq_list、button 必须且只能选一项。
        type: 消息块类型，须与提供的消息内容对应。必填。
    """

    text: NotRequired[ComplaintMessageText]
    image: NotRequired[ComplaintMessageImage]
    link: NotRequired[ComplaintMessageControl]
    faq_list: NotRequired[ComplaintMessageFaqList]
    button: NotRequired[ComplaintMessageControl]
    button_group: NotRequired[ComplaintMessageButtonGroup]
    type: Literal["TEXT", "IMAGE", "LINK", "FAQ_LIST", "BUTTON", "BUTTON_GROUP"]


class ComplaintMessage(TypedDict):
    """ComplaintMessage 请求字段.

    Attributes:
        blocks: 按展示顺序组合文本、图片、链接、常见问题、按钮及按钮组。必填。
        sender_identity: MANUAL 人工，MACHINE 机器，UNKNOWN 未知。选填。
        custom_data: 商户自定义的透传信息，最多 4096 个字符。选填。
    """

    blocks: list[ComplaintMessageBlock]
    sender_identity: NotRequired[Literal["UNKNOWN", "MANUAL", "MACHINE"]]
    custom_data: NotRequired[str]


class ComplaintRespondImmediateParams(TypedDict):
    """ComplaintRespondImmediateParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        complainted_mchid: 被诉商户号。直连传当前商户号，合作伙伴按投诉详情传子商户号。必填。
        message: 仅在投诉详情 need_immediate_service 为 true 时使用。必填。
        idempotent_id: 调用前持久化本次回复的唯一标识，最多 128 个字符。同一请求始终使用原标识。必填。
    """

    complaint_id: str
    complainted_mchid: str
    message: ComplaintMessage
    idempotent_id: str


class ComplaintImageUploadParams(TypedDict):
    """ComplaintImageUploadParams 请求字段.

    Attributes:
        filename: 图片文件名，含 JPG、BMP 或 PNG 后缀，不含路径。必填，最多 128 个字符。
        file: 投诉图片原始字节，最大 2 MiB。SDK 计算 SHA-256，按 meta 签名。必填。
    """

    filename: str
    file: bytes


class ComplaintImageDownloadParams(TypedDict):
    """ComplaintImageDownloadParams 请求字段.

    Attributes:
        media_id: 从已核对归属的投诉凭证链接提取的原始标识，最多 256 字符。可使用 complaintImageId 解析。必填。
    """

    media_id: str


class ComplaintUpdateRefundProgressByLaunchRefundDayParams(TypedDict):
    """ComplaintUpdateRefundProgressByLaunchRefundDayParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        reject_media_list: 仅拒绝时可提供，最多 4 个投诉举证图片的 media_id。选填。
        remark: 给微信支付客服的备注，最多 200 个字符。选填。
        action: 仅适用于申请退款的投诉。同意退款后还须单独发起原路退款。必填。
        launch_refund_day: 同意退款时必填，预计多少个工作日内发起退款，0 表示当天。
    """

    complaint_id: str
    reject_media_list: NotRequired[list[str]]
    remark: NotRequired[str]
    action: Literal["APPROVE", "REJECT"]
    launch_refund_day: int


class ComplaintUpdateRefundProgressByRejectReasonParams(TypedDict):
    """ComplaintUpdateRefundProgressByRejectReasonParams 请求字段.

    Attributes:
        complaint_id: 按本地记录核实归属的投诉单号。必填。
        reject_media_list: 仅拒绝时可提供，最多 4 个投诉举证图片的 media_id。选填。
        remark: 给微信支付客服的备注，最多 200 个字符。选填。
        action: 仅适用于申请退款的投诉。同意退款后还须单独发起原路退款。必填。
        reject_reason: 拒绝退款时必填，最多 200 个字符。
    """

    complaint_id: str
    reject_media_list: NotRequired[list[str]]
    remark: NotRequired[str]
    action: Literal["APPROVE", "REJECT"]
    reject_reason: str


for _model in (
    ComplaintListParams,
    ComplaintGetParams,
    ComplaintHistoryParams,
    ComplaintNotificationAddressParams,
    ComplaintNotificationEmptyParams,
    ComplaintCompleteParams,
    ComplaintMiniProgram,
    ComplaintRespondParams,
    ComplaintUpdateRefundProgressParams,
    ComplaintMessageText,
    ComplaintMessageImage,
    ComplaintMessageMiniProgram,
    ComplaintMessageInfo,
    ComplaintMessageAction,
    ComplaintMessageInvalidInfo,
    ComplaintMessageButton,
    ComplaintMessageControl,
    ComplaintMessageFaq,
    ComplaintMessageFaqList,
    ComplaintMessageButtonGroup,
    ComplaintMessageBlock,
    ComplaintMessage,
    ComplaintRespondImmediateParams,
    ComplaintImageUploadParams,
    ComplaintImageDownloadParams,
    ComplaintUpdateRefundProgressByLaunchRefundDayParams,
    ComplaintUpdateRefundProgressByRejectReasonParams,
):
    _model.__module__ = f"{__package__}.requests"
