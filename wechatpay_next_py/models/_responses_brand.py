"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class BrandApplicationReceipt(Response):
    """BrandApplicationReceipt 响应字段.

    Attributes:
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。必返，最多 16 个字符。
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
    """

    applyment_id: str
    business_code: str


class BrandApplication(Response):
    """BrandApplication 响应字段.

    Attributes:
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。必返，最多 20 个字符。
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        applyment_state: 先核对申请单号和业务编号，仅 FINISH 终态可使用品牌 ID。必返。
        applyment_state_desc: 各并行处理阶段的状态说明。必返，最多 30 个字符。
        authorization_confirmation_qr_code: 仅供该申请的管理员微信扫码，勿记录或公开链接。可省略，最多 256 个字符。
        reject_reason: 审核驳回时的原因，按原业务编号修改资料后重新申请。可省略，最多 1024 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。可省略，最多 20 个字符。
    """

    applyment_id: str
    business_code: str
    applyment_state: Literal[
        "APPLYMENT_STATE_UNKNOWN",
        "APPLYMENT_STATE_UNSUBMITTED",
        "APPLYMENT_STATE_WAITING_VALIDATE",
        "APPLYMENT_STATE_WAITING_AUDIT",
        "APPLYMENT_STATE_WAITING_AUTH",
        "APPLYMENT_STATE_OPEN_ACCOUNT",
        "APPLYMENT_STATE_FINISH",
        "APPLYMENT_STATE_AUDIT_REJECTED",
        "APPLYMENT_STATE_CANCELED",
    ]
    applyment_state_desc: str
    authorization_confirmation_qr_code: Optional[str] = None
    reject_reason: Optional[str] = None
    brand_id: Optional[str] = None


class BrandCardPreview(Response):
    """BrandCardPreview 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。必返，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        card_preview_url: 供品牌方核验名片跳转的预览二维码链接，不可泄露。必返，最多 512 个字符。
        url_expired_time: 二维码过期时间，提交发布前可重新申请。必返。
    """

    business_code: str
    applyment_id: str
    brand_id: str
    card_preview_url: str
    url_expired_time: str


class BrandCardPublication(Response):
    """BrandCardPublication 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。必返，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        publish_type: 品牌名片的发布方式。必返。
        scheduled_publish_time: 计划发布品牌名片的时间。可省略。
    """

    business_code: str
    applyment_id: str
    brand_id: str
    publish_type: Literal["IMMEDIATE_PUBLISH", "SCHEDULED_PUBLISH"]
    scheduled_publish_time: Optional[str] = None


class BrandCardCancellation(Response):
    """BrandCardCancellation 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。必返，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        applyment_state: 品牌名片申请单状态。必返。
    """

    business_code: str
    applyment_id: str
    brand_id: str
    applyment_state: Literal["CANCELED"]


class BrandCardConfiguration(Response):
    """BrandCardConfiguration 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。必返，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        applyment_state: 名片发布进度，PUBLISHED 表示已上线。必返。
        scheduled_publish_time: 计划发布品牌名片的时间。可省略。
        reject_reason: 申请或配置被驳回的具体原因。可省略，最多 512 个字符。
        actual_publish_time: 名片实际发布时间。可省略。
    """

    business_code: str
    applyment_id: str
    brand_id: str
    applyment_state: Literal[
        "STATE_UNKNOWN",
        "DRAFTING",
        "AUDITING",
        "AUDIT_REJECTED",
        "PENDING_PUBLISH",
        "PUBLISHED",
        "CANCELED",
    ]
    scheduled_publish_time: Optional[str] = None
    reject_reason: Optional[str] = None
    actual_publish_time: Optional[str] = None


class BrandCardLinkCreated(Response):
    """BrandCardLinkCreated 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        payment_scene: 交易连接品牌名片的支付场景。必返。
        appid: 连接商家名片的交易应用 AppID。可省略，最多 50 个字符。
        card_link_mchid: 连接品牌名片的交易商户号。可省略，最多 20 个字符。
        service_id: 连接品牌名片的支付分服务 ID。可省略，最多 50 个字符。
    """

    business_code: str
    brand_id: str
    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid: Optional[str] = None
    card_link_mchid: Optional[str] = None
    service_id: Optional[str] = None


