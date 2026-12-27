"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Union

from typing_extensions import NotRequired, TypedDict

from ._requests_shared import RefundSource


class EcommerceApplicationLicense(TypedDict):
    """EcommerceApplicationLicense 请求字段.

    Attributes:
        cert_type: 证书类型。选填。
        business_license_copy: 营业执照扫描件。必填。
        business_license_number: 营业执照注册号。必填。
        merchant_name: 商户名称。必填，最多 128 个字符。
        legal_person: 经营者/法定代表人姓名。必填，最多 100 个字符。
        company_address: 注册地址。选填，最多 512 个字符。
        business_time: 有效期的 JSON 数组字符串，包含开始日期和结束日期，长期有效时第二项填“长期”。选填。
    """

    cert_type: NotRequired[
        Literal[
            "CERTIFICATE_TYPE_2388",
            "CERTIFICATE_TYPE_2389",
            "CERTIFICATE_TYPE_2394",
            "CERTIFICATE_TYPE_2395",
            "CERTIFICATE_TYPE_2396",
            "CERTIFICATE_TYPE_2399",
            "CERTIFICATE_TYPE_2400",
            "CERTIFICATE_TYPE_2520",
            "CERTIFICATE_TYPE_2521",
            "CERTIFICATE_TYPE_2522",
        ]
    ]
    business_license_copy: str
    business_license_number: str
    merchant_name: str
    legal_person: str
    company_address: NotRequired[str]
    business_time: NotRequired[str]


