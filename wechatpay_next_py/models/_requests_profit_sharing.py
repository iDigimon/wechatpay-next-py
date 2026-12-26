"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class ProfitSharingRemainingParams(TypedDict):
    """ProfitSharingRemainingParams 请求字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    transaction_id: str


class ProfitSharingMaxRatioParams(TypedDict):
    """ProfitSharingMaxRatioParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    sub_mchid: str


class ProfitSharingGetParams(TypedDict):
    """ProfitSharingGetParams 请求字段.

    Attributes:
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    out_order_no: str
    transaction_id: str


class PartnerProfitSharingGetParams(TypedDict):
    """PartnerProfitSharingGetParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
    """

    sub_mchid: str
    out_order_no: str
    transaction_id: str


class ProfitSharingAllocation(TypedDict):
    """ProfitSharingAllocation 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必填，最多 64 个字符。
        name: 传入明文，由 SDK 加密。商户填全称或开户人姓名，个人姓名可选。选填，最多 1024 个字符。
        amount: 分给该接收方的金额，正整数分。必填。
        description: 分给该接收方的款项用途说明。必填，最多 80 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str
    name: NotRequired[str]
    amount: int
    description: str


class PartnerProfitSharingAllocation(TypedDict):
    """PartnerProfitSharingAllocation 请求字段.

    Attributes:
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必填，最多 64 个字符。
        name: 传入明文，由 SDK 加密。商户填全称或开户人姓名，个人姓名可选。选填，最多 1024 个字符。
        amount: 分给该接收方的金额，正整数分。必填。
        description: 分给该接收方的款项用途说明。必填，最多 80 个字符。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
    """

    account: str
    name: NotRequired[str]
    amount: int
    description: str
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]


class ProfitSharingCreateParams(TypedDict):
    """ProfitSharingCreateParams 请求字段.

    Attributes:
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        receivers: 每次 1 至 50 个接收方，不能重复。个人 OpenID 应属于客户端应用。必填。
        unfreeze_unsplit: 是否在分账后解冻剩余资金。解冻后不再分账，选择 true 时不能把出资商户列为接收方。必填。
    """

    out_order_no: str
    transaction_id: str
    receivers: list[ProfitSharingAllocation]
    unfreeze_unsplit: bool


class PartnerProfitSharingCreateParams(TypedDict):
    """PartnerProfitSharingCreateParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        sub_appid: 特约商户 AppID。使用 PERSONAL_SUB_OPENID 时必填。
        receivers: 每次 1 至 50 个接收方，不能重复。一笔请求的所有个人 OpenID 须来自同一应用。必填。
        unfreeze_unsplit: 是否在分账后解冻剩余资金。解冻后不再分账，选择 true 时不能把出资商户列为接收方。必填。
    """

    sub_mchid: str
    out_order_no: str
    transaction_id: str
    sub_appid: NotRequired[str]
    receivers: list[PartnerProfitSharingAllocation]
    unfreeze_unsplit: bool


class ProfitSharingUnfreezeParams(TypedDict):
    """ProfitSharingUnfreezeParams 请求字段.

    Attributes:
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        description: 解冻订单剩余待分资金的原因。必填，最多 80 个字符。
    """

    out_order_no: str
    transaction_id: str
    description: str


class PartnerProfitSharingUnfreezeParams(TypedDict):
    """PartnerProfitSharingUnfreezeParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必填。
        description: 解冻订单剩余待分资金的原因。必填，最多 80 个字符。
    """

    sub_mchid: str
    out_order_no: str
    transaction_id: str
    description: str


class ProfitSharingBillParams(TypedDict):
    """ProfitSharingBillParams 请求字段.

    Attributes:
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]


class PartnerProfitSharingBillParams(TypedDict):
    """PartnerProfitSharingBillParams 请求字段.

    Attributes:
        sub_mchid: 按出资商户筛选。省略时申请全部特约商户分账账单。选填。
        bill_date: 账单日期，格式 YYYY-MM-DD。微信支付仅提供最近三个月的账单。必填，最多 10 个字符。
        tar_type: 指定 GZIP 后，下载方法会在校验时自动解压。选填。
    """

    sub_mchid: NotRequired[str]
    bill_date: str
    tar_type: NotRequired[Literal["GZIP"]]


class ProfitSharingReceiverDeleteParams(TypedDict):
    """ProfitSharingReceiverDeleteParams 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        account: 待删除的商户号或商户应用下的 OpenID。必填，最多 64 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str


class PartnerProfitSharingReceiverDeleteParams(TypedDict):
    """PartnerProfitSharingReceiverDeleteParams 请求字段.

    Attributes:
        account: 待删除的商户号、服务商应用下的 OpenID 或子商户应用下的 OpenID。必填，最多 64 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 子商户 AppID。使用 PERSONAL_SUB_OPENID 时必填。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
    """

    account: str
    sub_mchid: str
    sub_appid: NotRequired[str]
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]