class BrandCardLinkUnbound(Response):
    """BrandCardLinkUnbound 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        payment_scene: 交易连接品牌名片的支付场景。必返。
        appid: 连接商家名片的交易应用 AppID。可省略，最多 50 个字符。
        card_link_mchid: 连接品牌名片的交易商户号。可省略，最多 20 个字符。
        service_id: 连接品牌名片的支付分服务 ID。可省略，最多 50 个字符。
    """

    brand_id: str
    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid: Optional[str] = None
    card_link_mchid: Optional[str] = None
    service_id: Optional[str] = None


class BrandCardLinkCanceled(Response):
    """BrandCardLinkCanceled 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
    """

    business_code: str
    brand_id: str


class BrandCardLink(Response):
    """BrandCardLink 响应字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必返，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        payment_scene: 交易连接品牌名片的支付场景。必返。
        appid: 连接商家名片的交易应用 AppID。可省略，最多 20 个字符。
        card_link_mchid: 连接品牌名片的交易商户号。可省略，最多 20 个字符。
        service_id: 连接品牌名片的支付分服务 ID。可省略，最多 50 个字符。
        configuration_state: 仅 IN_EFFECT 已生效，可解除。WAITING_CONFIRMATION 需商户管理员确认。必返。
        reject_reason: 申请或配置被驳回的具体原因。可省略，最多 256 个字符。
    """

    business_code: str
    brand_id: str
    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid: Optional[str] = None
    card_link_mchid: Optional[str] = None
    service_id: Optional[str] = None
    configuration_state: Literal[
        "STATE_UNKNOWN",
        "WAITING_AUDIT",
        "AUDIT_REJECT",
        "WAITING_CONFIRMATION",
        "MERCHANT_ADMIN_REJECT",
        "IN_EFFECT",
        "CANCELED",
    ]
    reject_reason: Optional[str] = None


class BrandCardActiveLink(Response):
    """BrandCardActiveLink 响应字段.

    Attributes:
        payment_scene: 交易连接品牌名片的支付场景。必返。
        appid_list: 收银类小程序连接可能包含多个 AppID。可省略，每项最多 20 个字符。
        card_link_mchid: 连接品牌名片的交易商户号。可省略，最多 20 个字符。
        service_id: 连接品牌名片的支付分服务 ID。可省略，最多 50 个字符。
    """

    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid_list: Optional[list[str]] = None
    card_link_mchid: Optional[str] = None
    service_id: Optional[str] = None


class BrandCardLinkPage(Response):
    """BrandCardLinkPage 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返，最多 20 个字符。
        total_num: 符合条件的生效连接总数。必返。
        active_link_list: 已生效的品牌名片交易连接列表。可省略。
        page_index: 查询页码，从 1 开始。可省略。
        page_size: 每页返回的连接条数。可省略。
    """

    brand_id: str
    total_num: int
    active_link_list: Optional[list[BrandCardActiveLink]] = None
    page_index: Optional[int] = None
    page_size: Optional[int] = None


class BrandStoreBasicsInfo(Response):
    """BrandStoreBasicsInfo 响应字段.

    Attributes:
        store_reference_id: 品牌方系统内的门店编号。可省略，最多 32 个字符。
        branch_name: 门店分店名称。可省略，最多 50 个字符。
    """

    store_reference_id: Optional[str] = None
    branch_name: Optional[str] = None


class BrandStoreAddressInfo(Response):
    """BrandStoreAddressInfo 响应字段.

    Attributes:
        address_code: 门店所在行政区划编码。必返，最多 20 个字符。
        address_detail: 门店详细地址。必返，最多 200 个字符。
        address_complements: 门店地址补充说明。可省略，最多 50 个字符。
        longitude: 地理位置的经度。可省略，最多 32 个字符。
        latitude: 地理位置的纬度。可省略，最多 32 个字符。
    """

    address_code: str
    address_detail: str
    address_complements: Optional[str] = None
    longitude: Optional[str] = None
    latitude: Optional[str] = None


class BrandStoreBusinessInfo(Response):
    """BrandStoreBusinessInfo 响应字段.

    Attributes:
        service_phone: 门店服务电话。可省略，最多 32 个字符。
        business_hours: 门店营业时段。可省略，最多 256 个字符。
    """

    service_phone: Optional[str] = None
    business_hours: Optional[str] = None


