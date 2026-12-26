"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class LegacyCancellationBank(TypedDict):
    """LegacyCancellationBank 请求字段.

    Attributes:
        account_name: 开户名称明文，由 SDK 加密。必填，最多 2048 个字符。
        account_bank: 开户银行名称。必填，最多 128 个字符。
        bank_branch_id: 联行号，其他银行与开户行全称二选一。选填，最多 128 个字符。
        bank_name: 开户银行全称，含支行，旧接口使用 bank_name。选填，最多 128 个字符。
        account_number: 银行账号明文，仅限数字，SDK 加密后发送。必填，最多 2048 个字符。
    """

    account_name: str
    account_bank: str
    bank_branch_id: NotRequired[str]
    bank_name: NotRequired[str]
    account_number: str


class LegacyCancellationIdentity(TypedDict):
    """LegacyCancellationIdentity 请求字段.

    Attributes:
        id_doc_type: 旧接口身份证类型为 IDENTIFICATION_TYPE_IDCARD。必填。
        identification_name: 证件姓名明文，2 至 30 个字符，SDK 加密后发送。必填，最多 30 个字符。
        identification_no: 证件号码明文，由 SDK 加密。必填，最多 2048 个字符。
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
    identification_name: str
    identification_no: str


class LegacyCancellationPayee(TypedDict):
    """LegacyCancellationPayee 请求字段.

    Attributes:
        account_type: 平台收款限对公，个人收款限对私。必填。
        bank_account_info: 实际收款账户。必填。
        identity_info: 对私账户须提供开户人证件。选填。
    """

    account_type: Literal["ACCOUNT_TYPE_CORPORATE", "ACCOUNT_TYPE_PERSONAL"]
    bank_account_info: LegacyCancellationBank
    identity_info: NotRequired[LegacyCancellationIdentity]


class LegacyCancellationProof(TypedDict):
    """LegacyCancellationProof 请求字段.

    Attributes:
        proof_media_type: 材料类型，附件只支持现行第 6、7、8 号模板。必填。
        proof_media: 单张材料图片的 MediaID。必填，最多 1024 个字符。
    """

    proof_media_type: Literal[
        "BASIC_TRANSACTION_INFORMATION",
        "LEGAL_ID_CARD",
        "ID_CARD",
        "BUSINESS_LICENSE_PHOTO",
        "PAYEE_ID_CARD",
        "WECHAT_PAY_WITHDRAWAL_APPLICATION_TYPE_6",
        "WECHAT_PAY_WITHDRAWAL_APPLICATION_TYPE_7",
        "WECHAT_PAY_WITHDRAWAL_APPLICATION_TYPE_8",
    ]
    proof_media: str


class LegacyCancellationProofs(TypedDict):
    """LegacyCancellationProofs 请求字段.

    Attributes:
        proof_payee_media: 按证明材料填写规则提供，使用通用图片上传返回的 MediaID。选填。
    """

    proof_payee_media: NotRequired[list[LegacyCancellationProof]]


class LegacyCancellationAdditional(TypedDict):
    """LegacyCancellationAdditional 请求字段.

    Attributes:
        additional_media: 补充材料图片，最多 10 张。选填，每项最多 1024 个字符。
    """

    additional_media: NotRequired[list[str]]


class LegacyCancellationWithdrawalCreateParams(TypedDict):
    """LegacyCancellationWithdrawalCreateParams 请求字段.

    Attributes:
        sub_mchid: 已注销的出资二级商户号。必填。
        out_account_type: 出款子账户类型。必填。
        amount: 提现金额，单位为分，不得超过出款子账户的实时余额。必填。
        out_request_no: 全局唯一的商户提现申请单号，限 1 至 32 位字母或数字。与注销申请单号区分。必填，最多 32 个字符。
        payee_type: 出资商户、平台、其他商户或个人。须先核实收款主体资格与授权。必填。
        payee_mchid: 非个人收款必填，须与收款对象类型匹配。
        payee_info: 对公或对私收款账户。敏感字段由 SDK 加密。必填。
        proof_media_list: 按收款对象与主体情况提供证明材料。个人收款需提交对应函件。选填。
        additional_materials: 其他补充材料，使用通用图片上传返回的 MediaID。选填。
        remark: 申请说明。避免包含账号、证件号或证件姓名。选填，最多 1024 个字符。
    """

    sub_mchid: str
    out_account_type: Literal["BASIC_ACCOUNT", "OPERATE_ACCOUNT", "MARGIN_ACCOUNT"]
    amount: int
    out_request_no: str
    payee_type: Literal[
        "CONTRIBUTION_MERCHANT",
        "SERVICE_PROVIDER_MERCHANT",
        "OTHER_MERCHANT",
        "INDIVIDUAL",
    ]
    payee_mchid: NotRequired[str]
    payee_info: LegacyCancellationPayee
    proof_media_list: NotRequired[LegacyCancellationProofs]
    additional_materials: NotRequired[LegacyCancellationAdditional]
    remark: NotRequired[str]


class LegacyCancellationWithdrawalGetParams(TypedDict):
    """LegacyCancellationWithdrawalGetParams 请求字段.

    Attributes:
        out_request_no: 原商户提现申请单号。与 applyment_id 必须且只能选一项，最多 32 个字符。
        applyment_id: 原微信支付提现申请单号，按字符串传入。与 out_request_no 必须且只能选一项，最多 32 个字符。
    """

    out_request_no: NotRequired[str]
    applyment_id: NotRequired[str]


class LegacyCancellationWithdrawalGetByOutRequestNoParams(TypedDict):
    """LegacyCancellationWithdrawalGetByOutRequestNoParams 请求字段.

    Attributes:
        out_request_no: 原商户提现申请单号。必填，最多 32 个字符。
    """

    out_request_no: str


class LegacyCancellationWithdrawalGetByApplymentIdParams(TypedDict):
    """LegacyCancellationWithdrawalGetByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 原微信支付提现申请单号，按字符串传入。必填，最多 32 个字符。
    """

    applyment_id: str


for _model in (
    LegacyCancellationWithdrawalCreateParams,
    LegacyCancellationPayee,
    LegacyCancellationBank,
    LegacyCancellationIdentity,
    LegacyCancellationProofs,
    LegacyCancellationProof,
    LegacyCancellationWithdrawalGetParams,
    LegacyCancellationAdditional,
    LegacyCancellationWithdrawalGetByOutRequestNoParams,
    LegacyCancellationWithdrawalGetByApplymentIdParams,
):
    _model.__module__ = f"{__package__}.requests"
