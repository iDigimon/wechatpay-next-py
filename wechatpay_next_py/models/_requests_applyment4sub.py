"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Union

from typing_extensions import NotRequired, TypedDict


class SubApplicationContact(TypedDict):
    """SubApplicationContact 请求字段.

    Attributes:
        contact_type: 超级管理员类型。必填。
        contact_name: 超级管理员姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        contact_id_doc_type: 超级管理员证件类型。选填。
        contact_id_number: 超级管理员身份证件号码。传入明文，SDK 在签名前加密。选填，最多 2048 个字符。
        contact_id_doc_copy: 超级管理员证件正面照片。使用上传返回的 media_id。选填。
        contact_id_doc_copy_back: 超级管理员证件反面照片。使用上传返回的 media_id。经办人持境外护照时可省略。选填。
        contact_period_begin: 超级管理员证件有效期开始时间。选填。
        contact_period_end: 超级管理员证件有效期结束时间。选填。
        business_authorization_letter: 业务办理授权函。使用上传返回的 media_id。即将下线，无需传入。选填。
        openid: 超级管理员微信OpenID。选填。
        mobile_phone: 联系手机。传入明文，SDK 在签名前加密。必填，最多 2048 个字符。
        contact_email: 联系邮箱。传入明文，SDK 在签名前加密。必填，最多 2048 个字符。
    """

    contact_type: Literal["LEGAL", "SUPER"]
    contact_name: str
    contact_id_doc_type: NotRequired[
        Literal[
            "IDENTIFICATION_TYPE_IDCARD",
            "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
            "IDENTIFICATION_TYPE_HONGKONG_PASSPORT",
            "IDENTIFICATION_TYPE_MACAO_PASSPORT",
            "IDENTIFICATION_TYPE_TAIWAN_PASSPORT",
            "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
            "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
            "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
        ]
    ]
    contact_id_number: NotRequired[str]
    contact_id_doc_copy: NotRequired[str]
    contact_id_doc_copy_back: NotRequired[str]
    contact_period_begin: NotRequired[str]
    contact_period_end: NotRequired[str]
    business_authorization_letter: NotRequired[str]
    openid: NotRequired[str]
    mobile_phone: str
    contact_email: str


class SubApplicationBusinessLicense(TypedDict):
    """SubApplicationBusinessLicense 请求字段.

    Attributes:
        license_copy: 营业执照照片。使用上传返回的 media_id。必填。
        license_number: 注册号/统一社会信用代码。必填。
        merchant_name: 商户名称。必填，最多 128 个字符。
        legal_person: 个体户经营者/法定代表人姓名。必填，最多 100 个字符。
        license_address: 注册地址。选填，最多 512 个字符。
        period_begin: 有效期限开始日期。选填。
        period_end: 有效期限结束日期。选填。
    """

    license_copy: str
    license_number: str
    merchant_name: str
    legal_person: str
    license_address: NotRequired[str]
    period_begin: NotRequired[str]
    period_end: NotRequired[str]


class SubApplicationCertificate(TypedDict):
    """SubApplicationCertificate 请求字段.

    Attributes:
        cert_copy: 登记证书照片。使用上传返回的 media_id。必填。
        cert_type: 登记证书类型。必填。
        cert_number: 证书号。必填，最多 32 个字符。
        merchant_name: 商户名称。必填，最多 128 个字符。
        company_address: 注册地址。必填，最多 512 个字符。
        legal_person: 法定代表人。必填，最多 100 个字符。
        period_begin: 有效期限开始日期。必填。
        period_end: 有效期限结束日期。必填。
    """

    cert_copy: str
    cert_type: Literal[
        "CERTIFICATE_TYPE_2388",
        "CERTIFICATE_TYPE_2389",
        "CERTIFICATE_TYPE_2394",
        "CERTIFICATE_TYPE_2395",
        "CERTIFICATE_TYPE_2396",
        "CERTIFICATE_TYPE_2520",
        "CERTIFICATE_TYPE_2521",
        "CERTIFICATE_TYPE_2522",
        "CERTIFICATE_TYPE_2399",
        "CERTIFICATE_TYPE_2400",
    ]
    cert_number: str
    merchant_name: str
    company_address: str
    legal_person: str
    period_begin: str
    period_end: str