class BrandStoreRecipient(Response):
    """BrandStoreRecipient 响应字段.

    Attributes:
        mchid: 已关联的收款商户号。可省略，最多 16 个字符。
        company_name: 门店收款主体名称。可省略，最多 256 个字符。
        recipient_state: 收款绑定进度，CONFIRMED 表示已生效。可省略。
    """

    mchid: Optional[str] = None
    company_name: Optional[str] = None
    recipient_state: Optional[
        Literal["CONFIRMED", "ADMIN_REJECTED", "CONFIRMING", "TIMEOUT_REJECTED"]
    ] = None


class BrandStore(Response):
    """BrandStore 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返。
        store_id: 微信支付分配的品牌门店 ID。可省略。
        store_state: 当前营业状态，修改资料只改变审核状态。可省略。
        audit_state: 资料审核状态，驳回后可按原因修改。可省略。
        review_reject_reason: 资料未通过审核的原因。可省略。
        store_basics: 门店名称等基本信息。可省略。
        store_address: 门店地址和经纬度。可省略。
        store_business: 门店营业时间及服务信息。可省略。
        store_recipient: 门店收款商户及各自的绑定状态。可省略。
    """

    brand_id: str
    store_id: Optional[str] = None
    store_state: Optional[Literal["OPEN", "CREATING", "CLOSED"]] = None
    audit_state: Optional[Literal["SUCCESS", "PROCESSING", "REJECTED"]] = None
    review_reject_reason: Optional[str] = None
    store_basics: Optional[BrandStoreBasicsInfo] = None
    store_address: Optional[BrandStoreAddressInfo] = None
    store_business: Optional[BrandStoreBusinessInfo] = None
    store_recipient: Optional[list[BrandStoreRecipient]] = None


class BrandStorePage(Response):
    """BrandStorePage 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返。
        data: 当前页的业务记录列表。可省略。
        offset: 分页起始偏移量，从 0 开始。可省略。
        limit: 每页最多返回的记录数。可省略。
        total_count: 符合查询条件的记录总数。可省略。
    """

    brand_id: str
    data: Optional[list[BrandStore]] = None
    offset: Optional[int] = None
    limit: Optional[int] = None
    total_count: Optional[int] = None


class BrandStoreState(Response):
    """BrandStoreState 响应字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必返。
        store_id: 微信支付分配的品牌门店 ID。可省略。
        store_state: 门店营业或创建状态。可省略。
    """

    brand_id: str
    store_id: Optional[str] = None
    store_state: Optional[Literal["OPEN", "CREATING", "CLOSED"]] = None


class BrandSharingDetail(Response):
    """BrandSharingDetail 响应字段.

    Attributes:
        type: 接收方身份，须与账号类型一致。必返。
        account: 商户号、服务商 AppID 下的 OpenID 或品牌主 AppID 下的 OpenID。必返，最多 64 个字符。
        amount: 该接收方的分账金额，单位为分。是否分账成功请核对 result。必返。
        description: 分给该接收方的款项用途说明。必返，最多 80 个字符。
        result: PENDING 待分账，SUCCESS 已成功，CLOSED 已关闭。必返。
        finish_time: 该笔业务处理完毕的时间。必返。
        fail_reason: 失败时的原因码，例如 ACCOUNT_ABNORMAL 或 NO_AUTH。可省略，最多 64 个字符。
        detail_id: 分账明细单号，用于核对资金账单。必返，最多 64 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    account: str
    amount: int
    description: str
    result: Literal["PENDING", "SUCCESS", "CLOSED"]
    finish_time: str
    fail_reason: Optional[str] = None
    detail_id: str


class BrandSharingCreated(Response):
    """BrandSharingCreated 响应字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必返。
        transaction_id: 微信支付订单号，最多 32 个字符。必返。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必返。
        order_id: 微信分账单号。必返，最多 64 个字符。
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必返。
        receivers: 分账接收方列表，最多 50 名。逐项核对账号、金额和处理结果。必返。
        status: FINISHED 表示处理结束。仍须逐条核对接收方结果。可省略。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str
    brand_mchid: str
    receivers: list[BrandSharingDetail]
    status: Optional[Literal["PROCESSING", "FINISHED"]] = None


