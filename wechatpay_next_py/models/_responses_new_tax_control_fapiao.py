"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class InvoiceInviteUrl(Response):
    """InvoiceInviteUrl 响应字段.

    Attributes:
        invite_url: 邀请商户开通电子发票的链接。必返，最多 1024 个字符。
        miniprogram_appid: 开通电子发票的小程序 AppID。必返。
        miniprogram_path: 小程序内的目标页面路径。必返，最多 1024 个字符。
    """

    invite_url: str
    miniprogram_appid: str
    miniprogram_path: str


class InvoiceInviteLinks(Response):
    """InvoiceInviteLinks 响应字段.

    Attributes:
        next: 下一页的分页链接。可省略，最多 1024 个字符。
        prev: 上一页的分页链接。可省略，最多 1024 个字符。
        self: 当前页的分页链接。可省略，最多 1024 个字符。
    """

    next: Optional[str] = None
    prev: Optional[str] = None
    self: Optional[str] = None


class InvoiceInvitedMerchant(Response):
    """InvoiceInvitedMerchant 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。可省略。
        mch_invite_status: 商户接受邀请后的开通结果。必返。
        ep_name: 受邀企业名称。必返，最多 1024 个字符。
        tax_id: 受邀企业纳税人识别号。必返，最多 32 个字符。
        invite_code: 商户开票邀请的识别码。必返。
        operate_time: 受邀商户操作开票授权的时间。必返。
        invite_failed_code: 邀请商户失败的错误码。可省略。
        invite_failed_reason: 邀请商户失败的原因。可省略，最多 1024 个字符。
    """

    sub_mchid: Optional[str] = None
    mch_invite_status: Literal["MCH_INVITE_SUCC", "MCH_INVITE_FAILED"]
    ep_name: str
    tax_id: str
    invite_code: str
    operate_time: str
    invite_failed_code: Optional[
        Literal[
            "UNKNOWN_TAX_INFO",
            "INVALID_COMPANY_INFO",
            "NOT_MEET_ACCESS_CONDITION",
            "NOT_IN_PILOT_SCOPE",
            "MISSING_TAX_AUTHORITY_CODE",
            "MERCHANT_INFO_NOT_SET",
            "UNKNOWN_ERROR",
        ]
    ] = None
    invite_failed_reason: Optional[str] = None


class InvoiceInvitedPage(Response):
    """InvoiceInvitedPage 响应字段.

    Attributes:
        total_count: 符合查询条件的记录总数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        limit: 每页最多返回的记录数。必返。
        links: 当前页及相邻页面的分页链接。可省略。
        mch_invite_result_list: 各商户的电子发票开通邀请结果。可省略。
    """

    total_count: int
    offset: int
    limit: int
    links: Optional[InvoiceInviteLinks] = None
    mch_invite_result_list: Optional[list[InvoiceInvitedMerchant]] = None


class InvoiceThirdMode(Response):
    """InvoiceThirdMode 响应字段.

    Attributes:
        status: 第三方开票接入状态。必返。
    """

    status: Literal["DISABLED", "ENABLED"]


class InvoiceBillingPerson(Response):
    """InvoiceBillingPerson 响应字段.

    Attributes:
        id: 开票人 ID，申请开具数电发票时用于指定开票人。可省略，最多 128 个字符。
        name: 开票人姓名。可省略，最多 40 个字符。
    """

    id: Optional[str] = None
    name: Optional[str] = None


class InvoiceAbility(Response):
    """InvoiceAbility 响应字段.

    Attributes:
        type: 数电发票的开票能力类型。必返。
        status: 当前能力的授权状态。必返。
        authorize_fail_reason: 开票能力授权失败原因。可省略，最多 1024 个字符。
    """

    type: Literal[
        "BASE_ABILITY",
        "REAL_ESTATE_ABILITY",
        "PASSENGER_TRANSPORT_ABILITY",
        "REFINED_OIL_ABILITY",
    ]
    status: Literal[
        "AUTHORIZED", "AUTHORIZE_PENDING", "DEAUTHORIZED", "AUTHORIZE_FAILED"
    ]
    authorize_fail_reason: Optional[str] = None


