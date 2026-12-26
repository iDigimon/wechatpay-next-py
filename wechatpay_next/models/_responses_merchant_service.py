"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class ComplaintOrder(Response):
    """ComplaintOrder 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 64 个字符。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返，最多 64 个字符。
        amount: 关联订单金额，单位为分。必返。
    """

    transaction_id: str
    out_trade_no: str
    amount: int


class ComplaintEvidence(Response):
    """ComplaintEvidence 响应字段.

    Attributes:
        media_type: 投诉凭证的媒体类型。必返。
        media_url: 图片凭证的请求地址。仅用官方地址中的媒体标识调用投诉图片下载接口。必返，每项最多 512 个字符。
    """

    media_type: str
    media_url: list[str]


class ComplaintServiceOrder(Response):
    """ComplaintServiceOrder 响应字段.

    Attributes:
        order_id: 投诉关联的微信支付服务订单号。可省略，最多 128 个字符。
        out_order_no: 投诉关联的商户服务订单号。可省略，最多 128 个字符。
        state: 发起投诉时的服务订单状态，不随业务进程更新。可省略。
    """

    order_id: Optional[str] = None
    out_order_no: Optional[str] = None
    state: Optional[str] = None


class ComplaintReturnAddress(Response):
    """ComplaintReturnAddress 响应字段.

    Attributes:
        return_address: 用户归还共享充电宝的地址。可省略，最多 256 个字符。
        longitude: 地理位置的经度。可省略，最多 32 个字符。
        latitude: 地理位置的纬度。可省略，最多 32 个字符。
    """

    return_address: Optional[str] = None
    longitude: Optional[str] = None
    latitude: Optional[str] = None


class ComplaintSharePower(Response):
    """ComplaintSharePower 响应字段.

    Attributes:
        return_time: 共享充电宝归还时间。可省略。
        return_address_info: 共享充电宝归还地址及坐标。可省略。
        is_returned_to_same_machine: 是否在借出设备所在机柜归还。可省略。
    """

    return_time: Optional[str] = None
    return_address_info: Optional[ComplaintReturnAddress] = None
    is_returned_to_same_machine: Optional[bool] = None


class ComplaintAdditionalInfo(Response):
    """ComplaintAdditionalInfo 响应字段.

    Attributes:
        type: 投诉补充信息对应的业务类型。可省略。
        share_power_info: 共享充电宝投诉关联的归还信息。可省略。
    """

    type: Optional[str] = None
    share_power_info: Optional[ComplaintSharePower] = None


class ComplaintSummary(Response):
    """ComplaintSummary 响应字段.

    Attributes:
        complaint_id: 微信支付分配的投诉单号。必返。
        complaint_time: 用户发起投诉的时间。必返。
        complaint_detail: 用户提交的投诉内容，注意保护个人信息。必返，最多 300 个字符。
        complaint_state: PENDING 待处理，PROCESSING 处理中，PROCESSED 已处理完成。其他状态需核实。必返，最多 30 个字符。
        payer_phone: 投诉人联系方式。通过验签和商户归属校验后由 SDK 解密，禁止记录。可省略，最多 512 个字符。
        complaint_order_info: 用户投诉涉及的支付订单列表。可省略。
        complaint_full_refunded: 投诉关联的订单是否已全部退款。必返。
        incoming_user_response: 用户是否有新回复待处理。必返。
        user_complaint_times: 用户对该投诉单的累计投诉次数，含首次投诉。必返。
        complaint_media_list: 用户提交的投诉凭证列表。可省略。
        problem_description: 投诉涉及的问题描述。必返，最多 256 个字符。
        problem_type: REFUND 申请退款，SERVICE_NOT_WORK 服务权益未生效，OTHERS 其他类型。可省略。
        apply_refund_amount: 仅申请退款时有值，单位为分。可省略。
        user_tag_list: TRUSTED 表示满足极速退款条件，HIGH_RISK 表示高风险投诉。可省略。
        service_order_info: 投诉关联的服务订单列表。可省略。
        additional_info: 特定行业投诉的补充信息。可省略。
        in_platform_service: 平台协助期间，商户发出的留言用户不可见。可省略。
        need_immediate_service: 是否需要即时服务。可省略。
        is_agent_mode: 投诉是否针对商家智能体提供的服务。可省略。
    """

    complaint_id: str
    complaint_time: str
    complaint_detail: str
    complaint_state: str
    payer_phone: Optional[str] = None
    complaint_order_info: Optional[list[ComplaintOrder]] = None
    complaint_full_refunded: bool
    incoming_user_response: bool
    user_complaint_times: int
    complaint_media_list: Optional[list[ComplaintEvidence]] = None
    problem_description: str
    problem_type: Optional[str] = None
    apply_refund_amount: Optional[int] = None
    user_tag_list: Optional[list[str]] = None
    service_order_info: Optional[list[ComplaintServiceOrder]] = None
    additional_info: Optional[ComplaintAdditionalInfo] = None
    in_platform_service: Optional[bool] = None
    need_immediate_service: Optional[bool] = None
    is_agent_mode: Optional[bool] = None


