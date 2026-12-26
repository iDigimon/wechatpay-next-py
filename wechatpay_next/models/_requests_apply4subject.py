"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Union

from typing_extensions import NotRequired, TypedDict


class OpeningContact(TypedDict):
    """OpeningContact 请求字段.

    Attributes:
        name: 联系人姓名，传明文，由 SDK 加密。法人联系人须与经营者或法定代表人同名。必填，最多 100 个字符。
        mobile: 联系人手机号，传明文，由 SDK 加密。必填，最多 20 个字符。
        id_card_number: 联系人证件号码，传明文，由 SDK 加密。法人联系人须与法人证件号码一致。选填，最多 1024 个字符。
        contact_type: 法人或经营者选 LEGAL，获授权的经办人选 SUPER。小微商户仅支持 LEGAL。必填。
        contact_id_doc_type: 经办人必填联系人证件类型。
        contact_id_doc_copy: 经办人必填联系人证件正面照片 MediaID。最多 256 个字符。
        contact_id_doc_copy_back: 经办人必填联系人证件反面照片 MediaID，护照可省略。最多 256 个字符。
        contact_period_begin: 经办人证件生效日，YYYY-MM-DD，须早于当天。选填，最多 128 个字符。
        contact_period_end: 经办人证件到期日，YYYY-MM-DD 或长期。选填，最多 128 个字符。
    """

    name: str
    mobile: str
    id_card_number: NotRequired[str]
    contact_type: Literal["LEGAL", "SUPER"]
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
    contact_id_doc_copy: NotRequired[str]
    contact_id_doc_copy_back: NotRequired[str]
    contact_period_begin: NotRequired[str]
    contact_period_end: NotRequired[str]


class OpeningLicence(TypedDict):
    """OpeningLicence 请求字段.

    Attributes:
        licence_number: 以 9 开头的统一社会信用代码，个体工商户也可填 15 位数字注册号。必填，最多 32 个字符。
        licence_copy: 营业执照照片 MediaID。必填，最多 255 个字符。
        merchant_name: 营业执照上的商户名称。无字号的个体工商户按个体户加经营者姓名填写。必填，最多 128 个字符。
        legal_person: 营业执照上的经营者或法定代表人姓名。必填，最多 100 个字符。
        company_address: 营业执照注册地址。必填，最多 512 个字符。
        licence_valid_date: 营业执照有效期，传入 JSON 数组字符串，如 ["2020-01-01","长期"]。必填，最多 64 个字符。
    """

    licence_number: str
    licence_copy: str
    merchant_name: str
    legal_person: str
    company_address: str
    licence_valid_date: str


class OpeningCertificate(TypedDict):
    """OpeningCertificate 请求字段.

    Attributes:
        cert_type: 事业单位选 2388，政府机关选 2389，社会组织按登记证书选择。必填。
        cert_number: 登记证书编号。除政府部门下发的其他证明文件外，填写 18 位统一社会信用代码。必填，最多 50 个字符。
        cert_copy: 登记证书照片 MediaID。必填，最多 255 个字符。
        merchant_name: 登记证书上的商户名称。必填，最多 128 个字符。
        legal_person: 登记证书上的法定代表人姓名。必填，最多 100 个字符。
        company_address: 登记证书注册地址。必填，最多 512 个字符。
        cert_valid_date: 登记证书有效期，传入 JSON 数组字符串，如 ["2020-01-01","长期"]。必填，最多 64 个字符。
    """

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
    cert_copy: str
    merchant_name: str
    legal_person: str
    company_address: str
    cert_valid_date: str


class OpeningMicro(TypedDict):
    """OpeningMicro 请求字段.

    Attributes:
        micro_biz_type: 门店、流动经营或线上经营。必填。
        store_name: 门店、经营服务或线上店铺名称。必填，最多 50 个字符。
        store_address_code: 所在地省市编码，仅数字。必填，最多 16 个字符。
        store_address: 流动经营填写“无”，线上经营填写电商平台名称，门店填写详细地址。必填，最多 512 个字符。
        store_header_copy: 门头照片 MediaID。必填，最多 255 个字符。
        store_indoor_copy: 店内照片 MediaID。必填，最多 255 个字符。
    """

    micro_biz_type: Literal[
        "MICRO_TYPE_STORE", "MICRO_TYPE_MOBILE", "MICRO_TYPE_ONLINE"
    ]
    store_name: str
    store_address_code: str
    store_address: str
    store_header_copy: str
    store_indoor_copy: str


