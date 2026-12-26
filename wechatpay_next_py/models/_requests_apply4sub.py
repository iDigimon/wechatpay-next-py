"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class SubSettlementModifyParams(TypedDict):
    """SubSettlementModifyParams 请求字段.

    Attributes:
        sub_mchid: 由本服务商或平台进件且已签约的特约商户号或二级商户号。必填。
        account_type: 小微主体仅支持经营者个人卡，个体工商户可选个人卡或对公账户，企业、机关事业单位及其他组织仅支持对公账户。必填。
        account_bank: 从对应账户类型的银行列表取得的开户银行名称。必填，最多 128 个字符。
        bank_name: 按银行列表的支行要求填写全称（含支行）。其他银行须在此项与联行号中选填一项。最多 128 个字符。
        bank_branch_id: 按银行列表的支行要求填写联行号。其他银行须在此项与开户银行全称中选填一项。最多 128 个字符。
        account_number: 银行账号明文，最多 32 位数字，保留前导零。SDK 加密后发送。必填，最多 32 个字符。
        account_name: 不修改户名可省略。修改时填主体名称或经营者姓名明文，SDK 加密后发送。选填。
    """

    sub_mchid: str
    account_type: Literal["ACCOUNT_TYPE_BUSINESS", "ACCOUNT_TYPE_PRIVATE"]
    account_bank: str
    bank_name: NotRequired[str]
    bank_branch_id: NotRequired[str]
    account_number: str
    account_name: NotRequired[str]


class SubSettlementGetParams(TypedDict):
    """SubSettlementGetParams 请求字段.

    Attributes:
        sub_mchid: 由本服务商或平台进件且已签约的特约商户号或二级商户号。必填。
        account_number_rule: V1 保留前 2 后 2 位（默认），V2 保留前 6 后 4 位。选填。
    """

    sub_mchid: str
    account_number_rule: NotRequired[
        Literal["ACCOUNT_NUMBER_RULE_MASK_V1", "ACCOUNT_NUMBER_RULE_MASK_V2"]
    ]


class SubSettlementGetApplicationParams(TypedDict):
    """SubSettlementGetApplicationParams 请求字段.

    Attributes:
        sub_mchid: 与本次修改申请绑定的特约商户号或二级商户号。必填。
        account_number_rule: V1 保留前 2 后 2 位（默认），V2 保留前 6 后 4 位。选填。
        application_no: 提交结算账户修改申请后微信支付返回的申请单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    account_number_rule: NotRequired[
        Literal["ACCOUNT_NUMBER_RULE_MASK_V1", "ACCOUNT_NUMBER_RULE_MASK_V2"]
    ]
    application_no: str


for _model in (
    SubSettlementModifyParams,
    SubSettlementGetParams,
    SubSettlementGetApplicationParams,
):
    _model.__module__ = f"{__package__}.requests"