class PartnerComplaintSummary(Response):
    """PartnerComplaintSummary 响应字段.

    Attributes:
        complaint_id: 微信支付分配的投诉单号。必返。
        complaint_time: 用户发起投诉的时间。必返。
        complaint_detail: 用户提交的投诉内容，注意保护个人信息。必返，最多 300 个字符。
        complaint_state: PENDING 待处理，PROCESSING 处理中，PROCESSED 已处理完成。其他状态需核实。必返，最多 30 个字符。
        payer_phone: 投诉人联系方式。通过验签和商户归属校验后由 SDK 解密，禁止记录。可省略，最多 512 个字符。
        complaint_order_info: 用户投诉涉及的支付订单列表。可省略。
        complaint_full_refunded: 投诉关联的订单是否已全部退款。必返。
        incoming_user_response: 用户是否有新回复待处理。必返。
        user_complaint_times: 用户对该投诉单的累计投诉次数，含首次投诉。必返。
        complaint_media_list: 用户提交的投诉凭证列表。可省略。
        problem_description: 投诉涉及的问题描述。必返，最多 256 个字符。
        problem_type: REFUND 申请退款，SERVICE_NOT_WORK 服务权益未生效，OTHERS 其他类型。可省略。
        apply_refund_amount: 仅申请退款时有值，单位为分。可省略。
        user_tag_list: TRUSTED 表示满足极速退款条件，HIGH_RISK 表示高风险投诉。可省略。
        service_order_info: 投诉关联的服务订单列表。可省略。
        additional_info: 特定行业投诉的补充信息。可省略。
        in_platform_service: 平台协助期间，商户发出的留言用户不可见。可省略。
        need_immediate_service: 是否需要即时服务。可省略。
        is_agent_mode: 投诉是否针对商家智能体提供的服务。可省略。
        complainted_mchid: 该投诉所属的子商户号，请与可信业务记录核对。必返。
    """

    complaint_id: str
    complaint_time: str
    complaint_detail: str
    complaint_state: str
    payer_phone: Optional[str] = None
    complaint_order_info: Optional[list[ComplaintOrder]] = None
    complaint_full_refunded: bool
    incoming_user_response: bool
    user_complaint_times: int
    complaint_media_list: Optional[list[ComplaintEvidence]] = None
    problem_description: str
    problem_type: Optional[str] = None
    apply_refund_amount: Optional[int] = None
    user_tag_list: Optional[list[str]] = None
    service_order_info: Optional[list[ComplaintServiceOrder]] = None
    additional_info: Optional[ComplaintAdditionalInfo] = None
    in_platform_service: Optional[bool] = None
    need_immediate_service: Optional[bool] = None
    is_agent_mode: Optional[bool] = None
    complainted_mchid: str