class EcommerceApplicationFinance(TypedDict):
    """EcommerceApplicationFinance 请求字段.

    Attributes:
        finance_type: 金融机构类型。必填。
        finance_license_pics: 金融机构许可证图片。必填。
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


class EcommerceApplicationIdCard(TypedDict):
    """EcommerceApplicationIdCard 请求字段.

    Attributes:
        id_card_copy: 身份证人像面照片。必填。
        id_card_national: 身份证国徽面照片。必填。
        id_card_name: 身份证姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        id_card_number: 身份证号码。传入明文，SDK 在签名前加密。必填，最多 18 个字符。
        id_card_valid_time_begin: 身份证开始时间。必填，最多 10 个字符。
        id_card_valid_time: 身份证结束时间。必填，最多 10 个字符。
    """

    id_card_copy: str
    id_card_national: str
    id_card_name: str
    id_card_number: str
    id_card_valid_time_begin: str
    id_card_valid_time: str


class EcommerceApplicationIdDocument(TypedDict):
    """EcommerceApplicationIdDocument 请求字段.

    Attributes:
        id_doc_name: 证件姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        id_doc_number: 证件号码。传入明文，SDK 在签名前加密。必填，最多 18 个字符。
        id_doc_copy: 证件正面照片。必填。
        id_doc_copy_back: 证件反面照片。选填。
        doc_period_begin: 证件开始日期。必填，最多 10 个字符。
        doc_period_end: 证件结束日期。必填，最多 10 个字符。
    """

    id_doc_name: str
    id_doc_number: str
    id_doc_copy: str
    id_doc_copy_back: NotRequired[str]
    doc_period_begin: str
    doc_period_end: str


class EcommerceApplicationBeneficialOwner(TypedDict):
    """EcommerceApplicationBeneficialOwner 请求字段.

    Attributes:
        ubo_id_doc_type: 证件类型。必填。
        ubo_id_doc_copy: 证件正面照片。必填。
        ubo_id_doc_copy_back: 证件反面照片。选填。
        ubo_id_doc_name: 证件姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        ubo_id_doc_number: 证件号码。传入明文，SDK 在签名前加密。必填，最多 18 个字符。
        ubo_id_doc_address: 证件居住地址。传入明文，SDK 在签名前加密。必填，最多 512 个字符。
        ubo_id_doc_period_begin: 证件有效期开始时间。必填，最多 10 个字符。
        ubo_id_doc_period_end: 证件有效期结束时间。必填，最多 10 个字符。
    """

    ubo_id_doc_type: Literal[
        "IDENTIFICATION_TYPE_MAINLAND_IDCARD",
        "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
        "IDENTIFICATION_TYPE_HONGKONG",
        "IDENTIFICATION_TYPE_MACAO",
        "IDENTIFICATION_TYPE_TAIWAN",
        "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
        "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
        "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
    ]
    ubo_id_doc_copy: str
    ubo_id_doc_copy_back: NotRequired[str]
    ubo_id_doc_name: str
    ubo_id_doc_number: str
    ubo_id_doc_address: str
    ubo_id_doc_period_begin: str
    ubo_id_doc_period_end: str


class EcommerceApplicationAccount(TypedDict):
    """EcommerceApplicationAccount 请求字段.

    Attributes:
        bank_account_type: 74 对公，75 对私。必填。
        account_bank: 开户银行。其他银行在联行号和开户银行全称中二选一。必填，最多 10 个字符。
        account_name: 开户名称。传入明文，SDK 在签名前加密。必填，最多 128 个字符。
        bank_address_code: 开户银行省市编码。选填，最多 12 个字符。
        bank_branch_id: 开户银行联行号。选填，最多 64 个字符。
        bank_name: 开户银行全称 （含支行）。选填，最多 128 个字符。
        account_number: 银行账号。传入明文，SDK 在签名前加密。必填，最多 128 个字符。
    """

    bank_account_type: Literal["74", "75"]
    account_bank: str
    account_name: str
    bank_address_code: NotRequired[str]
    bank_branch_id: NotRequired[str]
    bank_name: NotRequired[str]
    account_number: str


class EcommerceApplicationContact(TypedDict):
    """EcommerceApplicationContact 请求字段.

    Attributes:
        contact_type: 65 法定代表人，66 经办人。必填。
        contact_name: 超级管理员姓名。传入明文，SDK 在签名前加密。必填，最多 100 个字符。
        contact_id_doc_type: 超级管理员证件类型。选填。
        contact_id_card_number: 超级管理员证件号码。传入明文，SDK 在签名前加密。选填，最多 18 个字符。
        contact_id_doc_copy: 超级管理员证件正面照片。选填。
        contact_id_doc_copy_back: 超级管理员证件反面照片。选填。
        contact_id_doc_period_begin: 超级管理员证件有效期开始时间。选填，最多 10 个字符。
        contact_id_doc_period_end: 超级管理员证件有效期结束时间。选填，最多 10 个字符。
        business_authorization_letter: 业务办理授权函。选填。
        mobile_phone: 超级管理员手机。传入明文，SDK 在签名前加密。必填，最多 20 个字符。
    """

    contact_type: Literal["65", "66"]
    contact_name: str
    contact_id_doc_type: NotRequired[
        Literal[
            "IDENTIFICATION_TYPE_MAINLAND_IDCARD",
            "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
            "IDENTIFICATION_TYPE_HONGKONG",
            "IDENTIFICATION_TYPE_MACAO",
            "IDENTIFICATION_TYPE_TAIWAN",
            "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
            "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
            "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
        ]
    ]
    contact_id_card_number: NotRequired[str]
    contact_id_doc_copy: NotRequired[str]
    contact_id_doc_copy_back: NotRequired[str]
    contact_id_doc_period_begin: NotRequired[str]
    contact_id_doc_period_end: NotRequired[str]
    business_authorization_letter: NotRequired[str]
    mobile_phone: str


class EcommerceApplicationSales(TypedDict):
    """EcommerceApplicationSales 请求字段.

    Attributes:
        store_name: 店铺名称。必填，最多 256 个字符。
        store_url: 可直接访问的 HTTP 或 HTTPS 店铺链接。与 store_qr_code 必须且只能选一项，最多 1024 个字符。
        store_qr_code: 店铺二维码 media_id。与 store_url 必须且只能选一项。
        mini_program_sub_appid: 商家小程序APPID。选填。
    """

    store_name: str
    store_url: NotRequired[str]
    store_qr_code: NotRequired[str]
    mini_program_sub_appid: NotRequired[str]


class EcommerceApplicationSettlement(TypedDict):
    """EcommerceApplicationSettlement 请求字段.

    Attributes:
        settlement_id: 结算规则ID。选填。
        qualification_type: 所属行业。选填，最多 200 个字符。
    """

    settlement_id: NotRequired[int]
    qualification_type: NotRequired[str]


class EcommerceApplicationCreateParams(TypedDict):
    """EcommerceApplicationCreateParams 请求字段.

    Attributes:
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必填，最多 124 个字符。
        organization_type: 主体类型。2401 小微，2500 个人卖家，4 个体户，2 企业，3 事业单位，2502 政府机关，1708 社会组织。必填。
        finance_institution: 是否为金融机构，默认否。选填。
        business_license_info: 营业执照或登记证书。小微和个人卖家不传。选填。
        finance_institution_info: 金融机构须提供许可证资料。选填。
        id_holder_type: 默认为经营者或法定代表人。政府机关和事业单位可选择经办人。选填。
        id_doc_type: 经营者或法定代表人的证件类型，默认大陆身份证。选填。
        authorize_letter_copy: 证件持有人为经办人时提供法定代表人说明函的 media_id。选填。
        id_card_info: 大陆身份证信息。选填。
        id_doc_info: 其他类型证件信息。选填。
        owner: 法定代表人是否为受益人，即将下线，无需填写。选填。
        ubo_info_list: 企业或社会组织的最终受益人，最多 4 人。仅法定代表人为受益人时可省略。选填。
        account_info: 结算账户。对公按营业执照名称核对，对私按经营者姓名核对。必填。
        contact_info: 超级管理员。必填。
        sales_scene_info: 店铺经营场景。必填。
        settlement_info: 结算费率规则和行业。选填。
        merchant_shortname: 买家可见的商户简称，最多 64 个 UTF-8 字节。必填。
        qualifications: 特殊资质 media_id 的 JSON 数组字符串，最多 5 项。选填，最多 1024 个字符。
        business_addition_pics: 补充材料 media_id 的 JSON 数组字符串，最多 15 项。选填，最多 1024 个字符。
        business_addition_desc: 补充说明。个人卖家须按官方要求填写经营期限及收入声明。选填，最多 512 个字符。
    """

    out_request_no: str
    organization_type: Literal["2401", "2500", "4", "2", "3", "2502", "1708"]
    finance_institution: NotRequired[bool]
    business_license_info: NotRequired[EcommerceApplicationLicense]
    finance_institution_info: NotRequired[EcommerceApplicationFinance]
    id_holder_type: NotRequired[Literal["LEGAL", "SUPER"]]
    id_doc_type: NotRequired[
        Literal[
            "IDENTIFICATION_TYPE_MAINLAND_IDCARD",
            "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
            "IDENTIFICATION_TYPE_HONGKONG",
            "IDENTIFICATION_TYPE_MACAO",
            "IDENTIFICATION_TYPE_TAIWAN",
            "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
            "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
            "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
        ]
    ]
    authorize_letter_copy: NotRequired[str]
    id_card_info: NotRequired[EcommerceApplicationIdCard]
    id_doc_info: NotRequired[EcommerceApplicationIdDocument]
    owner: NotRequired[bool]
    ubo_info_list: NotRequired[list[EcommerceApplicationBeneficialOwner]]
    account_info: EcommerceApplicationAccount
    contact_info: EcommerceApplicationContact
    sales_scene_info: EcommerceApplicationSales
    settlement_info: NotRequired[EcommerceApplicationSettlement]
    merchant_shortname: str
    qualifications: NotRequired[str]
    business_addition_pics: NotRequired[str]
    business_addition_desc: NotRequired[str]


class EcommerceApplicationGetParams(TypedDict):
    """EcommerceApplicationGetParams 请求字段.

    Attributes:
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。与 applyment_id 必须且只能选一项，最多 124 个字符。
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。与 out_request_no 必须且只能选一项。
    """

    out_request_no: NotRequired[str]
    applyment_id: NotRequired[Union[int, str]]


class EcommerceApplicationRevokeParams(TypedDict):
    """EcommerceApplicationRevokeParams 请求字段.

    Attributes:
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。与 applyment_id 必须且只能选一项，最多 124 个字符。
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。与 out_request_no 必须且只能选一项。
    """

    out_request_no: NotRequired[str]
    applyment_id: NotRequired[Union[int, str]]


class EcommerceCancellationValidateParams(TypedDict):
    """EcommerceCancellationValidateParams 请求字段.

    Attributes:
        sub_mchid: 需核验注销资格的二级商户号，提交前重新确认。必填。
    """

    sub_mchid: str


class EcommerceCancellationBankAccount(TypedDict):
    """EcommerceCancellationBankAccount 请求字段.

    Attributes:
        account_name: 开户名称明文，SDK 加密后提交。必填，最多 2048 个字符。
        account_bank: 开户银行名称，请根据开户行资料决定是否需要支行。必填，最多 128 个字符。
        bank_branch_id: 支行联行号，与开户银行全称二选一。选填，最多 128 个字符。
        bank_branch_name: 开户银行全称，含支行。选填，最多 128 个字符。
        account_number: 银行账号明文，只能包含数字，SDK 加密后提交。必填，最多 2048 个字符。
    """

    account_name: str
    account_bank: str
    bank_branch_id: NotRequired[str]
    bank_branch_name: NotRequired[str]
    account_number: str


class EcommerceCancellationIdentity(TypedDict):
    """EcommerceCancellationIdentity 请求字段.

    Attributes:
        id_doc_type: 开户人的证件类型。必填。
        identification_name: 证件姓名明文，SDK 加密后提交。必填，最多 2048 个字符。
        identification_no: 证件号码明文，SDK 加密后提交。必填，最多 2048 个字符。
    """

    id_doc_type: Literal[
        "IDENTIFICATION_TYPE_ID_CARD",
        "IDENTIFICATION_TYPE_OVERSEA_PASSPORT",
        "IDENTIFICATION_TYPE_HONGKONG_PASSPORT",
        "IDENTIFICATION_TYPE_MACAO_PASSPORT",
        "IDENTIFICATION_TYPE_TAIWAN_PASSPORT",
        "IDENTIFICATION_TYPE_FOREIGN_RESIDENT",
        "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
        "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
    ]
    identification_name: str
    identification_no: str


class EcommerceCancellationPayee(TypedDict):
    """EcommerceCancellationPayee 请求字段.

    Attributes:
        account_type: 对公账户或对私银行卡。必填。
        bank_account_info: 注销提现的收款银行账户信息。必填。
        identity_info: 对私银行卡开户人的身份证件信息。选填。
    """

    account_type: Literal["ACCOUNT_TYPE_CORPORATE", "ACCOUNT_TYPE_PERSONAL"]
    bank_account_info: EcommerceCancellationBankAccount
    identity_info: NotRequired[EcommerceCancellationIdentity]


class EcommerceCancellationProof(TypedDict):
    """EcommerceCancellationProof 请求字段.

    Attributes:
        proof_media_type: 注销提现申请的证明材料类型。必填。
        proof_media: 预先上传的付款申请材料图片 MediaID。必填，最多 1024 个字符。
    """

    proof_media_type: Literal["WITHDRAWAL_APPLICATION"]
    proof_media: str


class EcommerceCancellationCreateParams(TypedDict):
    """EcommerceCancellationCreateParams 请求字段.

    Attributes:
        sub_mchid: 申请注销的二级商户号。请先核实资质、冻结资金及商户意愿。必填。
        out_request_no: 商户注销申请单号。服务商下唯一的 1 至 32 位字母或数字。必填，最多 32 个字符。
        withdraw: 申请提现时传 APPLY_WITHDRAW 并提供收款账户。选填。
        payee_info: 提现收款账户。账户类型须符合主体及经营证照状态要求。选填。
        proof_medias: 提现申请书材料。请根据主体、证照状态和是否再次提现判断是否必填。
        additional_materials: 其他补充材料，最多 10 个图片 MediaID。选填，每项最多 1024 个字符。
        remark: 付款备注，限 32 个数字、字母或汉字。选填，最多 32 个字符。
    """

    sub_mchid: str
    out_request_no: str
    withdraw: NotRequired[Literal["NOT_APPLY_WITHDRAW", "APPLY_WITHDRAW"]]
    payee_info: NotRequired[EcommerceCancellationPayee]
    proof_medias: NotRequired[list[EcommerceCancellationProof]]
    additional_materials: NotRequired[list[str]]
    remark: NotRequired[str]


class EcommerceCancellationGetParams(TypedDict):
    """EcommerceCancellationGetParams 请求字段.

    Attributes:
        out_request_no: 提交时使用的商户注销申请单号。与 applyment_id 必须且只能选一项，最多 32 个字符。
        applyment_id: 微信支付返回的注销提现申请单号，按原始字符串传入。与 out_request_no 必须且只能选一项，最多 32 个字符。
    """

    out_request_no: NotRequired[str]
    applyment_id: NotRequired[str]


class EcommerceSubjectListParams(TypedDict):
    """EcommerceSubjectListParams 请求字段.

    Attributes:
        cert_number: 主体证件号码明文，SDK 加密并编码后放入查询串。必填，最多 512 个字符。
        limit: 分页大小，默认 20，最大 200。选填。
        offset: 从 0 开始的分页偏移量。选填。
        organization_type: 证件对应的主体类型。必填。
    """

    cert_number: str
    limit: NotRequired[int]
    offset: NotRequired[int]
    organization_type: Literal[
        "SUBJECT_TYPE_ENTERPRISE",
        "SUBJECT_TYPE_INSTITUTIONS_CLONED",
        "SUBJECT_TYPE_INDIVIDUAL",
        "SUBJECT_TYPE_OTHERS",
        "SUBJECT_TYPE_GOVERNMENT",
        "SUBJECT_TYPE_MICRO",
    ]


class EcommerceSharingGetParams(TypedDict):
    """EcommerceSharingGetParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        out_order_no: 平台唯一的商户分账单号。分账与解冻分别使用不同编号。必填。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str