class OpeningIndustry(TypedDict):
    """OpeningIndustry 请求字段.

    Attributes:
        category_id: 微信支付特殊行业 ID，须与商户号结算规则匹配。必填。
        operation_copy_list: 按行业对照表提供经营许可证照片 MediaID，每个行业最多 5 张。选填，每项最多 255 个字符。
    """

    category_id: int
    operation_copy_list: NotRequired[list[str]]


class OpeningFinance(TypedDict):
    """OpeningFinance 请求字段.

    Attributes:
        finance_type: 商家主体的金融机构类型。必填。
        finance_license_pics: 金融机构许可证照片 MediaID，最多 5 张。必填。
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


class OpeningSubject(TypedDict):
    """OpeningSubject 请求字段.

    Attributes:
        subject_type: 主体类型，事业单位使用此接口专属的 SUBJECT_TYPE_INSTITUTIONS_CLONED。必填。
        is_finance_institution: 是否为金融机构，默认否。选择是必须同时提交许可证。
        business_licence_info: 企业、个体工商户的营业执照，字段使用 licence 拼写。选填。
        certificate_info: 政府机关、事业单位或社会组织的登记证书。选填。
        company_prove_copy: 政府机关、事业单位必填单位证明函 MediaID。最多 255 个字符。
        assist_prove_info: 小微商户的经营证明。选填。
        special_operation_list: 特殊行业经营许可，最多 5 个行业。选填。
        finance_institution_info: 金融机构许可证。选填。
    """

    subject_type: Literal[
        "SUBJECT_TYPE_ENTERPRISE",
        "SUBJECT_TYPE_INSTITUTIONS_CLONED",
        "SUBJECT_TYPE_INDIVIDUAL",
        "SUBJECT_TYPE_OTHERS",
        "SUBJECT_TYPE_MICRO",
        "SUBJECT_TYPE_GOVERNMENT",
    ]
    is_finance_institution: NotRequired[bool]
    business_licence_info: NotRequired[OpeningLicence]
    certificate_info: NotRequired[OpeningCertificate]
    company_prove_copy: NotRequired[str]
    assist_prove_info: NotRequired[OpeningMicro]
    special_operation_list: NotRequired[list[OpeningIndustry]]
    finance_institution_info: NotRequired[OpeningFinance]


class OpeningIdentification(TypedDict):
    """OpeningIdentification 请求字段.

    Attributes:
        id_holder_type: 证件持有人，默认经营者或法定代表人。政府机关或事业单位可按条件选择经办人。选填。
        identification_type: 法定代表人证件类型，政府机关与小微商户限大陆居民身份证。选填。
        identification_name: 法定代表人证件姓名，传明文，由 SDK 加密。选填，最多 100 个字符。
        identification_number: 法定代表人证件号码，传明文，由 SDK 加密。选填，最多 1024 个字符。
        identification_valid_date: 有效期 JSON 数组字符串，如 ["2020-01-01","长期"]。选填，最多 64 个字符。
        identification_front_copy: 证件正面照片 MediaID。选填，最多 255 个字符。
        identification_back_copy: 证件反面照片 MediaID，护照可省略。选填，最多 255 个字符。
        authorize_letter_copy: 证件持有人为经办人时必填法定代表人说明函 MediaID。最多 255 个字符。
        owner: @deprecated 专页提示即将下线，企业无需再声明法人是否为最终受益人。选填。
        identification_address: 企业须填写法定代表人证件居住地址，传明文，由 SDK 加密。选填，最多 512 个字符。
    """

    id_holder_type: NotRequired[Literal["LEGAL", "SUPER"]]
    identification_type: NotRequired[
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
    identification_name: NotRequired[str]
    identification_number: NotRequired[str]
    identification_valid_date: NotRequired[str]
    identification_front_copy: NotRequired[str]
    identification_back_copy: NotRequired[str]
    authorize_letter_copy: NotRequired[str]
    owner: NotRequired[bool]
    identification_address: NotRequired[str]


class OpeningAddition(TypedDict):
    """OpeningAddition 请求字段.

    Attributes:
        confirm_mchid_list: 预授权商户号列表，最多 20 个。须核实商户名称、所属机构和特殊行业规则。选填。
        business_addition_pics: 补充照片或 PDF 的 MediaID，最多 5 个。选填，每项最多 256 个字符。
        business_addition_msg: 补充说明。避免写入明文证件号码等敏感信息。选填，最多 512 个字符。
    """

    confirm_mchid_list: NotRequired[list[str]]
    business_addition_pics: NotRequired[list[str]]
    business_addition_msg: NotRequired[str]


class OpeningBeneficiary(TypedDict):
    """OpeningBeneficiary 请求字段.

    Attributes:
        ubo_id_doc_type: 最终受益人证件类型。必填。
        ubo_id_doc_copy: 证件正面照片 MediaID。必填，最多 256 个字符。
        ubo_id_doc_copy_back: 证件反面照片 MediaID，护照可省略。选填，最多 256 个字符。
        ubo_id_doc_name: 证件姓名，传明文，由 SDK 加密。必填，最多 100 个字符。
        ubo_id_doc_number: 证件号码，传明文，由 SDK 加密。必填，最多 1024 个字符。
        ubo_id_doc_address: 证件居住地址，传明文，由 SDK 加密。必填，最多 512 个字符。
        ubo_period_begin: 证件生效日，YYYY-MM-DD，须早于当天。必填，最多 128 个字符。
        ubo_period_end: 证件到期日，YYYY-MM-DD 或长期。必填，最多 128 个字符。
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