class Complaint(Response):
    """Complaint 响应字段.

    Attributes:
        complaint_id: 微信支付分配的投诉单号。必返。
        complaint_time: 用户发起投诉的时间。必返。
        complaint_detail: 用户提交的投诉内容，注意保护个人信息。必返，最多 300 个字符。
        complaint_state: PENDING 待处理，PROCESSING 处理中，PROCESSED 已处理完成。其他状态需核实。必返，最多 30 个字符。
        payer_phone: 投诉人联系方式。通过验签和商户归属校验后由 SDK 解密，禁止记录。可省略，最多 512 个字符。
        complaint_order_info: 用户投诉涉及的支付订单列表。可省略。
        complaint_full_refunded: 投诉关联的订单是否已全部退款。必返。
        incoming_user_response: 用户是否有新回复待处理。必返。
        user_complaint_times: 用户对该投诉单的累计投诉次数，含首次投诉。必返。
        complaint_media_list: 用户提交的投诉凭证列表。可省略。
        problem_description: 投诉涉及的问题描述。必返，最多 256 个字符。
        problem_type: REFUND 申请退款，SERVICE_NOT_WORK 服务权益未生效，OTHERS 其他类型。可省略。
        apply_refund_amount: 仅申请退款时有值，单位为分。可省略。
        user_tag_list: TRUSTED 表示满足极速退款条件，HIGH_RISK 表示高风险投诉。可省略。
        service_order_info: 投诉关联的服务订单列表。可省略。
        additional_info: 特定行业投诉的补充信息。可省略。
        in_platform_service: 平台协助期间，商户发出的留言用户不可见。可省略。
        need_immediate_service: 是否需要即时服务。可省略。
        is_agent_mode: 投诉是否针对商家智能体提供的服务。可省略。
        payer_openid: 付款人在对应应用下的 OpenID。可省略，最多 128 个字符。
    """

    complaint_id: str
    complaint_time: str
    complaint_detail: str
    complaint_state: str
    payer_phone: Optional[str] = None
    complaint_order_info: Optional[list[ComplaintOrder]] = None
    complaint_full_refunded: bool
    incoming_user_response: bool
    user_complaint_times: int
    complaint_media_list: Optional[list[ComplaintEvidence]] = None
    problem_description: str
    problem_type: Optional[str] = None
    apply_refund_amount: Optional[int] = None
    user_tag_list: Optional[list[str]] = None
    service_order_info: Optional[list[ComplaintServiceOrder]] = None
    additional_info: Optional[ComplaintAdditionalInfo] = None
    in_platform_service: Optional[bool] = None
    need_immediate_service: Optional[bool] = None
    is_agent_mode: Optional[bool] = None
    payer_openid: Optional[str] = None


class PartnerComplaint(Response):
    """PartnerComplaint 响应字段.

    Attributes:
        complaint_id: 微信支付分配的投诉单号。必返。
        complaint_time: 用户发起投诉的时间。必返。
        complaint_detail: 用户提交的投诉内容，注意保护个人信息。必返，最多 300 个字符。
        complaint_state: PENDING 待处理，PROCESSING 处理中，PROCESSED 已处理完成。其他状态需核实。必返，最多 30 个字符。
        payer_phone: 投诉人联系方式。通过验签和商户归属校验后由 SDK 解密，禁止记录。可省略，最多 512 个字符。
        complaint_order_info: 用户投诉涉及的支付订单列表。可省略。
        complaint_full_refunded: 投诉关联的订单是否已全部退款。必返。
        incoming_user_response: 用户是否有新回复待处理。必返。
        user_complaint_times: 用户对该投诉单的累计投诉次数，含首次投诉。必返。
        complaint_media_list: 用户提交的投诉凭证列表。可省略。
        problem_description: 投诉涉及的问题描述。必返，最多 256 个字符。
        problem_type: REFUND 申请退款，SERVICE_NOT_WORK 服务权益未生效，OTHERS 其他类型。可省略。
        apply_refund_amount: 仅申请退款时有值，单位为分。可省略。
        user_tag_list: TRUSTED 表示满足极速退款条件，HIGH_RISK 表示高风险投诉。可省略。
        service_order_info: 投诉关联的服务订单列表。可省略。
        additional_info: 特定行业投诉的补充信息。可省略。
        in_platform_service: 平台协助期间，商户发出的留言用户不可见。可省略。
        need_immediate_service: 是否需要即时服务。可省略。
        is_agent_mode: 投诉是否针对商家智能体提供的服务。可省略。
        complainted_mchid: 该投诉所属的子商户号，请与可信业务记录核对。必返。
        payer_openid: 付款人在对应应用下的 OpenID。可省略，最多 128 个字符。
    """

    complaint_id: str
    complaint_time: str
    complaint_detail: str
    complaint_state: str
    payer_phone: Optional[str] = None
    complaint_order_info: Optional[list[ComplaintOrder]] = None
    complaint_full_refunded: bool
    incoming_user_response: bool
    user_complaint_times: int
    complaint_media_list: Optional[list[ComplaintEvidence]] = None
    problem_description: str
    problem_type: Optional[str] = None
    apply_refund_amount: Optional[int] = None
    user_tag_list: Optional[list[str]] = None
    service_order_info: Optional[list[ComplaintServiceOrder]] = None
    additional_info: Optional[ComplaintAdditionalInfo] = None
    in_platform_service: Optional[bool] = None
    need_immediate_service: Optional[bool] = None
    is_agent_mode: Optional[bool] = None
    complainted_mchid: str
    payer_openid: Optional[str] = None