class SubApplicationFinanceInstitution(TypedDict):
    """SubApplicationFinanceInstitution 请求字段.

    Attributes:
        finance_type: 金融机构类型。必填。
        finance_license_pics: 金融机构许可证图片。使用上传返回的 media_id，最多 5 项。必填。
    """

    finance_type: Literal[
        "BANK_AGENT",
        "PAYMENT_AGENT",
        "INSURANCE",
        "TRADE_AND_SETTLE",
        "SMALL_LOAN",
        "OTHER",
    ]
    finance_license_pics: list[str]


class SubApplicationIdCard(TypedDict):
    """SubApplicationIdCard 请求字段.

    Attributes:
        id_card_copy: 身份证人像面照片。使用上传返回的 media_id。必填。
        id_card_national: 身份证国徽面照片。使用上传返回的 media_id。必填。
        id_card_name: 身份证姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        id_card_number: 身份证号码。传入明文，SDK 在签名前加密。必填。
        id_card_address: 身份证居住地址。传入明文，SDK 在签名前加密。企业必填。最多 512 个字符。
        card_period_begin: 身份证有效期开始时间。必填。
        card_period_end: 身份证有效期结束时间。必填。
    """

    id_card_copy: str
    id_card_national: str
    id_card_name: str
    id_card_number: str
    id_card_address: NotRequired[str]
    card_period_begin: str
    card_period_end: str


class SubApplicationIdDocument(TypedDict):
    """SubApplicationIdDocument 请求字段.

    Attributes:
        id_doc_copy: 证件正面照片。使用上传返回的 media_id。必填。
        id_doc_copy_back: 证件反面照片。使用上传返回的 media_id。除境外护照外必填。
        id_doc_name: 证件姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        id_doc_number: 证件号码。传入明文，SDK 在签名前加密。必填。
        id_doc_address: 证件居住地址。传入明文，SDK 在签名前加密。企业必填。最多 512 个字符。
        doc_period_begin: 证件有效期开始时间。必填。
        doc_period_end: 证件有效期结束时间。必填。
    """

    id_doc_copy: str
    id_doc_copy_back: NotRequired[str]
    id_doc_name: str
    id_doc_number: str
    id_doc_address: NotRequired[str]
    doc_period_begin: str
    doc_period_end: str


class SubApplicationIdentity(TypedDict):
    """SubApplicationIdentity 请求字段.

    Attributes:
        id_holder_type: 证件持有人类型。默认 LEGAL。政府机关、事业单位可选 SUPER。选填。
        id_doc_type: 证件类型。经营者或法定代表人必填，政府机关仅支持大陆身份证。
        authorize_letter_copy: 法定代表人说明函。使用上传返回的 media_id。选择经办人时必填。
        id_card_info: 身份证信息。选填。
        id_doc_info: 其他类型证件信息。选填。
        owner: 经营者/法定代表人是否为受益人。即将下线，无需传入。选填。
    """

    id_holder_type: NotRequired[Literal["LEGAL", "SUPER"]]
    id_doc_type: NotRequired[
        Literal[
            "IDENTIFICATION_TYPE_IDCARD",
            "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
            "IDENTIFICATION_TYPE_HONGKONG_PASSPORT",
            "IDENTIFICATION_TYPE_MACAO_PASSPORT",
            "IDENTIFICATION_TYPE_TAIWAN_PASSPORT",
            "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
            "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
            "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
        ]
    ]
    authorize_letter_copy: NotRequired[str]
    id_card_info: NotRequired[SubApplicationIdCard]
    id_doc_info: NotRequired[SubApplicationIdDocument]
    owner: NotRequired[bool]