class EcommerceSharingAllocation(TypedDict):
    """EcommerceSharingAllocation 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        receiver_account: 接收方商户号或平台客户端 AppID 下的 OpenID。必填，最多 64 个字符。
        amount: 分给接收方的正整数分。合计不得超过可分金额及分账比例上限。必填。
        description: 分给该接收方的款项用途说明。必填，最多 80 个字符。
        receiver_name: 商户填全称或开户人姓名，个人姓名可选。SDK 加密明文后发送。选填，最多 10240 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    receiver_account: str
    amount: int
    description: str
    receiver_name: NotRequired[str]


class EcommerceSharingCreateParams(TypedDict):
    """EcommerceSharingCreateParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        receivers: 每次 1 至 50 名接收方，不能重复。使用个人 OpenID 时须配置平台 appId。必填。
        finish: 为 true 时仅能分给平台商户，剩余款项退回二级商户，此后无法再分账。必填。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    receivers: list[EcommerceSharingAllocation]
    finish: bool


class EcommerceSharingReturnGetParams(TypedDict):
    """EcommerceSharingReturnGetParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号。原分账单号用 order_id 和 out_order_no 之一指定。必填。
        order_id: 微信支付分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。与 order_id 必须且只能选一项。
    """

    sub_mchid: str
    out_return_no: str
    order_id: NotRequired[str]
    out_order_no: NotRequired[str]