class InvoiceDigitalTaxMode(Response):
    """InvoiceDigitalTaxMode 响应字段.

    Attributes:
        status: 数电发票接入进度。必返。
        billing_person_info: 开票人员列表。可省略。
        access_time: 接入数电发票的时间。可省略。
        expired_time: 税务机关设置的安全校验过期时间。可省略。
        access_fail_reason: 接入数电发票失败的原因。可省略，最多 1024 个字符。
        ability_info: 开票能力及授权情况。可省略。
    """

    status: Literal[
        "APPROVAL_PENDING",
        "ACCESS_CONFIRMED_PENDING",
        "ABILITY_CONFIRMED_PENDING",
        "BILLING_PERSON_REGISTER_PENDING",
        "BILLING_PERSON_CONFIRMED_PENDING",
        "SECURITY_SETTING_PENDING",
        "APPLY_FAILED",
        "DISABLED",
        "ENABLED",
        "RESOURCE_EXPIRED",
    ]
    billing_person_info: Optional[list[InvoiceBillingPerson]] = None
    access_time: Optional[str] = None
    expired_time: Optional[str] = None
    access_fail_reason: Optional[str] = None
    ability_info: Optional[list[InvoiceAbility]] = None


class InvoiceMerchantStatus(Response):
    """InvoiceMerchantStatus 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        third_mode: 第三方开票模式接入信息。可省略。
        digital_tax_mode: 数电发票模式接入信息。可省略。
    """

    sub_mchid: str
    third_mode: Optional[InvoiceThirdMode] = None
    digital_tax_mode: Optional[InvoiceDigitalTaxMode] = None


class InvoiceTemplate(Response):
    """InvoiceTemplate 响应字段.

    Attributes:
        card_appid: 发票卡包关联应用的 AppID。必返。
        card_id: 普通发票的卡券模板 ID。必返，最多 32 个字符。
        special_fapiao_card_id: 增值税专用发票卡券模板 ID。必返，最多 32 个字符。
    """

    card_appid: str
    card_id: str
    special_fapiao_card_id: str


class InvoiceConfiguration(Response):
    """InvoiceConfiguration 响应字段.

    Attributes:
        callback_url: 平台推送业务结果通知的回调地址。必返，最多 256 个字符。
        show_fapiao_cell: 是否向用户展示开票入口。可省略。
        support_vat_fapiao: 是否支持开具增值税专用发票。可省略。
    """

    callback_url: str
    show_fapiao_cell: Optional[bool] = None
    support_vat_fapiao: Optional[bool] = None


class InvoiceTitleUrl(Response):
    """InvoiceTitleUrl 响应字段.

    Attributes:
        miniprogram_appid: 开通电子发票的小程序 AppID。必返。
        miniprogram_path: 小程序内的目标页面路径。必返，最多 1024 个字符。
        miniprogram_user_name: 目标小程序的原始账号标识。可省略，最多 32 个字符。
    """

    miniprogram_appid: str
    miniprogram_path: str
    miniprogram_user_name: Optional[str] = None


class InvoiceBuyer(Response):
    """InvoiceBuyer 响应字段.

    Attributes:
        type: 发票购买方类型，区分个人与单位。必返。
        name: 发票抬头中的购买方名称。必返，最多 256 个字符。
        taxpayer_id: 纳税人识别号。可省略，最多 32 个字符。
        address: 登记地址或营业地址。可省略，最多 128 个字符。
        telephone: 发票抬头或购销方的联系电话。可省略，最多 32 个字符。
        bank_name: 银行或开户支行名称。可省略，最多 128 个字符。
        bank_account: 票面开户行的银行账号。可省略，最多 32 个字符。
        phone: 用户手机号。可省略。
        email: 用户邮箱。可省略。
        amount: 订单金额，单位为分。可省略。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。可省略，最多 32 个字符。
        fapiao_bill_type: 申请开具的发票种类。可省略。
        user_apply_message: 用户申请开票时的留言。可省略，最多 100 个字符。
    """

    type: Literal["INDIVIDUAL", "ORGANIZATION"]
    name: str
    taxpayer_id: Optional[str] = None
    address: Optional[str] = None
    telephone: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    amount: Optional[int] = None
    out_trade_no: Optional[str] = None
    fapiao_bill_type: Optional[Literal["COMM_FAPIAO", "VAT_FAPIAO"]] = None
    user_apply_message: Optional[str] = None


