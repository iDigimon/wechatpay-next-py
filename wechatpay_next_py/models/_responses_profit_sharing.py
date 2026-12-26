"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class ProfitSharingRemaining(Response):
    """ProfitSharingRemaining 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        unsplit_amount: 订单剩余待分金额，单位为分，可为零。仍须核对累计金额与分账比例上限。必返。
    """

    transaction_id: str
    unsplit_amount: int


class ProfitSharingMaxRatio(Response):
    """ProfitSharingMaxRatio 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        max_ratio: 特约商户设置的最大分账比例，以万分比表示。2000 表示 20%。必返。
    """

    sub_mchid: str
    max_ratio: int


class ProfitSharingDetail(Response):
    """ProfitSharingDetail 响应字段.

    Attributes:
        amount: 该笔分账明细的金额，单位为分。必返。
        description: 分给该接收方的款项用途说明。必返，最多 80 个字符。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
        result: 接收方结果。PENDING 待处理，SUCCESS 成功，CLOSED 已关闭。必返。
        fail_reason: 平台返回的失败原因。可省略。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        finish_time: 该笔业务处理完毕的时间。必返。
        detail_id: 分账明细单号，可与资金账单的业务凭证号核对。必返，最多 64 个字符。
    """

    amount: int
    description: str
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str
    result: str
    fail_reason: Optional[str] = None
    create_time: str
    finish_time: str
    detail_id: str


class PartnerProfitSharingDetail(Response):
    """PartnerProfitSharingDetail 响应字段.

    Attributes:
        amount: 该笔分账明细的金额，单位为分。必返。
        description: 分给该接收方的款项用途说明。必返，最多 80 个字符。
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
        result: 接收方结果。PENDING 待处理，SUCCESS 成功，CLOSED 已关闭。必返。
        fail_reason: 平台返回的失败原因。可省略。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        finish_time: 该笔业务处理完毕的时间。必返。
        detail_id: 分账明细单号，可与资金账单的业务凭证号核对。必返，最多 64 个字符。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
    """

    amount: int
    description: str
    account: str
    result: str
    fail_reason: Optional[str] = None
    create_time: str
    finish_time: str
    detail_id: str
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]


class ProfitSharingOrder(Response):
    """ProfitSharingOrder 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        state: PROCESSING 需继续查询。FINISHED 仅表示处理完成，须逐笔核对接收方的 result。必返。
        receivers: 各分账接收方的金额及处理结果。必返。
    """

    transaction_id: str
    out_order_no: str
    order_id: str
    state: str
    receivers: list[ProfitSharingDetail]


class PartnerProfitSharingOrder(Response):
    """PartnerProfitSharingOrder 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        state: PROCESSING 需继续查询。FINISHED 仅表示处理完成，须逐笔核对接收方的 result。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        receivers: 各分账接收方的金额及处理结果。必返。
    """

    transaction_id: str
    out_order_no: str
    order_id: str
    state: str
    sub_mchid: str
    receivers: list[PartnerProfitSharingDetail]


class ProfitSharingBill(Response):
    """ProfitSharingBill 响应字段.

    Attributes:
        hash_type: 校验下载文件所用的摘要算法。必返。
        hash_value: 平台给出的文件摘要，按指定算法与下载内容比对。必返，最多 40 个字符。
        download_url: 分账账单链接有效期 30 秒。及时将申请结果原对象交给同一客户端的 bill.download 或 bill.download_to_file。必返，最多 2048 个字符。
    """

    hash_type: Literal["SHA1"]
    hash_value: str
    download_url: str


class ProfitSharingReceiverDeleteResponse(Response):
    """ProfitSharingReceiverDeleteResponse 响应字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str


class PartnerProfitSharingReceiverDeleteResponse(Response):
    """PartnerProfitSharingReceiverDeleteResponse 响应字段.

    Attributes:
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
    """

    account: str
    sub_mchid: str
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]


class ProfitSharingReceiverAddResponse(Response):
    """ProfitSharingReceiverAddResponse 响应字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
        name: 平台返回姓名时，SDK 验签、解密后交付明文。可省略，最多 1024 个字符。
        relation_type: 商户与分账接收方的关系。必返。
        custom_relation: 自定义分账关系，选择 CUSTOM 时必填，最多 10 个字。可省略，最多 10 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str
    name: Optional[str] = None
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
    custom_relation: Optional[str] = None


class PartnerProfitSharingReceiverAddResponse(Response):
    """PartnerProfitSharingReceiverAddResponse 响应字段.

    Attributes:
        account: 分账接收方账号，按接收方类型填写商户号或 OpenID。必返，最多 64 个字符。
        name: 平台返回姓名时，SDK 验签、解密后交付明文。可省略，最多 1024 个字符。
        custom_relation: 自定义分账关系，选择 CUSTOM 时必填，最多 10 个字。可省略，最多 10 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        relation_type: 商户与分账接收方的关系。必返。
    """

    account: str
    name: Optional[str] = None
    custom_relation: Optional[str] = None
    sub_mchid: str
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


class ProfitSharingReturn(Response):
    """ProfitSharingReturn 响应字段.

    Attributes:
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必返。
        return_id: 微信支付分账回退单号。必返，最多 64 个字符。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必返。
        amount: 回退金额，单位为分。必返。
        description: 分账回退的原因或用途说明。必返，最多 80 个字符。
        result: 回退结果。SUCCESS 表示成功，FAILED 表示失败，PROCESSING 需按原单号查询。必返。
        fail_reason: 平台返回的失败原因。可省略。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        finish_time: 该笔业务处理完毕的时间。必返。
    """

    order_id: str
    out_order_no: str
    out_return_no: str
    return_id: str
    return_mchid: str
    amount: int
    description: str
    result: str
    fail_reason: Optional[str] = None
    create_time: str
    finish_time: str


class PartnerProfitSharingReturn(Response):
    """PartnerProfitSharingReturn 响应字段.

    Attributes:
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必返。
        return_id: 微信支付分账回退单号。必返，最多 64 个字符。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必返。
        amount: 回退金额，单位为分。必返。
        description: 分账回退的原因或用途说明。必返，最多 80 个字符。
        result: 回退结果。SUCCESS 表示成功，FAILED 表示失败，PROCESSING 需按原单号查询。必返。
        fail_reason: 平台返回的失败原因。可省略。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        finish_time: 该笔业务处理完毕的时间。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
    """

    order_id: str
    out_order_no: str
    out_return_no: str
    return_id: str
    return_mchid: str
    amount: int
    description: str
    result: str
    fail_reason: Optional[str] = None
    create_time: str
    finish_time: str
    sub_mchid: str


for _model in (
    ProfitSharingRemaining,
    ProfitSharingMaxRatio,
    ProfitSharingDetail,
    PartnerProfitSharingDetail,
    ProfitSharingOrder,
    PartnerProfitSharingOrder,
    ProfitSharingBill,
    ProfitSharingReceiverDeleteResponse,
    PartnerProfitSharingReceiverDeleteResponse,
    ProfitSharingReceiverAddResponse,
    PartnerProfitSharingReceiverAddResponse,
    ProfitSharingReturn,
    PartnerProfitSharingReturn,
):
    _model.__module__ = f"{__package__}.responses"