class OpeningApplicationCreateParams(TypedDict):
    """OpeningApplicationCreateParams 请求字段.

    Attributes:
        channel_id: 银行、支付机构必传其下属渠道商户号。渠道商使用自己的签名凭据并省略此项。选填。
        business_code: 业务申请编号，限字母、数字、下划线。每个编号对应一个申请单，提交前须持久化。必填，最多 128 个字符。
        contact_info: 联系人信息。经办人须获商户授权。必填。
        subject_info: 商家实际主体与对应资质。必填。
        identification_info: 法定代表人或经营者身份信息。政府机关和事业单位可按条件提交经办人说明函。必填。
        addition_info: 指定待确认的商户号或补充材料。选填。
        ubo_info_list: @deprecated 专页提示即将下线，企业无需传入。兼容既有受益人资料，最多 4 人，法人为受益人时最多另填 3 人。选填。
    """

    channel_id: NotRequired[str]
    business_code: str
    contact_info: OpeningContact
    subject_info: OpeningSubject
    identification_info: OpeningIdentification
    addition_info: NotRequired[OpeningAddition]
    ubo_info_list: NotRequired[list[OpeningBeneficiary]]


class OpeningApplicationGetParams(TypedDict):
    """OpeningApplicationGetParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单编号。超出安全整数范围时传十进制字符串，至少指定一个编号。选填。
        business_code: 提交申请时使用的业务申请编号。双号须指向同一原单。选填，最多 128 个字符。
    """

    applyment_id: NotRequired[Union[int, str]]
    business_code: NotRequired[str]


class OpeningApplicationCancelParams(TypedDict):
    """OpeningApplicationCancelParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单编号。超出安全整数范围时传十进制字符串，至少指定一个编号。选填。
        business_code: 提交申请时使用的业务申请编号。双号须指向同一原单。选填，最多 128 个字符。
    """

    applyment_id: NotRequired[Union[int, str]]
    business_code: NotRequired[str]


class OpeningConfirmationStateParams(TypedDict):
    """OpeningConfirmationStateParams 请求字段.

    Attributes:
        sub_mchid: 需确认的微信支付特约商户号，由受理关系确定。必填。
    """

    sub_mchid: str


for _model in (
    OpeningApplicationCreateParams,
    OpeningContact,
    OpeningSubject,
    OpeningLicence,
    OpeningCertificate,
    OpeningMicro,
    OpeningIndustry,
    OpeningFinance,
    OpeningIdentification,
    OpeningAddition,
    OpeningBeneficiary,
    OpeningApplicationGetParams,
    OpeningApplicationCancelParams,
    OpeningConfirmationStateParams,
):
    _model.__module__ = f"{__package__}.requests"