class ProfitSharingReceiverAddParams(TypedDict):
    """ProfitSharingReceiverAddParams 请求字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        account: 接收方商户号或商户应用下的 OpenID。必填，最多 64 个字符。
        name: 商户全称（小微商户或个体户填开户人姓名）必填，个人姓名选填。传明文，SDK 加密。最多 1024 个字符。
        relation_type: 商户与分账接收方的关系。必填。
        custom_relation: 自定义分账关系，选择 CUSTOM 时必填，最多 10 个字。最多 10 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str
    name: NotRequired[str]
    relation_type: Literal[
        "STORE",
        "STAFF",
        "STORE_OWNER",
        "PARTNER",
        "HEADQUARTER",
        "BRAND",
        "DISTRIBUTOR",
        "USER",
        "SUPPLIER",
        "CUSTOM",
    ]
    custom_relation: NotRequired[str]


class PartnerProfitSharingReceiverAddParams(TypedDict):
    """PartnerProfitSharingReceiverAddParams 请求字段.

    Attributes:
        account: 接收方商户号、服务商应用下的 OpenID 或子商户应用下的 OpenID。必填，最多 64 个字符。
        name: 商户全称（小微商户或个体户填开户人姓名）必填，个人姓名选填。传明文，SDK 加密。最多 1024 个字符。
        custom_relation: 自定义分账关系，选择 CUSTOM 时必填，最多 10 个字。最多 10 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        sub_appid: 子商户 AppID。使用 PERSONAL_SUB_OPENID 时必填。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必填。
        relation_type: 商户与分账接收方的关系。必填。
    """

    account: str
    name: NotRequired[str]
    custom_relation: NotRequired[str]
    sub_mchid: str
    sub_appid: NotRequired[str]
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    relation_type: Literal[
        "SERVICE_PROVIDER",
        "STORE",
        "STAFF",
        "STORE_OWNER",
        "PARTNER",
        "HEADQUARTER",
        "BRAND",
        "DISTRIBUTOR",
        "USER",
        "SUPPLIER",
        "CUSTOM",
    ]


class ProfitSharingReturnCreateParams(TypedDict):
    """ProfitSharingReturnCreateParams 请求字段.

    Attributes:
        order_id: 微信支付分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。与 order_id 必须且只能选一项。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
    """

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str
    return_mchid: str
    amount: int
    description: str


class PartnerProfitSharingReturnCreateParams(TypedDict):
    """PartnerProfitSharingReturnCreateParams 请求字段.

    Attributes:
        order_id: 微信支付分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。与 order_id 必须且只能选一项。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        sub_mchid: 原分账出资的特约商户号，回退资金由该商户接收。必填。
    """

    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    sub_mchid: str


class ProfitSharingReturnGetParams(TypedDict):
    """ProfitSharingReturnGetParams 请求字段.

    Attributes:
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    out_return_no: str
    out_order_no: str


class PartnerProfitSharingReturnGetParams(TypedDict):
    """PartnerProfitSharingReturnGetParams 请求字段.

    Attributes:
        sub_mchid: 原分账出资的特约商户号，回退资金由该商户接收。必填。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    sub_mchid: str
    out_return_no: str
    out_order_no: str


class ProfitSharingReturnCreateByOrderIdParams(TypedDict):
    """ProfitSharingReturnCreateByOrderIdParams 请求字段.

    Attributes:
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        order_id: 微信支付分账单号。必填，最多 64 个字符。
    """

    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    order_id: str


class ProfitSharingReturnCreateByOutOrderNoParams(TypedDict):
    """ProfitSharingReturnCreateByOutOrderNoParams 请求字段.

    Attributes:
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    out_order_no: str


class PartnerProfitSharingReturnCreateByOrderIdParams(TypedDict):
    """PartnerProfitSharingReturnCreateByOrderIdParams 请求字段.

    Attributes:
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        sub_mchid: 原分账出资的特约商户号，回退资金由该商户接收。必填。
        order_id: 微信支付分账单号。必填，最多 64 个字符。
    """

    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    sub_mchid: str
    order_id: str


class PartnerProfitSharingReturnCreateByOutOrderNoParams(TypedDict):
    """PartnerProfitSharingReturnCreateByOutOrderNoParams 请求字段.

    Attributes:
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必填。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必填。
        amount: 回退金额，单位为分。累计回退额不得超过原接收方分得的金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        sub_mchid: 原分账出资的特约商户号，回退资金由该商户接收。必填。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必填。
    """

    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    sub_mchid: str
    out_order_no: str


for _model in (
    ProfitSharingRemainingParams,
    ProfitSharingMaxRatioParams,
    ProfitSharingGetParams,
    PartnerProfitSharingGetParams,
    ProfitSharingAllocation,
    PartnerProfitSharingAllocation,
    ProfitSharingCreateParams,
    PartnerProfitSharingCreateParams,
    ProfitSharingUnfreezeParams,
    PartnerProfitSharingUnfreezeParams,
    ProfitSharingBillParams,
    PartnerProfitSharingBillParams,
    ProfitSharingReceiverDeleteParams,
    PartnerProfitSharingReceiverDeleteParams,
    ProfitSharingReceiverAddParams,
    PartnerProfitSharingReceiverAddParams,
    ProfitSharingReturnCreateParams,
    PartnerProfitSharingReturnCreateParams,
    ProfitSharingReturnGetParams,
    PartnerProfitSharingReturnGetParams,
    ProfitSharingReturnCreateByOrderIdParams,
    ProfitSharingReturnCreateByOutOrderNoParams,
    PartnerProfitSharingReturnCreateByOrderIdParams,
    PartnerProfitSharingReturnCreateByOutOrderNoParams,
):
    _model.__module__ = f"{__package__}.requests"