class BrandSharingOrder(Response):
    """BrandSharingOrder 响应字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必返。
        transaction_id: 微信支付订单号，最多 32 个字符。必返。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必返。
        order_id: 微信分账单号。必返，最多 64 个字符。
        status: FINISHED 表示处理结束。仍须逐条核对接收方结果。必返。
        receivers: 分账接收方列表，最多 50 名。逐项核对账号、金额和处理结果。必返。
        finish_amount: 完结时解冻的金额，单位分。可省略。
        finish_description: 分账完结时填写的说明。可省略，最多 80 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: Literal["PROCESSING", "FINISHED"]
    receivers: list[BrandSharingDetail]
    finish_amount: Optional[int] = None
    finish_description: Optional[str] = None


class BrandSharingReturn(Response):
    """BrandSharingReturn 响应字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必返。
        order_id: 微信分账单号。必返，最多 64 个字符。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必返。
        out_return_no: 商户回退单号，处理期间不可更换。必返。
        return_no: 微信支付品牌分账回退单号。必返，最多 64 个字符。
        return_mchid: 已成功分得资金且开通回退的商户号接收方。必返。
        amount: 金额为正整数，单位分。回退不得超过该接收方已分得的可回退金额。必返。
        result: PROCESSING 需按原单查询，SUCCESS 已成功，FAIL 已失败。必返。
        fail_reason: 失败时的原因码，例如 ACCOUNT_ABNORMAL 或 NO_AUTH。可省略，最多 64 个字符。
        finish_time: 该笔业务处理完毕的时间。必返。
    """

    sub_mchid: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_mchid: str
    amount: int
    result: Literal["PROCESSING", "SUCCESS", "FAIL"]
    fail_reason: Optional[str] = None
    finish_time: str


class BrandSharingUnfrozen(Response):
    """BrandSharingUnfrozen 响应字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必返。
        transaction_id: 微信支付订单号，最多 32 个字符。必返。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必返。
        order_id: 微信分账单号。必返，最多 64 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str


class BrandSharingRemaining(Response):
    """BrandSharingRemaining 响应字段.

    Attributes:
        transaction_id: 微信支付订单号，最多 32 个字符。必返。
        unsplit_amount: 尚未分出的金额，单位分。必返。
    """

    transaction_id: str
    unsplit_amount: int


class BrandSharingRatio(Response):
    """BrandSharingRatio 响应字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必返。
        max_ratio: 万分比，2000 表示 20%。必返。
    """

    brand_mchid: str
    max_ratio: int


class BrandSharingReceiver(Response):
    """BrandSharingReceiver 响应字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必返。
        type: 接收方身份，须与账号类型一致。必返。
        account: 商户号、服务商 AppID 下的 OpenID 或品牌主 AppID 下的 OpenID。必返，最多 64 个字符。
    """

    brand_mchid: str
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    account: str


class BrandMemberValidityInfo(Response):
    """BrandMemberValidityInfo 响应字段.

    Attributes:
        type: 固定起止时间、领取后自然天数或永久有效。必返。
        available_begin_time: 绝对有效期的开始时间，使用 RFC 3339。可省略。
        available_end_time: 绝对有效期的结束时间，使用 RFC 3339。可省略。
        available_day_after_receive: 相对有效期的自然天数，1 至 10958。可省略。
    """

    type: Literal["FIX_TIME_RANGE", "FIX_TERM", "PERMANENT"]
    available_begin_time: Optional[str] = None
    available_end_time: Optional[str] = None
    available_day_after_receive: Optional[int] = None


class BrandMemberCenterInfo(Response):
    """BrandMemberCenterInfo 响应字段.

    Attributes:
        jump_appid: 已与品牌绑定的小程序 AppID。必返。
        jump_path: 小程序页面路径。必返，最多 128 个字符。
    """

    jump_appid: str
    jump_path: str


class BrandMemberJumpInfo(Response):
    """BrandMemberJumpInfo 响应字段.

    Attributes:
        jump_appid: 已与品牌绑定的小程序 AppID。可省略。
        jump_path: 小程序页面路径。可省略，最多 128 个字符。
    """

    jump_appid: Optional[str] = None
    jump_path: Optional[str] = None


class BrandMemberPurchaseInfo(Response):
    """BrandMemberPurchaseInfo 响应字段.

    Attributes:
        jump_appid: 已与品牌绑定的小程序 AppID。可省略。
        jump_path: 小程序页面路径。可省略，最多 128 个字符。
        price: 付费会员价格，单位为分。可省略。
    """

    jump_appid: Optional[str] = None
    jump_path: Optional[str] = None
    price: Optional[int] = None