class EcommerceSharingReturnCreateParams(TypedDict):
    """EcommerceSharingReturnCreateParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        order_id: 微信支付分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。与 order_id 必须且只能选一项。
        return_mchid: 原分账接收方商户号，不支持个人回退。必填。
        amount: 回退金额，单位为分。累计回退不得超过该商户接收成功的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        transaction_id: 微信支付订单号。超过六个月的订单必须提供。
    """

    sub_mchid: str
    out_return_no: str
    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    return_mchid: str
    amount: int
    description: str
    transaction_id: NotRequired[str]


class EcommerceSharingUnfreezeParams(TypedDict):
    """EcommerceSharingUnfreezeParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        description: 解冻原因。换用新的分账单号请求解冻，再以该编号查询。必填，最多 80 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    description: str


class EcommerceSharingRemainingParams(TypedDict):
    """EcommerceSharingRemainingParams 请求字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    transaction_id: str


class EcommerceSharingReceiverDeleteParams(TypedDict):
    """EcommerceSharingReceiverDeleteParams 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        account: 平台共享的接收方商户号或平台客户端 AppID 下的 OpenID。必填，最多 64 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str


class EcommerceSharingReceiverAddParams(TypedDict):
    """EcommerceSharingReceiverAddParams 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        account: 接收方商户号或平台客户端 AppID 下的 OpenID。必填，最多 64 个字符。
        name: 传入商户全称或开户人姓名。个人姓名可选。SDK 按分账常见问题的要求加密。选填，最多 256 个字符。
        relation_type: 整个平台共享接收方关系。添加前须取得授权。必填。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str
    name: NotRequired[str]
    relation_type: Literal[
        "SUPPLIER", "DISTRIBUTOR", "SERVICE_PROVIDER", "PLATFORM", "OTHERS"
    ]