class InvoiceTitle(Response):
    """InvoiceTitle 响应字段.

    Attributes:
        type: 发票购买方类型，区分个人与单位。必返。
        name: 发票抬头中的购买方名称。必返，最多 256 个字符。
        taxpayer_id: 纳税人识别号。可省略，最多 32 个字符。
        address: 登记地址或营业地址。可省略，最多 128 个字符。
        telephone: 发票抬头或购销方的联系电话。可省略，最多 32 个字符。
        bank_name: 银行或开户支行名称。可省略，最多 128 个字符。
        bank_account: 票面开户行的银行账号。可省略，最多 32 个字符。
        phone: 用户手机号。可省略。
        email: 用户邮箱。可省略。
        amount: 订单金额，单位为分。可省略。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。可省略，最多 32 个字符。
        fapiao_bill_type: 申请开具的发票种类。可省略。
        user_apply_message: 用户申请开票时的留言。可省略，最多 100 个字符。
    """

    type: Literal["INDIVIDUAL", "ORGANIZATION"]
    name: str
    taxpayer_id: Optional[str] = None
    address: Optional[str] = None
    telephone: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    amount: Optional[int] = None
    out_trade_no: Optional[str] = None
    fapiao_bill_type: Optional[Literal["COMM_FAPIAO", "VAT_FAPIAO"]] = None
    user_apply_message: Optional[str] = None


class InvoiceDocument(Response):
    """InvoiceDocument 响应字段.

    Attributes:
        fapiao_number: 发票票面号码，与发票代码分别记录。必返，最多 20 个字符。
        fapiao_code: 发票票面代码。可省略，最多 12 个字符。
        fapiao_time: 发票开具时间。必返。
        check_code: 用于查验发票的校验码。可省略，最多 20 个字符。
        password: 票面密码区内容，勿记录到日志。可省略，最多 1024 个字符。
    """

    fapiao_number: str
    fapiao_code: Optional[str] = None
    fapiao_time: str
    check_code: Optional[str] = None
    password: Optional[str] = None


class InvoiceCard(Response):
    """InvoiceCard 响应字段.

    Attributes:
        card_appid: 发票卡包关联应用的 AppID。必返。
        card_openid: 发票卡券接收人的 OpenID。必返，最多 32 个字符。
        card_id: 电子发票的卡券模板 ID。可省略，最多 32 个字符。
        card_code: 发票卡券的券码。可省略，最多 32 个字符。
        card_status: 发票卡券插入或作废状态。必返。
    """

    card_appid: str
    card_openid: str
    card_id: Optional[str] = None
    card_code: Optional[str] = None
    card_status: Literal["INSERT_ACCEPTED", "INSERTED", "DISCARD_ACCEPTED", "DISCARDED"]


class InvoiceSeller(Response):
    """InvoiceSeller 响应字段.

    Attributes:
        name: 销售方开票名称。必返，最多 256 个字符。
        taxpayer_id: 纳税人识别号。必返，最多 32 个字符。
        address: 登记地址或营业地址。可省略，最多 128 个字符。
        telephone: 发票抬头或购销方的联系电话。可省略，最多 32 个字符。
        bank_name: 银行或开户支行名称。可省略，最多 128 个字符。
        bank_account: 票面开户行的银行账号。可省略，最多 32 个字符。
    """

    name: str
    taxpayer_id: str
    address: Optional[str] = None
    telephone: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None


class InvoiceExtra(Response):
    """InvoiceExtra 响应字段.

    Attributes:
        drawer: 开票人姓名。必返。
    """

    drawer: str


class InvoiceItem(Response):
    """InvoiceItem 响应字段.

    Attributes:
        tax_code: 商品或服务的税收分类编码。必返，最多 32 个字符。
        goods_name: 商品或服务名称。必返，最多 128 个字符。
        specification: 发票明细中的商品规格型号。可省略，最多 20 个字符。
        unit: 发票明细的计量单位。可省略，最多 32 个字符。
        quantity: 发票项目数量，以 10⁻⁸ 为单位，100000000 表示 1。必返。
        unit_price: 发票项目单价，以 10⁻⁶ 分为单位，100000000 表示 1 元。必返。
        amount: 不含税金额，单位为分。必返。
        tax_amount: 税额，单位为分。必返。
        total_amount: 价税合计，单位为分。必返。
        tax_rate: 发票项目税率，以万分之一为单位，1300 表示 13%。必返。
        tax_prefer_mark: 该明细行适用的税收优惠政策标记。可省略。
        discount: 该明细行是否属于折扣行。必返。
    """

    tax_code: str
    goods_name: str
    specification: Optional[str] = None
    unit: Optional[str] = None
    quantity: int
    unit_price: int
    amount: int
    tax_amount: int
    total_amount: int
    tax_rate: int
    tax_prefer_mark: Optional[
        Literal[
            "NO_FAVORABLE",
            "OUTSIDE_VAT",
            "VAT_EXEMPT",
            "NORMAL_ZERO_RATED",
            "EXPORT_ZERO_RATED",
        ]
    ] = None
    discount: bool