class ComplaintList(Response):
    """ComplaintList 响应字段.

    Attributes:
        limit: 每页最多返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        total_count: 总条数，通常仅在 offset 为 0 时返回。可省略。
        data: 当前页的业务记录列表。可省略。
    """

    limit: int
    offset: int
    total_count: Optional[int] = None
    data: Optional[list[ComplaintSummary]] = None


class PartnerComplaintList(Response):
    """PartnerComplaintList 响应字段.

    Attributes:
        limit: 每页最多返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        total_count: 总条数，通常仅在 offset 为 0 时返回。可省略。
        data: 当前页的业务记录列表。可省略。
    """

    limit: int
    offset: int
    total_count: Optional[int] = None
    data: Optional[list[PartnerComplaintSummary]] = None


class ComplaintHistoryText(Response):
    """ComplaintHistoryText 响应字段.

    Attributes:
        text: 消息中展示的文字。可省略。
        color: 消息文字的颜色样式。可省略。
        is_bold: 是否加粗显示文字。可省略。
    """

    text: Optional[str] = None
    color: Optional[str] = None
    is_bold: Optional[bool] = None


class ComplaintHistoryImage(Response):
    """ComplaintHistoryImage 响应字段.

    Attributes:
        media_id: 投诉图片凭证的媒体标识。可省略。
        image_style_type: 消息图片的宽窄样式。可省略。
    """

    media_id: Optional[str] = None
    image_style_type: Optional[str] = None


class ComplaintHistoryMiniProgram(Response):
    """ComplaintHistoryMiniProgram 响应字段.

    Attributes:
        appid: 目标小程序的 AppID。可省略。
        path: 小程序内的目标页面路径。可省略。
    """

    appid: Optional[str] = None
    path: Optional[str] = None


class ComplaintHistoryMessageInfo(Response):
    """ComplaintHistoryMessageInfo 响应字段.

    Attributes:
        content: 用户点击后发送的消息正文。必返。
        custom_data: 随消息传递的商户自定义数据。可省略。
    """

    content: str
    custom_data: Optional[str] = None


class ComplaintHistoryAction(Response):
    """ComplaintHistoryAction 响应字段.

    Attributes:
        action_type: 用户点击后执行的操作类型。可省略。
        jump_url: 点击后打开的网页地址。可省略。
        mini_program_jump_info: 跳转小程序所需的应用标识和页面路径。可省略。
        message_info: 点击控件后发送的消息信息。可省略。
        action_id: 商户定义的交互动作标识。可省略。
    """

    action_type: Optional[str] = None
    jump_url: Optional[str] = None
    mini_program_jump_info: Optional[ComplaintHistoryMiniProgram] = None
    message_info: Optional[ComplaintHistoryMessageInfo] = None
    action_id: Optional[str] = None