class SubApplicationBeneficialOwner(TypedDict):
    """SubApplicationBeneficialOwner 请求字段.

    Attributes:
        ubo_id_doc_type: 证件类型。必填。
        ubo_id_doc_copy: 证件正面照片。使用上传返回的 media_id。必填。
        ubo_id_doc_copy_back: 证件反面照片。使用上传返回的 media_id。除境外护照外必填。
        ubo_id_doc_name: 证件姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        ubo_id_doc_number: 证件号码。传入明文，SDK 在签名前加密。必填。
        ubo_id_doc_address: 证件居住地址。传入明文，SDK 在签名前加密。必填，最多 512 个字符。
        ubo_period_begin: 证件有效期开始时间。必填。
        ubo_period_end: 证件有效期结束时间。必填。
    """

    ubo_id_doc_type: Literal[
        "IDENTIFICATION_TYPE_IDCARD",
        "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
        "IDENTIFICATION_TYPE_HONGKONG_PASSPORT",
        "IDENTIFICATION_TYPE_MACAO_PASSPORT",
        "IDENTIFICATION_TYPE_TAIWAN_PASSPORT",
        "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
        "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
        "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
    ]
    ubo_id_doc_copy: str
    ubo_id_doc_copy_back: NotRequired[str]
    ubo_id_doc_name: str
    ubo_id_doc_number: str
    ubo_id_doc_address: str
    ubo_period_begin: str
    ubo_period_end: str


class SubApplicationSubject(TypedDict):
    """SubApplicationSubject 请求字段.

    Attributes:
        subject_type: 主体类型。必填。
        finance_institution: 是否是金融机构。选填。
        business_license_info: 营业执照。个体户、企业必填。
        certificate_info: 登记证书。政府机关、事业单位及社会组织必填。
        certificate_letter_copy: 单位证明函照片。使用上传返回的 media_id。政府机关及事业单位可选。选填。
        finance_institution_info: 金融机构许可证信息。金融机构必填。
        identity_info: 经营者/法定代表人身份证件。必填。
        ubo_info_list: 最终受益人信息列表(UBO)。企业、社会组织的唯一受益人为经营者或法定代表人时可省略，否则填写全部受益人，最多 4 人。选填。
    """

    subject_type: Literal[
        "SUBJECT_TYPE_INDIVIDUAL",
        "SUBJECT_TYPE_ENTERPRISE",
        "SUBJECT_TYPE_GOVERNMENT",
        "SUBJECT_TYPE_INSTITUTIONS",
        "SUBJECT_TYPE_OTHERS",
    ]
    finance_institution: NotRequired[bool]
    business_license_info: NotRequired[SubApplicationBusinessLicense]
    certificate_info: NotRequired[SubApplicationCertificate]
    certificate_letter_copy: NotRequired[str]
    finance_institution_info: NotRequired[SubApplicationFinanceInstitution]
    identity_info: SubApplicationIdentity
    ubo_info_list: NotRequired[list[SubApplicationBeneficialOwner]]


class SubApplicationStore(TypedDict):
    """SubApplicationStore 请求字段.

    Attributes:
        biz_store_name: 线下场所名称。必填，最多 50 个字符。
        biz_address_code: 线下场所省市编码。必填，最多 128 个字符。
        biz_store_address: 线下场所地址。必填，最多 512 个字符。
        store_entrance_pic: 线下场所门头照片。使用上传返回的 media_id。必填。
        indoor_pic: 线下场所内部照片。使用上传返回的 media_id。必填。
        biz_sub_appid: 线下场所对应的商家AppID。选填，最多 256 个字符。
    """

    biz_store_name: str
    biz_address_code: str
    biz_store_address: str
    store_entrance_pic: list[str]
    indoor_pic: list[str]
    biz_sub_appid: NotRequired[str]


class SubApplicationMp(TypedDict):
    """SubApplicationMp 请求字段.

    Attributes:
        mp_appid: 服务商服务号或公众号AppID。与 mp_sub_appid 必须且只能选一项，最多 256 个字符。
        mp_sub_appid: 商家服务号或公众号AppID。与 mp_appid 必须且只能选一项，最多 256 个字符。
        mp_pics: 服务号或公众号页面截图。使用上传返回的 media_id，最多 5 项。必填。
    """

    mp_appid: NotRequired[str]
    mp_sub_appid: NotRequired[str]
    mp_pics: list[str]


class SubApplicationMiniProgram(TypedDict):
    """SubApplicationMiniProgram 请求字段.

    Attributes:
        mini_program_appid: 服务商小程序AppID。与 mini_program_sub_appid 必须且只能选一项，最多 256 个字符。
        mini_program_sub_appid: 商家小程序AppID。与 mini_program_appid 必须且只能选一项，最多 256 个字符。
        mini_program_pics: 小程序截图。使用上传返回的 media_id，最多 5 项。选填。
    """

    mini_program_appid: NotRequired[str]
    mini_program_sub_appid: NotRequired[str]
    mini_program_pics: NotRequired[list[str]]