class BrandMemberCustomFieldInfo(Response):
    """BrandMemberCustomFieldInfo 响应字段.

    Attributes:
        type: 会员信息自定义项的选择方式，区分单选和多选。可省略。
        name: 会员资料自定义字段名称。可省略，最多 32 个字符。
        values: 可选值 1 至 10 项，每项最多 8 个字符。可省略。
    """

    type: Optional[Literal["CHECK_BOX", "RADIO"]] = None
    name: Optional[str] = None
    values: Optional[list[str]] = None


class BrandMemberFormInfo(Response):
    """BrandMemberFormInfo 响应字段.

    Attributes:
        common_field_list: 平台通用开卡字段，不得重复。可省略。
        custom_field_list: 商家自定义开卡项，最多一项。可省略。
    """

    common_field_list: Optional[
        list[
            Literal[
                "USER_FORM_FLAG_SEX",
                "USER_FORM_FLAG_NAME",
                "USER_FORM_FLAG_BIRTHDAY",
                "USER_FORM_FLAG_ADDRESS",
                "USER_FORM_FLAG_EMAIL",
                "USER_FORM_FLAG_CITY",
            ]
        ]
    ] = None
    custom_field_list: Optional[list[BrandMemberCustomFieldInfo]] = None


class BrandMemberCard(Response):
    """BrandMemberCard 响应字段.

    Attributes:
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必返，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返，最多 32 个字符。
        appid: 与品牌绑定、用于获取会员 OpenID 的应用。必返。
        card_type: 会员卡类型。必返。
        card_title: 卡名称，最多 10 个字符。必返。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。必返，最多 7 个字符。
        code_mode: 系统分配或商家分配会员卡号。必返。
        code_type: 会员码展示方式，跳转小程序需提供跳转信息。必返。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。可省略，最多 256 个字符。
        code_jump_information: 从会员码跳转到小程序。可省略。
        benefits: 用户主动入会时必需的会员权益说明。可省略，最多 32 个字符。
        notify_url: 由商家接收开卡等事件的 HTTPS 回调地址。可省略，最多 256 个字符。
        need_pinned: 是否置顶展示。可省略。
        need_display_level: 是否在卡面展示等级。可省略。
        init_level: 展示等级时的会员初始等级。可省略，最多 10 个字符。
        service_phone: 卡详情页展示的服务电话。可省略，最多 32 个字符。
        legal_agreement: 主动入会时展示的纯文本协议，最多 20480 个字符。可省略。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。必返。
        member_information: 点击卡面时跳转的会员中心。必返。
        points_information: 启用积分功能时的小程序跳转信息。可省略。
        balance_information: 储值卡的小程序跳转信息。可省略。
        purchase_information: 付费卡价格和小程序跳转信息。可省略。
        user_information: 开卡表单配置。可省略。
        state: 会员卡模板当前生效或已作废。必返。
        create_time: 创建时间。必返。
        modify_time: 最后修改时间。必返。
        support_user_active_join: 是否允许用户在微信支付内主动入会。可省略。
        purchase_membership: 是否为付费会员的独立标记。可省略。
    """

    out_request_no: str
    brand_id: str
    card_id: str
    appid: str
    card_type: Literal["NORMAL", "PURCHASE", "BALANCE"]
    card_title: str
    card_color: str
    code_mode: Literal["SYSTEM_ALLOCATE", "MERCHANT_ALLOCATE"]
    code_type: Literal[
        "NONE_CODE", "BAR_CODE", "QR_CODE", "BAR_CODE_AND_QR_CODE", "JUMP_MINI_PROGRAM"
    ]
    card_picture_url: Optional[str] = None
    code_jump_information: Optional[BrandMemberJumpInfo] = None
    benefits: Optional[str] = None
    notify_url: Optional[str] = None
    need_pinned: Optional[bool] = None
    need_display_level: Optional[bool] = None
    init_level: Optional[str] = None
    service_phone: Optional[str] = None
    legal_agreement: Optional[str] = None
    valid_date_information: BrandMemberValidityInfo
    member_information: BrandMemberCenterInfo
    points_information: Optional[BrandMemberJumpInfo] = None
    balance_information: Optional[BrandMemberJumpInfo] = None
    purchase_information: Optional[BrandMemberPurchaseInfo] = None
    user_information: Optional[BrandMemberFormInfo] = None
    state: Literal["CARD_EFFECTIVE", "CARD_INVALID"]
    create_time: str
    modify_time: str
    support_user_active_join: Optional[bool] = None
    purchase_membership: Optional[bool] = None