class ComplaintHistoryInvalidInfo(Response):
    """ComplaintHistoryInvalidInfo 响应字段.

    Attributes:
        expired_time: 该交互控件的失效时间。可省略。
        multi_clickable: 是否允许用户重复点击。可省略。
    """

    expired_time: Optional[str] = None
    multi_clickable: Optional[bool] = None


class ComplaintHistoryControl(Response):
    """ComplaintHistoryControl 响应字段.

    Attributes:
        text: 消息中展示的文字。可省略。
        action: 点击控件后执行的动作。可省略。
        invalid_info: 控件的失效及重复点击规则。可省略。
    """

    text: Optional[str] = None
    action: Optional[ComplaintHistoryAction] = None
    invalid_info: Optional[ComplaintHistoryInvalidInfo] = None


class ComplaintHistoryFAQ(Response):
    """ComplaintHistoryFAQ 响应字段.

    Attributes:
        faq_id: 常见问题的唯一标识。可省略。
        faq_title: 用户可见的问题标题。可省略。
        action: 点击控件后执行的动作。可省略。
    """

    faq_id: Optional[str] = None
    faq_title: Optional[str] = None
    action: Optional[ComplaintHistoryAction] = None


class ComplaintHistoryFAQList(Response):
    """ComplaintHistoryFAQList 响应字段.

    Attributes:
        faqs: 常见问题及对应操作列表。可省略。
    """

    faqs: Optional[list[ComplaintHistoryFAQ]] = None


class ComplaintHistoryButton(Response):
    """ComplaintHistoryButton 响应字段.

    Attributes:
        text: 消息中展示的文字。可省略。
        action: 点击控件后执行的动作。可省略。
    """

    text: Optional[str] = None
    action: Optional[ComplaintHistoryAction] = None


class ComplaintHistoryButtonGroup(Response):
    """ComplaintHistoryButtonGroup 响应字段.

    Attributes:
        buttons: 同组按钮的配置列表。可省略。
        button_layout: 按钮组的横向或纵向排列方式。可省略。
        invalid_info: 控件的失效及重复点击规则。可省略。
    """

    buttons: Optional[list[ComplaintHistoryButton]] = None
    button_layout: Optional[str] = None
    invalid_info: Optional[ComplaintHistoryInvalidInfo] = None


class ComplaintHistoryBlock(Response):
    """ComplaintHistoryBlock 响应字段.

    Attributes:
        type: 投诉协商消息中该内容块的类型。可省略。
        text: 消息中展示的文字。可省略。
        image: 消息中的图片内容。可省略。
        link: 消息中的可点击链接及其动作。可省略。
        faq_list: 消息中的常见问题列表。可省略。
        button: 消息中的操作按钮。可省略。
        button_group: 消息中的一组操作按钮。可省略。
    """

    type: Optional[str] = None
    text: Optional[ComplaintHistoryText] = None
    image: Optional[ComplaintHistoryImage] = None
    link: Optional[ComplaintHistoryControl] = None
    faq_list: Optional[ComplaintHistoryFAQList] = None
    button: Optional[ComplaintHistoryControl] = None
    button_group: Optional[ComplaintHistoryButtonGroup] = None


class ComplaintHistoryMessage(Response):
    """ComplaintHistoryMessage 响应字段.

    Attributes:
        blocks: 组成协商消息的内容块列表。可省略。
        sender_identity: 协商消息发送方的身份。可省略。
        custom_data: 随消息传递的商户自定义数据。可省略，最多 4096 个字符。
    """

    blocks: Optional[list[ComplaintHistoryBlock]] = None
    sender_identity: Optional[str] = None
    custom_data: Optional[str] = None


class ComplaintHistoryClick(Response):
    """ComplaintHistoryClick 响应字段.

    Attributes:
        message_content: 触发操作时发送的消息内容。可省略，最多 1024 个字符。
        action_id: 商户定义的交互动作标识。可省略，最多 4096 个字符。
        clicked_log_id: 触发点击的原消息操作流水号。可省略，最多 128 个字符。
    """

    message_content: Optional[str] = None
    action_id: Optional[str] = None
    clicked_log_id: Optional[str] = None