class SubApplicationApp(TypedDict):
    """SubApplicationApp 请求字段.

    Attributes:
        app_appid: 服务商应用AppID。与 app_sub_appid 必须且只能选一项，最多 256 个字符。
        app_sub_appid: 商家应用AppID。与 app_appid 必须且只能选一项，最多 256 个字符。
        app_pics: App截图。使用上传返回的 media_id。依次提供首页、尾页、应用内及支付页各一张。必填。
    """

    app_appid: NotRequired[str]
    app_sub_appid: NotRequired[str]
    app_pics: list[str]


class SubApplicationWeb(TypedDict):
    """SubApplicationWeb 请求字段.

    Attributes:
        domain: 互联网网站域名。提供已备案的网站域名或官网链接。必填，最多 1024 个字符。
        web_authorisation: 网站授权函。使用上传返回的 media_id。网站备案主体与申请主体不一致时必填。
        web_appid: 互联网网站对应的商家AppID。选填，最多 256 个字符。
    """

    domain: str
    web_authorisation: NotRequired[str]
    web_appid: NotRequired[str]


class SubApplicationWeWork(TypedDict):
    """SubApplicationWeWork 请求字段.

    Attributes:
        sub_corp_id: 商家企业微信CorpID。必填，最多 256 个字符。
        wework_pics: 企业微信页面截图。使用上传返回的 media_id，最多 5 项。必填。
    """

    sub_corp_id: str
    wework_pics: list[str]


class SubApplicationSales(TypedDict):
    """SubApplicationSales 请求字段.

    Attributes:
        sales_scenes_type: 经营场景类型。请同时提供每个所选场景的资料。必填。
        biz_store_info: 线下场所场景。选填。
        mp_info: 服务号或公众号场景。选填。
        mini_program_info: 小程序场景。选填。
        app_info: App场景。选填。
        web_info: 互联网网站场景。选填。
        wework_info: 企业微信场景。选填。
    """

    sales_scenes_type: list[
        Literal[
            "SALES_SCENES_STORE",
            "SALES_SCENES_MP",
            "SALES_SCENES_MINI_PROGRAM",
            "SALES_SCENES_WEB",
            "SALES_SCENES_APP",
            "SALES_SCENES_WEWORK",
        ]
    ]
    biz_store_info: NotRequired[SubApplicationStore]
    mp_info: NotRequired[SubApplicationMp]
    mini_program_info: NotRequired[SubApplicationMiniProgram]
    app_info: NotRequired[SubApplicationApp]
    web_info: NotRequired[SubApplicationWeb]
    wework_info: NotRequired[SubApplicationWeWork]


class SubApplicationBusiness(TypedDict):
    """SubApplicationBusiness 请求字段.

    Attributes:
        merchant_shortname: 商户简称。必填，最多 64 个字符。
        service_phone: 客服电话。必填，最多 32 个字符。
        sales_info: 经营场景。必填。
    """

    merchant_shortname: str
    service_phone: str
    sales_info: SubApplicationSales


class SubApplicationSettlement(TypedDict):
    """SubApplicationSettlement 请求字段.

    Attributes:
        settlement_id: 入驻结算规则ID。必填。
        qualification_type: 所属行业。必填。
        qualifications: 特殊资质图片。使用上传返回的 media_id，最多 5 项。选填。
        activities_id: 优惠费率活动ID。填写活动 ID 时需分别填写借记卡和信用卡费率。选填，最多 32 个字符。
        activities_additions: 优惠费率活动补充材料。使用上传返回的 media_id，最多 5 项。选填。
        debit_activities_rate: 非信用卡活动费率值。最多两位小数。选填。
        credit_activities_rate: 信用卡活动费率值。最多两位小数。选填。
    """

    settlement_id: str
    qualification_type: str
    qualifications: NotRequired[list[str]]
    activities_id: NotRequired[str]
    activities_additions: NotRequired[list[str]]
    debit_activities_rate: NotRequired[str]
    credit_activities_rate: NotRequired[str]