class BrandMemberCardPage(Response):
    """BrandMemberCardPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 匹配记录总数。必返。
        offset: 记录偏移量，从 0 开始。必返。
        limit: 每页 1 至 20 条。必返。
    """

    data: Optional[list[BrandMemberCard]] = None
    total_count: int
    offset: int
    limit: int


class BrandMemberPersonalFieldInfo(Response):
    """BrandMemberPersonalFieldInfo 响应字段.

    Attributes:
        name: 会员个人资料字段标识，如姓名或生日。可省略。
        value: 用户填入的明文，SDK 负责加解密。可省略，最多 512 个字符。
    """

    name: Optional[
        Literal[
            "USER_FORM_FLAG_SEX",
            "USER_FORM_FLAG_NAME",
            "USER_FORM_FLAG_BIRTHDAY",
            "USER_FORM_FLAG_ADDRESS",
            "USER_FORM_FLAG_EMAIL",
            "USER_FORM_FLAG_CITY",
        ]
    ] = None
    value: Optional[str] = None


class BrandMemberChoiceInfo(Response):
    """BrandMemberChoiceInfo 响应字段.

    Attributes:
        name: 会员所选选项对应的自定义字段名称。可省略，最多 32 个字符。
        user_chosen_values: 用户选择的值，每项明文最多 8 个字符，SDK 逐项加解密。可省略，每项最多 512 个字符。
    """

    name: Optional[str] = None
    user_chosen_values: Optional[list[str]] = None


class BrandMemberPersonalDetails(Response):
    """BrandMemberPersonalDetails 响应字段.

    Attributes:
        common_field_list: 平台通用开卡字段，不得重复。可省略。
        custom_field_list: 商家自定义开卡项，最多一项。可省略。
    """

    common_field_list: Optional[list[BrandMemberPersonalFieldInfo]] = None
    custom_field_list: Optional[list[BrandMemberChoiceInfo]] = None