class EcommerceSubsidyCancelParams(TypedDict):
    """EcommerceSubsidyCancelParams 请求字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填，最多 64 个字符。
        description: 取消补差的原因。必填，最多 80 个字符。
    """

    sub_mchid: str
    transaction_id: str
    description: str


class EcommerceSubsidyCreateParams(TypedDict):
    """EcommerceSubsidyCreateParams 请求字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填，最多 64 个字符。
        description: 平台向二级商户补差的原因。必填，最多 80 个字符。
        amount: 单位分，与下单值一致。已发生退款时可减少，不得超过原值。必填。
        out_subsidy_no: 商户系统唯一，仅限英文字母、数字和 _-|*@。重入时沿用原单号和原始参数。选填。
    """

    sub_mchid: str
    transaction_id: str
    description: str
    amount: int
    out_subsidy_no: NotRequired[str]


class EcommerceSubsidyReturnParams(TypedDict):
    """EcommerceSubsidyReturnParams 请求字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填，最多 64 个字符。
        description: 补差款退回的原因。必填，最多 80 个字符。
        out_order_no: 唯一的商户补差回退单号，同一退款单仅能回退一次。必填。
        refund_id: 微信退款单号，仅用户账户异常无法退款时可省略。选填，最多 64 个字符。
        amount: 补差回退金额，单位为分。须核对累计回退金额不超过该单已补差金额。必填。
        subsidy_id: 微信支付生成的补差单号。选填，最多 64 个字符。
        from_: 指定出资时限一个账户，金额等于本次回退金额。选填。
    """

    sub_mchid: str
    transaction_id: str
    description: str
    out_order_no: str
    refund_id: NotRequired[str]
    amount: int
    subsidy_id: NotRequired[str]
    from_: NotRequired[list[RefundSource]]


class EcommerceRefundRequestAmount(TypedDict):
    """EcommerceRefundRequestAmount 请求字段.

    Attributes:
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必填。
        from_: 指定出资账户，账户不可重复，合计等于本次退款。平台垫付时不可同时指定多个账户。选填。
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必填。
        currency: 币种为人民币，可省略。选填。
    """

    refund: int
    from_: NotRequired[list[RefundSource]]
    total: int
    currency: NotRequired[Literal["CNY"]]


class EcommerceRefundCreateParams(TypedDict):
    """EcommerceRefundCreateParams 请求字段.

    Attributes:
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。与 transaction_id 必须且只能选一项。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。与 out_trade_no 必须且只能选一项。
        sub_mchid: 二级商户收款时必填。平台 sp_appid 由客户端配置注入。
        sub_appid: 二级商户的应用标识，须与平台建立绑定关系。选填。
        out_refund_no: 平台商户号下全局唯一。重试保持原单号及全部参数。必填。
        reason: 退款原因，最多 80 个字符。微信支付会向用户展示。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        refund_account: 申请允许平台垫付时传 REFUND_SOURCE_PARTNER_ADVANCE，实际出资方以应答或查单为准。选填。
        funds_account: 按订单状态选择可用余额、个人收款未结算资金或预付资金。与 amount.from 互斥。选填。
    """

    out_trade_no: NotRequired[str]
    transaction_id: NotRequired[str]
    sub_mchid: NotRequired[str]
    sub_appid: NotRequired[str]
    out_refund_no: str
    reason: NotRequired[str]
    amount: EcommerceRefundRequestAmount
    notify_url: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_PARTNER_ADVANCE", "REFUND_SOURCE_SUB_MERCHANT"]
    ]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]


class EcommerceRefundGetParams(TypedDict):
    """EcommerceRefundGetParams 请求字段.

    Attributes:
        sub_mchid: 原交易的二级商户号，两种查询方式均须提供。必填。
        refund_id: 微信支付退款单号。与 out_refund_no 必须且只能选一项。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。与 refund_id 必须且只能选一项。
    """

    sub_mchid: str
    refund_id: NotRequired[str]
    out_refund_no: NotRequired[str]


class EcommerceRefundAdvanceParams(TypedDict):
    """EcommerceRefundAdvanceParams 请求字段.

    Attributes:
        refund_id: 平台垫付对应的微信支付退款单号。必填。
        sub_mchid: 原退款单的二级商户号，即回补出款方。必填。
    """

    refund_id: str
    sub_mchid: str