class ComplaintHistoryEntry(Response):
    """ComplaintHistoryEntry 响应字段.

    Attributes:
        log_id: 本条记录的操作流水号。必返，最多 64 个字符。
        operator: 本次投诉处理操作的执行方。必返，最多 64 个字符。
        operate_time: 投诉处理操作发生的时间。必返。
        operate_type: 协商动作。保留未知类型，处理前核对业务规则。必返。
        operate_details: 本次投诉处理操作的详细说明。可省略，最多 500 个字符。
        image_list: @deprecated 旧版图片字段，请优先使用 complaint_media_list。可省略。
        complaint_media_list: 该次协商记录的凭证对象。投诉详情和列表中的同名字段为数组。可省略。
        user_appy_platform_service_reason: @deprecated 用户申请平台协助原因。可省略。
        user_appy_platform_service_reason_description: @deprecated 申请平台协助的原因描述。可省略。
        normal_message: 商户通过即时服务接口发送的消息。可省略。
        click_message: 用户点击即时服务消息后的回复内容。可省略。
    """

    log_id: str
    operator: str
    operate_time: str
    operate_type: str
    operate_details: Optional[str] = None
    image_list: Optional[list[str]] = None
    complaint_media_list: Optional[ComplaintEvidence] = None
    user_appy_platform_service_reason: Optional[str] = None
    user_appy_platform_service_reason_description: Optional[str] = None
    normal_message: Optional[ComplaintHistoryMessage] = None
    click_message: Optional[ComplaintHistoryClick] = None


class ComplaintHistory(Response):
    """ComplaintHistory 响应字段.

    Attributes:
        limit: 每页最多返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        total_count: 总条数，通常仅在 offset 为 0 时返回。可省略。
        data: 当前页的业务记录列表。可省略。
    """

    limit: int
    offset: int
    total_count: Optional[int] = None
    data: Optional[list[ComplaintHistoryEntry]] = None


class ComplaintNotificationAddress(Response):
    """ComplaintNotificationAddress 响应字段.

    Attributes:
        mchid: 创建回调地址的商户号或合作伙伴号，应与签名身份一致。必返。
        url: 已登记的 HTTPS 投诉通知地址。必返，最多 255 个字符。
    """

    mchid: str
    url: str


class ComplaintImmediateResponse(Response):
    """ComplaintImmediateResponse 响应字段.

    Attributes:
        log_id: 回复操作流水号，与投诉单协商历史的 log_id 对应。必返，最多 64 个字符。
    """

    log_id: str


class ComplaintImageUploaded(Response):
    """ComplaintImageUploaded 响应字段.

    Attributes:
        media_id: 微信支付返回的反馈图片标识，用于投诉回复或退款审批凭证。必返。
    """

    media_id: str


for _model in (
    ComplaintOrder,
    ComplaintEvidence,
    ComplaintServiceOrder,
    ComplaintReturnAddress,
    ComplaintSharePower,
    ComplaintAdditionalInfo,
    ComplaintSummary,
    PartnerComplaintSummary,
    Complaint,
    PartnerComplaint,
    ComplaintList,
    PartnerComplaintList,
    ComplaintHistoryText,
    ComplaintHistoryImage,
    ComplaintHistoryMiniProgram,
    ComplaintHistoryMessageInfo,
    ComplaintHistoryAction,
    ComplaintHistoryInvalidInfo,
    ComplaintHistoryControl,
    ComplaintHistoryFAQ,
    ComplaintHistoryFAQList,
    ComplaintHistoryButton,
    ComplaintHistoryButtonGroup,
    ComplaintHistoryBlock,
    ComplaintHistoryMessage,
    ComplaintHistoryClick,
    ComplaintHistoryEntry,
    ComplaintHistory,
    ComplaintNotificationAddress,
    ComplaintImmediateResponse,
    ComplaintImageUploaded,
):
    _model.__module__ = f"{__package__}.responses"