class InvoiceInformation(Response):
    """InvoiceInformation 响应字段.

    Attributes:
        fapiao_id: 商户发票单号，唯一标识一张发票。必返，最多 32 个字符。
        status: 单张发票的开具或冲红状态。必返。
        blue_fapiao: 蓝字发票信息。可省略。
        red_fapiao: 红字发票信息。可省略。
        card_information: 电子发票卡券信息。可省略。
        total_amount: 价税合计，单位为分。必返。
        tax_amount: 税额，单位为分。必返。
        amount: 不含税金额，单位为分。必返。
        seller_information: 发票销售方的开票资料。必返。
        buyer_information: 购买方的开票资料。必返。
        extra_information: 开票人等票面补充信息。必返。
        items: 发票上的商品、服务及折扣明细行。可省略。
        remark: 发票票面备注。可省略。
        fapiao_error_code: 开票错误码。可省略，最多 32 个字符。
        fapiao_error_message: 开票错误说明。可省略，最多 256 个字符。
    """

    fapiao_id: str
    status: Literal[
        "ISSUE_ACCEPTED",
        "ISSUED",
        "REVERSE_ACCEPTED",
        "REVERSED",
        "ISSUE_FAILED",
        "REVERSE_FAILED",
    ]
    blue_fapiao: Optional[InvoiceDocument] = None
    red_fapiao: Optional[InvoiceDocument] = None
    card_information: Optional[InvoiceCard] = None
    total_amount: int
    tax_amount: int
    amount: int
    seller_information: InvoiceSeller
    buyer_information: InvoiceBuyer
    extra_information: InvoiceExtra
    items: Optional[list[InvoiceItem]] = None
    remark: Optional[str] = None
    fapiao_error_code: Optional[str] = None
    fapiao_error_message: Optional[str] = None


class InvoiceApplication(Response):
    """InvoiceApplication 响应字段.

    Attributes:
        total_count: 申请关联的发票数量。必返。
        fapiao_information: 逐张检查开票、冲红及卡券状态。联系方式在验签后解密。可省略。
    """

    total_count: int
    fapiao_information: Optional[list[InvoiceInformation]] = None


class InvoiceFileInfo(Response):
    """InvoiceFileInfo 响应字段.

    Attributes:
        fapiao_id: 商户发票单号，唯一标识一张发票。可省略，最多 32 个字符。
        download_url: 短效凭据，禁止记录或转发。可省略，最多 1024 个字符。
        status: 单张发票的开具或冲红状态。可省略。
    """

    fapiao_id: Optional[str] = None
    download_url: Optional[str] = None
    status: Optional[
        Literal[
            "ISSUE_ACCEPTED",
            "ISSUED",
            "REVERSE_ACCEPTED",
            "REVERSED",
            "ISSUE_FAILED",
            "REVERSE_FAILED",
        ]
    ] = None


class InvoiceFiles(Response):
    """InvoiceFiles 响应字段.

    Attributes:
        fapiao_download_info_list: 下载时将整个查询结果原样传入同一客户端的 new_tax_control_fapiao.fapiao_applications.fapiao_files.download。可省略。
    """

    fapiao_download_info_list: Optional[list[InvoiceFileInfo]] = None


class InvoiceFileUpload(Response):
    """InvoiceFileUpload 响应字段.

    Attributes:
        fapiao_media_id: 有效期三天，用于将自行开具的发票插入卡包。必返，最多 128 个字符。
    """

    fapiao_media_id: str


for _model in (
    InvoiceInviteUrl,
    InvoiceInviteLinks,
    InvoiceInvitedMerchant,
    InvoiceInvitedPage,
    InvoiceThirdMode,
    InvoiceBillingPerson,
    InvoiceAbility,
    InvoiceDigitalTaxMode,
    InvoiceMerchantStatus,
    InvoiceTemplate,
    InvoiceConfiguration,
    InvoiceTitleUrl,
    InvoiceBuyer,
    InvoiceTitle,
    InvoiceDocument,
    InvoiceCard,
    InvoiceSeller,
    InvoiceExtra,
    InvoiceItem,
    InvoiceInformation,
    InvoiceApplication,
    InvoiceFileInfo,
    InvoiceFiles,
    InvoiceFileUpload,
):
    _model.__module__ = f"{__package__}.responses"