class EcommerceRefundAbnormalParams(TypedDict):
    """EcommerceRefundAbnormalParams 请求字段.

    Attributes:
        refund_id: 状态为 ABNORMAL 的微信支付退款单号。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
        type: 个人收款仅支持用户银行卡。退款至用户须填写指定借记卡类型、卡号与姓名，后两项由 SDK 加密。必填。
        bank_type: 退款收款银行卡的开户银行编码。选填。
        bank_account: 退款收款人的银行卡号，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
        real_name: 退款收款人的真实姓名，传入明文。选填，最多 1024 个字符，由 SDK 按接口要求加密。
        sub_mchid: 原退款单的二级商户号。必填。
    """

    refund_id: str
    out_refund_no: str
    type: Literal["USER_BANK_CARD", "MERCHANT_BANK_CARD"]
    bank_type: NotRequired[
        Literal[
            "CMB_DEBIT",
            "COMM_DEBIT",
            "ABC_DEBIT",
            "CCB_DEBIT",
            "ICBC_DEBIT",
            "BOC_DEBIT",
            "PAB_DEBIT",
            "SPDB_DEBIT",
            "CITIC_DEBIT",
            "CEB_DEBIT",
            "CMBC_DEBIT",
            "CIB_DEBIT",
            "GDB_DEBIT",
            "PSBC_DEBIT",
            "NBCB_DEBIT",
        ]
    ]
    bank_account: NotRequired[str]
    real_name: NotRequired[str]
    sub_mchid: str


class EcommerceBalanceSubMerchantGetParams(TypedDict):
    """EcommerceBalanceSubMerchantGetParams 请求字段.

    Attributes:
        sub_mchid: 平台收付通二级商户号，由微信支付分配。必填。
        account_type: 二级商户实时余额另支持 DEPOSIT 保证金账户。按账户对账时请显式指定。选填。
    """

    sub_mchid: str
    account_type: NotRequired[Literal["BASIC", "OPERATION", "FEES", "DEPOSIT"]]


class EcommerceBalanceSubMerchantDayEndParams(TypedDict):
    """EcommerceBalanceSubMerchantDayEndParams 请求字段.

    Attributes:
        sub_mchid: 平台收付通二级商户号，由微信支付分配。必填。
        date: 二级商户日终余额必填日期，YYYY-MM-DD。可查近 90 天，建议次日上午 10 点后查询。最多 10 个字符。
        account_type: 二级商户日终余额只支持基本账户或保证金账户，省略时默认 BASIC。选填。
    """

    sub_mchid: str
    date: str
    account_type: NotRequired[Literal["BASIC", "DEPOSIT"]]


class EcommerceWithdrawalSubMerchantCreateParams(TypedDict):
    """EcommerceWithdrawalSubMerchantCreateParams 请求字段.

    Attributes:
        sub_mchid: 发起预约提现的二级商户号。必填。
        out_request_no: 商户预约提现单号，1 至 32 位字母或数字。提交前保存原单号和全部参数，结果不明时按原单号查询。必填。
        amount: 预约提现金额，单位分，最大 8 亿元。必填。
        remark: 商户提现备注，最多 56 个字符。选填。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。选填，最多 32 个字符。
        account_type: 出款账户类型。BASIC 为基本账户，FEES 为手续费账户，OPERATION 为运营账户。选填。
        notify_url: 提现结果通知地址，须为公网可访问的 HTTPS 地址，不能带查询参数。选填，最多 256 个字符。
    """

    sub_mchid: str
    out_request_no: str
    amount: int
    remark: NotRequired[str]
    bank_memo: NotRequired[str]
    account_type: NotRequired[Literal["BASIC", "FEES", "OPERATION"]]
    notify_url: NotRequired[str]


class EcommerceWithdrawalSubMerchantGetParams(TypedDict):
    """EcommerceWithdrawalSubMerchantGetParams 请求字段.

    Attributes:
        sub_mchid: 原预约提现的二级商户号。必填。
        out_request_no: 发起预约时使用的商户单号，可查询 90 日内的单据。与 withdraw_id 必须且只能选一项。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。与 out_request_no 必须且只能选一项，最多 128 个字符。
    """

    sub_mchid: str
    out_request_no: NotRequired[str]
    withdraw_id: NotRequired[str]


class EcommerceFundFlowBillParams(TypedDict):
    """EcommerceFundFlowBillParams 请求字段.

    Attributes:
        bill_date: 资金流水日期，格式 YYYY-MM-DD。可申请三个月以内的账单。必填，最多 10 个字符。
        account_type: ALL 汇总平台下所有二级商户的全部账户，不接受 sub_mchid。必填。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
        algorithm: 逐片解密并校验原文摘要。SM4_GCM 需要当前 OpenSSL 提供 SM4-GCM。必填。
    """

    bill_date: str
    account_type: Literal["ALL"]
    tar_type: NotRequired[Literal["GZIP"]]
    algorithm: Literal["AEAD_AES_256_GCM", "SM4_GCM"]


class LegacyCancellationForm(TypedDict):
    """LegacyCancellationForm 请求字段.

    Attributes:
        application_type: 仅接受现行平台与子商户注销申请书。必填。
        application_media_id: 旧流程注销专用图片上传接口返回的 media_id。必填。
    """

    application_type: Literal[
        "SP_CANCEL_ACCOUNT_APPLICATION", "SUB_CANCEL_ACCOUNT_APPLICATION"
    ]
    application_media_id: str


class LegacyCancellationCreateParams(TypedDict):
    """LegacyCancellationCreateParams 请求字段.

    Attributes:
        sub_mchid: 申请注销的二级商户号。旧流程将逐步下线。必填。
        out_apply_no: 服务商维度唯一的注销申请单号，仅限字母和数字。必填，最多 32 个字符。
        application_info: 分别提供一份平台与子商户的新版本申请书，材料次序不限。必填。
    """

    sub_mchid: str
    out_apply_no: str
    application_info: list[LegacyCancellationForm]


