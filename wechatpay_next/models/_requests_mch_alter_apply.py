"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class EcommerceSubjectChangeLicense(TypedDict):
    """EcommerceSubjectChangeLicense 请求字段.

    Attributes:
        license_number: 营业执照上的统一社会信用代码或注册号。必填，最多 32 个字符。
        license_copy: 营业执照影像的媒体标识。必填。
        merchant_name: 商户名称。必填，最多 128 个字符。
        legal_person: 登记的法定代表人或经营者姓名。必填，最多 100 个字符。
        company_address: 主体登记的住所或经营场所地址。选填，最多 512 个字符。
        license_period_begin: 营业执照有效期起始日期。选填，最多 128 个字符。
        license_period_end: 营业执照有效期截止日期。选填，最多 128 个字符。
    """

    license_number: str
    license_copy: str
    merchant_name: str
    legal_person: str
    company_address: NotRequired[str]
    license_period_begin: NotRequired[str]
    license_period_end: NotRequired[str]


class EcommerceSubjectChangeCertificate(TypedDict):
    """EcommerceSubjectChangeCertificate 请求字段.

    Attributes:
        cert_type: 主体登记证书类型。必填。
        cert_number: 主体登记证书编号。必填，最多 32 个字符。
        cert_copy: 登记证书影像的媒体标识。必填。
        merchant_name: 商户名称。必填，最多 128 个字符。
        legal_person: 登记的法定代表人或经营者姓名。必填，最多 100 个字符。
        company_address: 主体登记的住所或经营场所地址。必填，最多 512 个字符。
        cert_period_begin: 登记证书有效期起始日期。必填，最多 128 个字符。
        cert_period_end: 登记证书有效期截止日期。必填，最多 128 个字符。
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
    cert_period_begin: str
    cert_period_end: str


class EcommerceSubjectChangeFinance(TypedDict):
    """EcommerceSubjectChangeFinance 请求字段.

    Attributes:
        finance_type: 金融机构所属的业务类型。必填。
        finance_license_pics: 金融许可证等资质影像的媒体标识列表。必填。
    """

    finance_type: Literal[
        "FINANCE_TYPE_BANK_AGENT",
        "FINANCE_TYPE_PAYMENT_AGENT",
        "FINANCE_TYPE_INSURANCE",
        "FINANCE_TYPE_TRADE_AND_SETTLE",
        "FINANCE_TYPE_SMALL_LOAN",
        "FINANCE_TYPE_OTHER",
    ]
    finance_license_pics: list[str]


class EcommerceSubjectChangeLegalPerson(TypedDict):
    """EcommerceSubjectChangeLegalPerson 请求字段.

    Attributes:
        id_holder_type: 身份证明持有人在申请中的身份。必填。
        id_doc_type: 身份证明的证件类型。选填。
        authorize_letter_copy: 经办人授权书的媒体标识。选填。
        card_front: 证件正面或个人信息页的媒体标识。选填。
        card_back: 证件背面影像的媒体标识。选填。
        card_name: 证件姓名。传入明文，由 SDK 在签名前加密。选填，最多 100 个字符。
        card_number: 证件号码。传入明文，由 SDK 在签名前加密。选填，最多 512 个字符。
        card_address: 居住地址。传入明文，由 SDK 在签名前加密。选填，最多 512 个字符。
        card_period_begin: 身份证明有效期起始日期。选填，最多 128 个字符。
        card_period_end: 身份证明有效期截止日期。选填，最多 128 个字符。
        as_ubo: 企业须声明经营者或法人是否为受益所有人。选填。
    """

    id_holder_type: Literal["LEGAL", "SUPER"]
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
    card_front: NotRequired[str]
    card_back: NotRequired[str]
    card_name: NotRequired[str]
    card_number: NotRequired[str]
    card_address: NotRequired[str]
    card_period_begin: NotRequired[str]
    card_period_end: NotRequired[str]
    as_ubo: NotRequired[bool]


class EcommerceSubjectChangeOwner(TypedDict):
    """EcommerceSubjectChangeOwner 请求字段.

    Attributes:
        id_doc_type: 身份证明的证件类型。必填。
        card_front: 证件正面或个人信息页的媒体标识。必填。
        card_back: 证件背面影像的媒体标识。选填。
        card_name: 证件姓名。传入明文，由 SDK 在签名前加密。必填，最多 100 个字符。
        card_number: 证件号码。传入明文，由 SDK 在签名前加密。必填，最多 512 个字符。
        card_address: 居住地址。传入明文，由 SDK 在签名前加密。必填，最多 512 个字符。
        card_period_begin: 身份证明有效期起始日期。必填，最多 128 个字符。
        card_period_end: 身份证明有效期截止日期。必填，最多 128 个字符。
    """

    id_doc_type: Literal[
        "IDENTIFICATION_TYPE_IDCARD",
        "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
        "IDENTIFICATION_TYPE_HONGKONG_PASSPORT",
        "IDENTIFICATION_TYPE_MACAO_PASSPORT",
        "IDENTIFICATION_TYPE_TAIWAN_PASSPORT",
        "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
        "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
        "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
    ]
    card_front: str
    card_back: NotRequired[str]
    card_name: str
    card_number: str
    card_address: str
    card_period_begin: str
    card_period_end: str


class EcommerceSubjectChangeAddition(TypedDict):
    """EcommerceSubjectChangeAddition 请求字段.

    Attributes:
        bank_openaccount_license: 银行开户许可证影像的媒体标识列表。选填。
        openaccount_approval: 开户核准材料的媒体标识列表。选填。
        legal_other_prove: 法定代表人其他证明材料的媒体标识列表。选填。
        agency_prove: 代理关系证明材料的媒体标识列表。选填。
        ubo_prove: 最终受益人证明材料的媒体标识列表。选填。
    """

    bank_openaccount_license: NotRequired[list[str]]
    openaccount_approval: NotRequired[list[str]]
    legal_other_prove: NotRequired[list[str]]
    agency_prove: NotRequired[list[str]]
    ubo_prove: NotRequired[list[str]]


class EcommerceSubjectChangeCreateParams(TypedDict):
    """EcommerceSubjectChangeCreateParams 请求字段.

    Attributes:
        merchant_code: 本服务商已签约的特约商户号或二级商户号。必填。
        out_request_no: 商户业务申请编号。只用字母、数字或下划线，驳回后沿用原编号修改。必填，最多 64 个字符。
        alter_scope: 默认修改全部主体资料，也可只修改经营证件或只修改受益所有人。选填。
        organization_type: 除仅修改受益所有人外必填。事业单位使用 SUBJECT_TYPE_INSTITUTIONS_CLONED。
        finance_institution: 除仅修改受益所有人外必填，金融机构需附许可证。
        business_license_info: 主体营业执照信息。选填。
        certificate_info: 非营业执照主体的登记证书信息。选填。
        finance_institution_info: 金融机构的行业资质信息。选填。
        legal_person_info: 除仅修改受益所有人外必填。仅政府机关和事业单位可授权经办人。
        ubo_info_list: 最多 4 人，法人也是受益人时最多补充 3 人。选填。
        addition: 使用预先上传的媒体标识，每类最多 5 项。选填。
    """

    merchant_code: str
    out_request_no: str
    alter_scope: NotRequired[
        Literal["ALTER_SCOPE_FULL", "ALTER_SCOPE_BUSINESS_CERT", "ALTER_SCOPE_UBO"]
    ]
    organization_type: NotRequired[
        Literal[
            "SUBJECT_TYPE_ENTERPRISE",
            "SUBJECT_TYPE_INSTITUTIONS_CLONED",
            "SUBJECT_TYPE_INDIVIDUAL",
            "SUBJECT_TYPE_OTHERS",
            "SUBJECT_TYPE_GOVERNMENT",
            "SUBJECT_TYPE_MICRO",
        ]
    ]
    finance_institution: NotRequired[bool]
    business_license_info: NotRequired[EcommerceSubjectChangeLicense]
    certificate_info: NotRequired[EcommerceSubjectChangeCertificate]
    finance_institution_info: NotRequired[EcommerceSubjectChangeFinance]
    legal_person_info: NotRequired[EcommerceSubjectChangeLegalPerson]
    ubo_info_list: NotRequired[list[EcommerceSubjectChangeOwner]]
    addition: NotRequired[EcommerceSubjectChangeAddition]


class EcommerceSubjectChangeGetParams(TypedDict):
    """EcommerceSubjectChangeGetParams 请求字段.

    Attributes:
        merchant_code: 按业务编号查询时还须传 out_request_no。与 apply_id 必须且只能选一项，与 out_request_no 成对填写。
        out_request_no: 商户业务申请编号，与 merchant_code 一起传入。选填，最多 64 个字符，与 merchant_code 成对填写。
        apply_id: 微信支付申请单号，按单号查询时最多 32 个字符。与 merchant_code 必须且只能选一项。
    """

    merchant_code: NotRequired[str]
    out_request_no: NotRequired[str]
    apply_id: NotRequired[str]


class EcommerceSubjectChangeRevokeParams(TypedDict):
    """EcommerceSubjectChangeRevokeParams 请求字段.

    Attributes:
        apply_id: 微信支付生成的主体变更申请单号。必填，最多 64 个字符。
    """

    apply_id: str


class EcommerceSubjectChangeGetByMerchantCodeParams(TypedDict):
    """EcommerceSubjectChangeGetByMerchantCodeParams 请求字段.

    Attributes:
        merchant_code: 按业务编号查询时还须传 out_request_no。必填，与 out_request_no 成对填写。
        out_request_no: 商户业务申请编号，与 merchant_code 一起传入。必填，最多 64 个字符，与 merchant_code 成对填写。
    """

    merchant_code: str
    out_request_no: str


class EcommerceSubjectChangeGetByApplyIdParams(TypedDict):
    """EcommerceSubjectChangeGetByApplyIdParams 请求字段.

    Attributes:
        apply_id: 微信支付申请单号，按单号查询时最多 32 个字符。必填。
    """

    apply_id: str


for _model in (
    EcommerceSubjectChangeCreateParams,
    EcommerceSubjectChangeLicense,
    EcommerceSubjectChangeCertificate,
    EcommerceSubjectChangeFinance,
    EcommerceSubjectChangeLegalPerson,
    EcommerceSubjectChangeOwner,
    EcommerceSubjectChangeAddition,
    EcommerceSubjectChangeGetParams,
    EcommerceSubjectChangeRevokeParams,
    EcommerceSubjectChangeGetByMerchantCodeParams,
    EcommerceSubjectChangeGetByApplyIdParams,
):
    _model.__module__ = f"{__package__}.requests"