class SubApplicationBankAccount(TypedDict):
    """SubApplicationBankAccount 请求字段.

    Attributes:
        bank_account_type: 账户类型。仅个体户可选经营者个人银行卡。必填。
        account_name: 开户名称。传入明文，SDK 在签名前加密。对公需与商户名称一致，对私需与经营者证件姓名一致。必填，最多 2048 个字符。
        account_bank: 开户银行。必填，最多 128 个字符。
        bank_address_code: 开户银行省市编码。即将下线，无需传入。选填，最多 128 个字符。
        bank_branch_id: 开户银行银行号。其他银行需在银行号与开户银行全称中二选一。选填，最多 128 个字符。
        bank_name: 开户银行全称（含支行）。其他银行需在银行号与开户银行全称中二选一。选填，最多 128 个字符。
        account_number: 银行账号。传入明文，SDK 在签名前加密。必填，最多 2048 个字符。
    """

    bank_account_type: Literal[
        "BANK_ACCOUNT_TYPE_CORPORATE", "BANK_ACCOUNT_TYPE_PERSONAL"
    ]
    account_name: str
    account_bank: str
    bank_address_code: NotRequired[str]
    bank_branch_id: NotRequired[str]
    bank_name: NotRequired[str]
    account_number: str


class SubApplicationAddition(TypedDict):
    """SubApplicationAddition 请求字段.

    Attributes:
        legal_person_commitment: 法定代表人开户承诺函。使用上传返回的 media_id。选填。
        legal_person_video: 法定代表人开户意愿视频。使用 partner.merchant.media.video_upload 返回的 media_id。选填。
        business_addition_pics: 补充材料。使用上传返回的 media_id，最多 5 项。选填。
        business_addition_msg: 补充说明。选填，最多 512 个字符。
    """

    legal_person_commitment: NotRequired[str]
    legal_person_video: NotRequired[str]
    business_addition_pics: NotRequired[list[str]]
    business_addition_msg: NotRequired[str]


class SubApplicationCreateParams(TypedDict):
    """SubApplicationCreateParams 请求字段.

    Attributes:
        business_code: 业务申请编号。仅限数字、字母、下划线，建议以服务商号开头，最多 124 位。提交结果不明时用原编号查询。必填，最多 124 个字符。
        contact_info: 超级管理员信息。必填。
        subject_info: 主体资料。必填。
        business_info: 经营资料。必填。
        settlement_info: 结算规则。必填。
        bank_account_info: 结算银行账户。必填。
        addition_info: 补充材料。选填。
    """

    business_code: str
    contact_info: SubApplicationContact
    subject_info: SubApplicationSubject
    business_info: SubApplicationBusiness
    settlement_info: SubApplicationSettlement
    bank_account_info: SubApplicationBankAccount
    addition_info: NotRequired[SubApplicationAddition]


class SubApplicationGetParams(TypedDict):
    """SubApplicationGetParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单号。超过安全整数范围时使用十进制字符串。与 business_code 必须且只能选一项。
        business_code: 服务商提交时使用的业务申请编号。与 applyment_id 必须且只能选一项，最多 124 个字符。
    """

    applyment_id: NotRequired[Union[int, str]]
    business_code: NotRequired[str]


class SubApplicationGetByApplymentIdParams(TypedDict):
    """SubApplicationGetByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单号。超过安全整数范围时使用十进制字符串。必填。
    """

    applyment_id: Union[int, str]


class SubApplicationGetByBusinessCodeParams(TypedDict):
    """SubApplicationGetByBusinessCodeParams 请求字段.

    Attributes:
        business_code: 服务商提交时使用的业务申请编号。必填，最多 124 个字符。
    """

    business_code: str


for _model in (
    SubApplicationCreateParams,
    SubApplicationContact,
    SubApplicationSubject,
    SubApplicationBusinessLicense,
    SubApplicationCertificate,
    SubApplicationFinanceInstitution,
    SubApplicationIdentity,
    SubApplicationIdCard,
    SubApplicationIdDocument,
    SubApplicationBeneficialOwner,
    SubApplicationBusiness,
    SubApplicationSales,
    SubApplicationStore,
    SubApplicationMp,
    SubApplicationMiniProgram,
    SubApplicationApp,
    SubApplicationWeb,
    SubApplicationWeWork,
    SubApplicationSettlement,
    SubApplicationBankAccount,
    SubApplicationAddition,
    SubApplicationGetParams,
    SubApplicationGetByApplymentIdParams,
    SubApplicationGetByBusinessCodeParams,
):
    _model.__module__ = f"{__package__}.requests"