class LegacyCancellationGetParams(TypedDict):
    """LegacyCancellationGetParams 请求字段.

    Attributes:
        out_apply_no: 旧流程商户注销申请单号，请使用原编号。必填，最多 32 个字符。
    """

    out_apply_no: str


class LegacyCancellationUploadParams(TypedDict):
    """LegacyCancellationUploadParams 请求字段.

    Attributes:
        filename: 含 JPG、BMP 或 PNG 后缀的文件名，不含路径。必填，最多 128 个字符。
        file: 不超过 2 MiB 的注销申请书图片原始字节。SDK 计算 SHA-256 和签名。必填。
    """

    filename: str
    file: bytes


class EcommerceApplicationGetByOutRequestNoParams(TypedDict):
    """EcommerceApplicationGetByOutRequestNoParams 请求字段.

    Attributes:
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必填，最多 124 个字符。
    """

    out_request_no: str


class EcommerceApplicationGetByApplymentIdParams(TypedDict):
    """EcommerceApplicationGetByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。必填。
    """

    applyment_id: Union[int, str]


class EcommerceApplicationRevokeByOutRequestNoParams(TypedDict):
    """EcommerceApplicationRevokeByOutRequestNoParams 请求字段.

    Attributes:
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必填，最多 124 个字符。
    """

    out_request_no: str


class EcommerceApplicationRevokeByApplymentIdParams(TypedDict):
    """EcommerceApplicationRevokeByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。必填。
    """

    applyment_id: Union[int, str]


class EcommerceCancellationGetByOutRequestNoParams(TypedDict):
    """EcommerceCancellationGetByOutRequestNoParams 请求字段.

    Attributes:
        out_request_no: 提交时使用的商户注销申请单号。必填，最多 32 个字符。
    """

    out_request_no: str


class EcommerceCancellationGetByApplymentIdParams(TypedDict):
    """EcommerceCancellationGetByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付返回的注销提现申请单号，按原始字符串传入。必填，最多 32 个字符。
    """

    applyment_id: str


class EcommerceSharingReturnCreateByOrderIdParams(TypedDict):
    """EcommerceSharingReturnCreateByOrderIdParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方商户号，不支持个人回退。必填。
        amount: 回退金额，单位为分。累计回退不得超过该商户接收成功的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        transaction_id: 微信支付订单号。超过六个月的订单必须提供。
        order_id: 微信支付分账单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    transaction_id: NotRequired[str]
    order_id: str


class EcommerceSharingReturnCreateByOutOrderNoParams(TypedDict):
    """EcommerceSharingReturnCreateByOutOrderNoParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方商户号，不支持个人回退。必填。
        amount: 回退金额，单位为分。累计回退不得超过该商户接收成功的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        transaction_id: 微信支付订单号。超过六个月的订单必须提供。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    sub_mchid: str
    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    transaction_id: NotRequired[str]
    out_order_no: str


class EcommerceSharingReturnGetByOrderIdParams(TypedDict):
    """EcommerceSharingReturnGetByOrderIdParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号。原分账单号用 order_id 和 out_order_no 之一指定。必填。
        order_id: 微信支付分账单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    out_return_no: str
    order_id: str


class EcommerceSharingReturnGetByOutOrderNoParams(TypedDict):
    """EcommerceSharingReturnGetByOutOrderNoParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必填。
        out_return_no: 商户回退单号。原分账单号用 order_id 和 out_order_no 之一指定。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    sub_mchid: str
    out_return_no: str
    out_order_no: str


class EcommerceRefundCreateByOutTradeNoParams(TypedDict):
    """EcommerceRefundCreateByOutTradeNoParams 请求字段.

    Attributes:
        sub_mchid: 二级商户收款时必填。平台 sp_appid 由客户端配置注入。
        sub_appid: 二级商户的应用标识，须与平台建立绑定关系。选填。
        out_refund_no: 平台商户号下全局唯一。重试保持原单号及全部参数。必填。
        reason: 退款原因，最多 80 个字符。微信支付会向用户展示。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        refund_account: 申请允许平台垫付时传 REFUND_SOURCE_PARTNER_ADVANCE，实际出资方以应答或查单为准。选填。
        funds_account: 按订单状态选择可用余额、个人收款未结算资金或预付资金。与 amount.from 互斥。选填。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必填。
    """

    sub_mchid: NotRequired[str]
    sub_appid: NotRequired[str]
    out_refund_no: str
    reason: NotRequired[str]
    amount: EcommerceRefundRequestAmount
    notify_url: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_PARTNER_ADVANCE", "REFUND_SOURCE_SUB_MERCHANT"]
    ]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]
    out_trade_no: str