class BrandMemberUserCard(Response):
    """BrandMemberUserCard 响应字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必返，最多 32 个字符。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。可省略，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。可省略，最多 256 个字符。
        card_type: 会员卡类型。必返。
        phone_number: 会员手机号，SDK 负责请求加密和响应验签后的解密。可省略，最多 512 个字符。
        level: 用户的当前会员等级。可省略，最多 10 个字符。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。必返。
        pickup_time: 用户领取会员卡的时间。必返。
        user_information: 会员资料。可省略。
        attach: 商家自定义数据包，最多 256 个字符。可省略。
        user_card_state: 待激活、生效、过期或作废。必返。
        invalid_reason: 用户卡作废原因。可省略，最多 32 个字符。
        invalid_time: 用户卡作废时间。可省略。
        create_time: 创建时间。必返。
        modify_time: 最后修改时间。必返。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    card_color: Optional[str] = None
    card_picture_url: Optional[str] = None
    card_type: Literal["NORMAL", "PURCHASE", "BALANCE"]
    phone_number: Optional[str] = None
    level: Optional[str] = None
    valid_date_information: BrandMemberValidityInfo
    pickup_time: str
    user_information: Optional[BrandMemberPersonalDetails] = None
    attach: Optional[str] = None
    user_card_state: Literal["UNACTIVATED", "EFFECTIVE", "EXPIRED", "INVALID"]
    invalid_reason: Optional[str] = None
    invalid_time: Optional[str] = None
    create_time: str
    modify_time: str


class BrandMemberUserCardPage(Response):
    """BrandMemberUserCardPage 响应字段.

    Attributes:
        data: 当前页的业务记录列表。可省略。
        total_count: 匹配记录总数。必返。
        offset: 记录偏移量，从 0 开始。必返。
        limit: 每页 1 至 20 条。必返。
    """

    data: Optional[list[BrandMemberUserCard]] = None
    total_count: int
    offset: int
    limit: int


class BrandMemberPreAuthToken(Response):
    """BrandMemberPreAuthToken 响应字段.

    Attributes:
        token: 入会组件凭证，仅传给对应的用户。必返，最多 32 个字符。
        expire_time: 生成凭证一小时后过期。必返。
    """

    token: str
    expire_time: str


class BrandMemberFeed(Response):
    """BrandMemberFeed 响应字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 16 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必返，最多 32 个字符。
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必返。
        cell: 会员动态内容，例如 15_1200_1。必返，最多 128 个字符。
    """

    brand_id: str
    card_id: str
    user_card_code: str
    out_request_no: str
    cell: str


class BrandMemberExchange(Response):
    """BrandMemberExchange 响应字段.

    Attributes:
        record_id: 验签解密后取得的积分兑券记录 ID。必返，最多 64 个字符。
        exchange_coupon_template_id: 积分兑券模板 ID。必返，最多 32 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 16 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必返，最多 32 个字符。
        state: 平台兑券最终状态。失败时按原记录回滚已扣积分。必返。
        product_coupon_id: 商品券 ID。必返。
        product_coupon_stock_type: 商品券的批次类型。必返。
        stock_id: 券批次 ID。必返。
        coupon_code: 兑券成功后取得的券码。可省略，最多 128 个字符。
        reject_reason: 商家拒绝兑券的原因。可省略，最多 32 个字符。
    """

    record_id: str
    exchange_coupon_template_id: str
    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    state: Literal["POINT_EXCHANGE_COUPON_SUCCESS", "POINT_EXCHANGE_COUPON_FAIL"]
    product_coupon_id: str
    product_coupon_stock_type: Literal[
        "PRODUCT_COUPON_STOCK_TYPE_BUSI_FAVOR",
        "PRODUCT_COUPON_STOCK_TYPE_CASH_FAVOR",
        "PRODUCT_COUPON_STOCK_TYPE_BRAND_FAVOR",
    ]
    stock_id: str
    coupon_code: Optional[str] = None
    reject_reason: Optional[str] = None


class BrandMemberPoints(Response):
    """BrandMemberPoints 响应字段.

    Attributes:
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必返，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 16 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必返，最多 32 个字符。
        point_balance: 会员当前积分余额。必返。
    """

    out_request_no: str
    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    point_balance: int


class BrandMemberSingleCouponRuleInfo(Response):
    """BrandMemberSingleCouponRuleInfo 响应字段.

    Attributes:
        product_coupon_id: 商品券 ID。可省略，最多 40 个字符。
        stock_id: 券批次 ID。必返，最多 64 个字符。
    """

    product_coupon_id: Optional[str] = None
    stock_id: str


class BrandMemberMultiCouponRuleInfo(Response):
    """BrandMemberMultiCouponRuleInfo 响应字段.

    Attributes:
        product_coupon_id: 商品券 ID。可省略，最多 40 个字符。
        stock_bundle_id: 多次优惠商品券的批次组 ID。可省略，最多 40 个字符。
        stock_id: 券批次 ID。可省略，最多 64 个字符。
    """

    product_coupon_id: Optional[str] = None
    stock_bundle_id: Optional[str] = None
    stock_id: Optional[str] = None


class BrandMemberGiftStockInfo(Response):
    """BrandMemberGiftStockInfo 响应字段.

    Attributes:
        product_coupon_id: 商品券 ID。必返，最多 40 个字符。
        stock_id: 券批次 ID。必返，最多 64 个字符。
    """

    product_coupon_id: str
    stock_id: str


class BrandMemberGiftRuleInfo(Response):
    """BrandMemberGiftRuleInfo 响应字段.

    Attributes:
        stock_list: 按轮次填写 2 至 15 个不重复的批次。必返。
        image: 活动图片上传后获得的地址。必返，最多 256 个字符。
        promotion_name: 优惠名称，最多 11 个字符。必返。
        remark: 使用说明，最多 1000 个字符。可省略。
    """

    stock_list: list[BrandMemberGiftStockInfo]
    image: str
    promotion_name: str
    remark: Optional[str] = None


class BrandMemberDiscountActivity(Response):
    """BrandMemberDiscountActivity 响应字段.

    Attributes:
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必返，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必返，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必返，最多 32 个字符。
        name: 品牌会员优惠活动名称。必返，最多 27 个字符。
        begin_time: 活动开始时间，创建新活动时须晚于当前时间。必返。
        end_time: 活动结束时间，活动至少持续 7 天。必返。
        quota: 活动库存 1 至 10 亿，须核对关联券批次的剩余库存。必返。
        activity_type: 按单券、多次优惠或会员有礼三种玩法选择相应规则。必返。
        scene: 会员有礼仅支持商家私域场景。必返。
        gift_coupon_type: 商家券或商品券。必返。
        activity_gift_rule: 会员有礼活动允许领券的用户范围。可省略。
        single_coupon_rule: 单券规则。商品券须同时指定商品券 ID 和批次 ID。可省略。
        multi_coupon_rule: 商家券指定批次，商品券指定商品券 ID 和批次组。可省略。
        member_gift_rule: 会员有礼的商品券批次和活动展示配置。可省略。
        quota_used: 已使用的库存。可省略。
        activity_id: 会员优惠活动 ID。必返，最多 64 个字符。
        activity_state: 活动状态。CREATED 包含审核中和审核驳回两种情况。必返。
        review_state: 审核状态，须与活动状态一起判断。必返。
        state_reason: 暂停或结束的原因。可省略。
        create_time: 创建时间。必返。
        modify_time: 最后修改时间。必返。
    """

    out_request_no: str
    brand_id: str
    card_id: str
    name: str
    begin_time: str
    end_time: str
    quota: int
    activity_type: Literal["SINGLE_COUPON", "MULTI_COUPON", "MEMBER_GIFT"]
    scene: Literal["UNLIMITED", "MERCHANT_OWNED"]
    gift_coupon_type: Literal["BUSI_FAVOR", "PRODUCT_COUPON"]
    activity_gift_rule: Optional[
        Literal["MEMBER_ONLY", "NEW_MEMBER_JOIN", "ALL_USERS"]
    ] = None
    single_coupon_rule: Optional[BrandMemberSingleCouponRuleInfo] = None
    multi_coupon_rule: Optional[BrandMemberMultiCouponRuleInfo] = None
    member_gift_rule: Optional[BrandMemberGiftRuleInfo] = None
    quota_used: Optional[int] = None
    activity_id: str
    activity_state: Literal["CREATED", "RUNNING", "PAUSED", "FINISHED"]
    review_state: Literal["REVIEW_REVIEWING", "REVIEW_REJECTED", "REVIEW_APPROVED"]
    state_reason: Optional[
        Literal[
            "TERMINATED",
            "FINISH_EXPIRED",
            "STOCK_EXHAUSTED",
            "PAUSE_MANUAL_PAUSED",
            "PAUSE_STOCK_EXHAUSTED",
            "PAUSE_REVIEW_TRIGGERED",
        ]
    ] = None
    create_time: str
    modify_time: str


for _model in (
    BrandApplicationReceipt,
    BrandApplication,
    BrandCardPreview,
    BrandCardPublication,
    BrandCardCancellation,
    BrandCardConfiguration,
    BrandCardLinkCreated,
    BrandCardLinkUnbound,
    BrandCardLinkCanceled,
    BrandCardLink,
    BrandCardActiveLink,
    BrandCardLinkPage,
    BrandStoreBasicsInfo,
    BrandStoreAddressInfo,
    BrandStoreBusinessInfo,
    BrandStoreRecipient,
    BrandStore,
    BrandStorePage,
    BrandStoreState,
    BrandSharingDetail,
    BrandSharingCreated,
    BrandSharingOrder,
    BrandSharingReturn,
    BrandSharingUnfrozen,
    BrandSharingRemaining,
    BrandSharingRatio,
    BrandSharingReceiver,
    BrandMemberValidityInfo,
    BrandMemberCenterInfo,
    BrandMemberJumpInfo,
    BrandMemberPurchaseInfo,
    BrandMemberCustomFieldInfo,
    BrandMemberFormInfo,
    BrandMemberCard,
    BrandMemberCardPage,
    BrandMemberPersonalFieldInfo,
    BrandMemberChoiceInfo,
    BrandMemberPersonalDetails,
    BrandMemberUserCard,
    BrandMemberUserCardPage,
    BrandMemberPreAuthToken,
    BrandMemberFeed,
    BrandMemberExchange,
    BrandMemberPoints,
    BrandMemberSingleCouponRuleInfo,
    BrandMemberMultiCouponRuleInfo,
    BrandMemberGiftStockInfo,
    BrandMemberGiftRuleInfo,
    BrandMemberDiscountActivity,
):
    _model.__module__ = f"{__package__}.responses"