class EcommerceRefundCreateByTransactionIdParams(TypedDict):
    """EcommerceRefundCreateByTransactionIdParams 请求字段.

    Attributes:
        sub_mchid: 二级商户收款时必填。平台 sp_appid 由客户端配置注入。
        sub_appid: 二级商户的应用标识，须与平台建立绑定关系。选填。
        out_refund_no: 平台商户号下全局唯一。重试保持原单号及全部参数。必填。
        reason: 退款原因，最多 80 个字符。微信支付会向用户展示。选填。
        amount: 原订单及本次申请退款的金额信息，单位为分。必填。
        notify_url: 接收退款结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
        refund_account: 申请允许平台垫付时传 REFUND_SOURCE_PARTNER_ADVANCE，实际出资方以应答或查单为准。选填。
        funds_account: 按订单状态选择可用余额、个人收款未结算资金或预付资金。与 amount.from 互斥。选填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    sub_mchid: NotRequired[str]
    sub_appid: NotRequired[str]
    out_refund_no: str
    reason: NotRequired[str]
    amount: EcommerceRefundRequestAmount
    notify_url: NotRequired[str]
    refund_account: NotRequired[
        Literal["REFUND_SOURCE_PARTNER_ADVANCE", "REFUND_SOURCE_SUB_MERCHANT"]
    ]
    funds_account: NotRequired[Literal["AVAILABLE", "UNSETTLED", "PREPAID"]]
    transaction_id: str


class EcommerceRefundGetByRefundIdParams(TypedDict):
    """EcommerceRefundGetByRefundIdParams 请求字段.

    Attributes:
        sub_mchid: 原交易的二级商户号，两种查询方式均须提供。必填。
        refund_id: 微信支付退款单号。必填。
    """

    sub_mchid: str
    refund_id: str


class EcommerceRefundGetByOutRefundNoParams(TypedDict):
    """EcommerceRefundGetByOutRefundNoParams 请求字段.

    Attributes:
        sub_mchid: 原交易的二级商户号，两种查询方式均须提供。必填。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必填。
    """

    sub_mchid: str
    out_refund_no: str


class EcommerceWithdrawalSubMerchantGetByOutRequestNoParams(TypedDict):
    """EcommerceWithdrawalSubMerchantGetByOutRequestNoParams 请求字段.

    Attributes:
        sub_mchid: 原预约提现的二级商户号。必填。
        out_request_no: 发起预约时使用的商户单号，可查询 90 日内的单据。必填。
    """

    sub_mchid: str
    out_request_no: str


class EcommerceWithdrawalSubMerchantGetByWithdrawIdParams(TypedDict):
    """EcommerceWithdrawalSubMerchantGetByWithdrawIdParams 请求字段.

    Attributes:
        sub_mchid: 原预约提现的二级商户号。必填。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必填，最多 128 个字符。
    """

    sub_mchid: str
    withdraw_id: str


for _model in (
    EcommerceApplicationCreateParams,
    EcommerceApplicationLicense,
    EcommerceApplicationFinance,
    EcommerceApplicationIdCard,
    EcommerceApplicationIdDocument,
    EcommerceApplicationBeneficialOwner,
    EcommerceApplicationAccount,
    EcommerceApplicationContact,
    EcommerceApplicationSales,
    EcommerceApplicationSettlement,
    EcommerceApplicationGetParams,
    EcommerceApplicationRevokeParams,
    EcommerceCancellationValidateParams,
    EcommerceCancellationCreateParams,
    EcommerceCancellationPayee,
    EcommerceCancellationBankAccount,
    EcommerceCancellationIdentity,
    EcommerceCancellationProof,
    EcommerceCancellationGetParams,
    EcommerceSubjectListParams,
    EcommerceSharingGetParams,
    EcommerceSharingAllocation,
    EcommerceSharingCreateParams,
    EcommerceSharingReturnGetParams,
    EcommerceSharingReturnCreateParams,
    EcommerceSharingUnfreezeParams,
    EcommerceSharingRemainingParams,
    EcommerceSharingReceiverDeleteParams,
    EcommerceSharingReceiverAddParams,
    EcommerceSubsidyCancelParams,
    EcommerceSubsidyCreateParams,
    EcommerceSubsidyReturnParams,
    EcommerceRefundRequestAmount,
    EcommerceRefundCreateParams,
    EcommerceRefundGetParams,
    EcommerceRefundAdvanceParams,
    EcommerceRefundAbnormalParams,
    EcommerceBalanceSubMerchantGetParams,
    EcommerceBalanceSubMerchantDayEndParams,
    EcommerceWithdrawalSubMerchantCreateParams,
    EcommerceWithdrawalSubMerchantGetParams,
    EcommerceFundFlowBillParams,
    LegacyCancellationCreateParams,
    LegacyCancellationForm,
    LegacyCancellationGetParams,
    LegacyCancellationUploadParams,
    EcommerceApplicationGetByOutRequestNoParams,
    EcommerceApplicationGetByApplymentIdParams,
    EcommerceApplicationRevokeByOutRequestNoParams,
    EcommerceApplicationRevokeByApplymentIdParams,
    EcommerceCancellationGetByOutRequestNoParams,
    EcommerceCancellationGetByApplymentIdParams,
    EcommerceSharingReturnCreateByOrderIdParams,
    EcommerceSharingReturnCreateByOutOrderNoParams,
    EcommerceSharingReturnGetByOrderIdParams,
    EcommerceSharingReturnGetByOutOrderNoParams,
    EcommerceRefundCreateByOutTradeNoParams,
    EcommerceRefundCreateByTransactionIdParams,
    EcommerceRefundGetByRefundIdParams,
    EcommerceRefundGetByOutRefundNoParams,
    EcommerceWithdrawalSubMerchantGetByOutRequestNoParams,
    EcommerceWithdrawalSubMerchantGetByWithdrawIdParams,
):
    _model.__module__ = f"{__package__}.requests"
