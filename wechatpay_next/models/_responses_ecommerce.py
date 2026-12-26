"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional, Union

from pydantic import Field

from . import Response


class EcommerceApplicationCreated(Response):
    """EcommerceApplicationCreated 响应字段.

    Attributes:
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。必返。
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必返，最多 124 个字符。
    """

    applyment_id: Union[int, str]
    out_request_no: str


class EcommerceApplicationRevoked(Response):
    """EcommerceApplicationRevoked 响应字段.

    Attributes:
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。必返。
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必返，最多 124 个字符。
    """

    applyment_id: Union[int, str]
    out_request_no: str


class EcommerceApplicationValidation(Response):
    """EcommerceApplicationValidation 响应字段.

    Attributes:
        account_name: 付款户名。已验签并解密。必返，最多 1024 个字符。
        account_no: 指定的付款卡号。已验签并解密。可省略，最多 1024 个字符。
        pay_amount: 验证汇款金额，单位为分。必返。
        destination_account_number: 收款卡号。必返，最多 128 个字符。
        destination_account_name: 收款户名。必返，最多 128 个字符。
        destination_account_bank: 开户银行。必返，最多 128 个字符。
        city: 省市信息。必返，最多 128 个字符。
        remark: 备注信息。必返，最多 128 个字符。
        deadline: 汇款截止时间。必返，最多 128 个字符。
    """

    account_name: str
    account_no: Optional[str] = None
    pay_amount: int
    destination_account_number: str
    destination_account_name: str
    destination_account_bank: str
    city: str
    remark: str
    deadline: str


class EcommerceApplicationAudit(Response):
    """EcommerceApplicationAudit 响应字段.

    Attributes:
        param_name: 参数名称。必返，最多 32 个字符。
        reject_reason: 驳回原因。必返，最多 1024 个字符。
    """

    param_name: str
    reject_reason: str


class EcommerceApplication(Response):
    """EcommerceApplication 响应字段.

    Attributes:
        applyment_id: 微信支付申请单号。超出安全整数范围时使用十进制字符串。必返。
        out_request_no: 业务申请编号。驳回后沿用编号重新提交将覆盖原申请。必返，最多 128 个字符。
        applyment_state: 申请状态。仅 FINISH 表示入驻完成。CHECKING、ACCOUNT_NEED_VERIFY、AUDITING、REJECTED、NEED_SIGN 和 FROZEN 允许申请撤销。必返，最多 32 个字符。
        applyment_state_desc: 申请状态说明。必返，最多 1024 个字符。
        sign_url: 管理员签约链接，勿记录完整地址。可省略，最多 256 个字符。
        sub_mchid: 二级商户号，待签约或完成时返回。可省略。
        account_validation: 待账户验证时返回的汇款资料，含敏感明文。可省略。
        audit_detail: 申请被驳回或冻结时的审核详情。可省略。
        legal_validation_url: 法人账户验证链接。可省略，最多 256 个字符。
        sign_state: 签约状态，签约完成后仍需确认申请状态。可省略，最多 32 个字符。
        wxpay_sign_required: 申请驳回时，是否需要改由微信支付签约。可省略。
    """

    applyment_id: Union[int, str]
    out_request_no: str
    applyment_state: str
    applyment_state_desc: str
    sign_url: Optional[str] = None
    sub_mchid: Optional[str] = None
    account_validation: Optional[EcommerceApplicationValidation] = None
    audit_detail: Optional[list[EcommerceApplicationAudit]] = None
    legal_validation_url: Optional[str] = None
    sign_state: Optional[str] = None
    wxpay_sign_required: Optional[bool] = None


class EcommerceCancellationBalance(Response):
    """EcommerceCancellationBalance 响应字段.

    Attributes:
        out_account_type: 注销提现时划出资金的账户类型。必返。
        amount: 账户金额，单位为分。必返。
    """

    out_account_type: Literal[
        "BASIC_ACCOUNT", "OPERATE_ACCOUNT", "MARGIN_ACCOUNT", "TRADE_FEE_ACCOUNT"
    ]
    amount: int


class EcommerceCancellationBlockReason(Response):
    """EcommerceCancellationBlockReason 响应字段.

    Attributes:
        type: 阻止商户注销的原因类别。可省略。
        description: 当前无法注销商户的具体原因。可省略，最多 512 个字符。
    """

    type: Optional[
        Literal[
            "CONSUMER_COMPLAINT_UNPROCESSED",
            "HAS_BLOCKING_CONTROL",
            "FUNDS_PENDING_PROCESSING",
            "OTHER_REASON",
        ]
    ] = None
    description: Optional[str] = None


class EcommerceCancellationEligibility(Response):
    """EcommerceCancellationEligibility 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        merchant_state: 该商户当前的注销状态。必返。
        validate_result: 仅在商户正常、资格通过且没有阻塞原因时继续。必返。
        account_info: 已开通账户的实时余额快照，提交前可能变化。可省略。
        block_reasons: 阻止本次注销申请的原因列表。可省略。
    """

    sub_mchid: str
    merchant_state: Literal["NORMAL", "HAS_BEEN_CANCELLED"]
    validate_result: Literal["ALLOW_CANCEL_WITHDRAW", "NOT_ALLOW_CANCEL_WITHDRAW"]
    account_info: Optional[list[EcommerceCancellationBalance]] = None
    block_reasons: Optional[list[EcommerceCancellationBlockReason]] = None


class EcommerceCancellationCreated(Response):
    """EcommerceCancellationCreated 响应字段.

    Attributes:
        applyment_id: 微信支付注销提现申请单号。可省略，最多 32 个字符。
        out_request_no: 商户注销申请单号。可省略，最多 32 个字符。
    """

    applyment_id: Optional[str] = None
    out_request_no: Optional[str] = None


class EcommerceCancellationWithdrawal(Response):
    """EcommerceCancellationWithdrawal 响应字段.

    Attributes:
        out_account_type: 注销提现时划出资金的账户类型。必返。
        pay_state: 款项当前的支付状态。必返。
        state_description: 当前状态的说明或所处的处理环节。必返，最多 256 个字符。
    """

    out_account_type: Literal[
        "BASIC_ACCOUNT", "OPERATE_ACCOUNT", "MARGIN_ACCOUNT", "TRADE_FEE_ACCOUNT"
    ]
    pay_state: Literal["PAY_PROCESSING", "PAY_SUCCEED", "PAY_FAIL", "BANK_REFUNDED"]
    state_description: str


class EcommerceCancellationConfirmation(Response):
    """EcommerceCancellationConfirmation 响应字段.

    Attributes:
        confirm_cancel_url: 仅在等待商户确认时，供管理员扫码确认注销。可省略，最多 1024 个字符。
    """

    confirm_cancel_url: Optional[str] = None


class EcommerceCancellation(Response):
    """EcommerceCancellation 响应字段.

    Attributes:
        applyment_id: 微信支付注销提现申请单号。必返，最多 32 个字符。
        out_request_no: 商户注销申请单号。必返，最多 32 个字符。
        cancel_state: 申请进度。CANCELED 表示已注销，REVOKED 表示申请已撤销。必返。
        cancel_state_description: 注销进度的文字说明。必返，最多 256 个字符。
        withdraw: 注销时是否同时申请提取余额。可省略。
        withdraw_state: 注销提现的处理状态。可省略。
        withdraw_state_description: 注销提现进度的文字说明。可省略，最多 256 个字符。
        account_withdraw_result: 各出款子账户付款结果。请逐笔核对银行入账流水。可省略。
        modify_time: 注销申请最近修改时间。可省略，最多 32 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        account_info: 注销涉及的各资金账户信息。可省略。
        confirm_cancel: 商户确认注销的相关信息。可省略。
    """

    applyment_id: str
    out_request_no: str
    cancel_state: Literal[
        "ACCEPTED",
        "REVIEWING",
        "REJECTED",
        "WAITING_MERCHANT_CONFIRM",
        "REVOKED",
        "SYSTEM_PROCESSING",
        "CANCELED",
        "FUND_PROCESSING",
        "FINISH",
    ]
    cancel_state_description: str
    withdraw: Optional[Literal["NOT_APPLY_WITHDRAW", "APPLY_WITHDRAW"]] = None
    withdraw_state: Optional[
        Literal["WITHDRAW_PROCESSING", "WITHDRAW_EXCEPTION", "WITHDRAW_SUCCEED"]
    ] = None
    withdraw_state_description: Optional[str] = None
    account_withdraw_result: Optional[list[EcommerceCancellationWithdrawal]] = None
    modify_time: Optional[str] = None
    sub_mchid: str
    account_info: Optional[list[EcommerceCancellationBalance]] = None
    confirm_cancel: Optional[EcommerceCancellationConfirmation] = None


class EcommerceSubjectListItem(Response):
    """EcommerceSubjectListItem 响应字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        merchant_shortname: 商户对外展示的简称。必返，最多 64 个字符。
        sign_time: 签约时间。暂无签约时间时为空字符串。必返，最多 32 个字符。
    """

    sub_mchid: str
    merchant_shortname: str
    sign_time: str


class EcommerceSubjectList(Response):
    """EcommerceSubjectList 响应字段.

    Attributes:
        data: 与调用方有效绑定且未注销的子商户列表。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        limit: 每页最多返回的记录数。必返。
        total_count: 符合查询条件的记录总数。必返。
    """

    data: list[EcommerceSubjectListItem]
    offset: int
    limit: int
    total_count: int


class EcommerceSharingDetail(Response):
    """EcommerceSharingDetail 响应字段.

    Attributes:
        amount: 该接收方的分账金额，单位为分。必返。
        description: 分给该接收方的款项用途说明。必返，最多 80 个字符。
        result: PENDING 表示待处理，SUCCESS 表示成功，CLOSED 表示已关闭。必返，最多 32 个字符。
        finish_time: 该笔业务处理完毕的时间。必返。
        fail_reason: 平台返回的失败原因。可省略，最多 64 个字符。
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        receiver_account: 分账接收方的商户号或 OpenID。必返，最多 64 个字符。
        detail_id: 微信分账明细单号，对应资金账单中的业务凭证号。必返，最多 64 个字符。
    """

    amount: int
    description: str
    result: str
    finish_time: str
    fail_reason: Optional[str] = None
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    receiver_account: str
    detail_id: str


class EcommerceSharingCreated(Response):
    """EcommerceSharingCreated 响应字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        receivers: 各分账接收方的金额及处理结果。必返。
        status: 可能省略。受理后应以原分账单号查询每笔结果。可省略。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str
    receivers: list[EcommerceSharingDetail]
    status: Optional[str] = None


class EcommerceSharingOrder(Response):
    """EcommerceSharingOrder 响应字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        status: PROCESSING 表示处理中。FINISHED 表示已完成，各接收方仍可能失败。必返，最多 32 个字符。
        receivers: 各分账接收方的金额及处理结果。必返。
        finish_amount: 查询分账完结结果时返回的解冻金额，单位为分。可省略。
        finish_description: 分账完结时填写的说明。可省略，最多 80 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str
    status: str
    receivers: list[EcommerceSharingDetail]
    finish_amount: Optional[int] = None
    finish_description: Optional[str] = None


class EcommerceSharingReturn(Response):
    """EcommerceSharingReturn 响应字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必返。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        out_return_no: 商户回退单号，在商户后台唯一。同一笔回退保存并复用该单号和原始参数。必返。
        return_no: 微信分账回退单号。必返，最多 64 个字符。
        return_mchid: 原分账接收方的商户号。仅支持分账给商户号的成功明细。必返。
        amount: 本次回退的金额，单位为分。必返。
        result: PROCESSING 时使用原单号继续查询。SUCCESS 成功，FAILED 失败。必返，最多 32 个字符。
        fail_reason: 平台返回的失败原因。可省略，最多 64 个字符。
        finish_time: 该笔业务处理完毕的时间。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
    """

    sub_mchid: str
    order_id: str
    out_order_no: str
    out_return_no: str
    return_no: str
    return_mchid: str
    amount: int
    result: str
    fail_reason: Optional[str] = None
    finish_time: str
    transaction_id: str


class EcommerceSharingUnfrozen(Response):
    """EcommerceSharingUnfrozen 响应字段.

    Attributes:
        sub_mchid: 原分账出资方的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        order_id: 微信分账单号。解冻为异步操作，须另行查单确认结果。必返，最多 64 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    order_id: str


class EcommerceSharingRemaining(Response):
    """EcommerceSharingRemaining 响应字段.

    Attributes:
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        unsplit_amount: 订单剩余待分金额，单位为分。必返。
    """

    transaction_id: str
    unsplit_amount: int


class EcommerceSharingReceiver(Response):
    """EcommerceSharingReceiver 响应字段.

    Attributes:
        type: 分账接收方的账号类型，决定应提供商户号还是对应应用下的 OpenID。必返。
        account: 整个平台共享的接收方商户号或平台应用下的 OpenID。必返，最多 64 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID"]
    account: str


class EcommerceSubsidyCanceled(Response):
    """EcommerceSubsidyCanceled 响应字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 64 个字符。
        description: 取消补差的原因。必返，最多 80 个字符。
        result: 本次补差操作的处理结果。必返。
    """

    sub_mchid: str
    transaction_id: str
    description: str
    result: Literal["SUCCESS", "FAIL"]


class EcommerceSubsidy(Response):
    """EcommerceSubsidy 响应字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 64 个字符。
        description: 平台向二级商户补差的原因。必返，最多 80 个字符。
        result: SUCCESS 表示成功，FAIL 表示失败，REFUND 表示已经全额回退。必返。
        subsidy_id: 微信支付生成的补差单号。必返，最多 64 个字符。
        amount: 补差金额，单位为分。可省略。
        out_subsidy_no: 商户系统中的补差单号。可省略。
        success_time: 补差成功时间。必返。
    """

    sub_mchid: str
    transaction_id: str
    description: str
    result: Literal["SUCCESS", "FAIL", "REFUND"]
    subsidy_id: str
    amount: Optional[int] = None
    out_subsidy_no: Optional[str] = None
    success_time: str


class EcommerceSubsidySource(Response):
    """EcommerceSubsidySource 响应字段.

    Attributes:
        amount: 补差回退金额，单位为分。必返。
        account: 承担补差回退金额的资金账户类型。必返。
    """

    amount: int
    account: Literal["AVAILABLE", "UNAVAILABLE"]


class EcommerceSubsidyReturn(Response):
    """EcommerceSubsidyReturn 响应字段.

    Attributes:
        sub_mchid: 本次交易的二级商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 64 个字符。
        description: 补差款退回的原因。必返，最多 80 个字符。
        result: 本次补差操作的处理结果。必返。
        subsidy_refund_id: 微信支付分配的补差回退单号。必返。
        out_order_no: 商户系统中的补差回退单号，同一次回退保持不变。必返。
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。可省略，最多 64 个字符。
        amount: 补差回退金额，单位为分。必返。
        subsidy_id: 微信支付生成的补差单号。可省略，最多 64 个字符。
        from_: 各出资账户及其承担的金额明细。可省略。
        success_time: 补差回退成功时间。必返。
    """

    sub_mchid: str
    transaction_id: str
    description: str
    result: Literal["SUCCESS", "FAIL"]
    subsidy_refund_id: str
    out_order_no: str
    refund_id: Optional[str] = None
    amount: int
    subsidy_id: Optional[str] = None
    from_: Optional[list[EcommerceSubsidySource]] = Field(None, alias="from")
    success_time: str


class EcommerceRefundSource(Response):
    """EcommerceRefundSource 响应字段.

    Attributes:
        account: 承担退款金额的商户资金账户类型。必返。
        amount: 该账户实际出资金额，单位为分。必返。
    """

    account: Literal["AVAILABLE", "UNAVAILABLE"]
    amount: int


class EcommerceRefundAmount(Response):
    """EcommerceRefundAmount 响应字段.

    Attributes:
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必返。
        from_: 各出资账户及其承担的金额明细。可省略。
        payer_refund: 已扣除优惠的用户退款金额，单位为分。必返。
        discount_refund: 本次退款分摊的优惠金额，单位为分。可省略。
        currency: 金额币种，境内人民币使用 CNY。可省略。
        advance: 已垫付金额，单位为分，回补时核对。可省略。
    """

    refund: int
    from_: Optional[list[EcommerceRefundSource]] = Field(None, alias="from")
    payer_refund: int
    discount_refund: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    advance: Optional[int] = None


class EcommerceRefundPromotion(Response):
    """EcommerceRefundPromotion 响应字段.

    Attributes:
        promotion_id: 参与退款的优惠标识。必返，最多 32 个字符。
        scope: 优惠适用的商品范围。必返，最多 32 个字符。
        type: 代金券的资金类型，区分预充值与免充值。必返，最多 32 个字符。
        amount: 优惠券面额，单位为分。必返。
        refund_amount: 本次退款中退回的优惠券金额，单位为分。必返。
    """

    promotion_id: str
    scope: str
    type: str
    amount: int
    refund_amount: int


class EcommerceRefundCreated(Response):
    """EcommerceRefundCreated 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        create_time: 微信支付创建退款单的时间，退款结果应通过查单或通知确认。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        refund_account: 实际出资方，尚未扣款时可能缺失，需继续查单。可省略，最多 32 个字符。
    """

    refund_id: str
    out_refund_no: str
    create_time: str
    amount: EcommerceRefundAmount
    promotion_detail: Optional[list[EcommerceRefundPromotion]] = None
    refund_account: Optional[str] = None


class EcommerceRefund(Response):
    """EcommerceRefund 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        create_time: 微信支付创建退款单的时间，退款成功时间见 success_time。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        refund_account: 实际出资方。仅在确认平台垫付后发起回补。可省略，最多 32 个字符。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        channel: 退款使用的资金退回渠道。可省略，最多 16 个字符。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。可省略，最多 64 个字符。
        success_time: 微信支付确认退款成功的时间。可省略。
        status: 退款结果。仅 SUCCESS 表示成功，ABNORMAL 时核对原单后可申请异常退款。必返，最多 16 个字符。
        funds_account: 退款出资的资金账户类型。可省略，最多 32 个字符。
    """

    refund_id: str
    out_refund_no: str
    create_time: str
    amount: EcommerceRefundAmount
    promotion_detail: Optional[list[EcommerceRefundPromotion]] = None
    refund_account: Optional[str] = None
    transaction_id: str
    out_trade_no: str
    channel: Optional[str] = None
    user_received_account: Optional[str] = None
    success_time: Optional[str] = None
    status: str
    funds_account: Optional[str] = None


class EcommerceRefundAdvanceReturn(Response):
    """EcommerceRefundAdvanceReturn 响应字段.

    Attributes:
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返。
        advance_return_id: 微信支付生成的回补单号，补查时与已保存的单号核对。必返，最多 32 个字符。
        return_amount: 二级商户向平台回补的金额，单位为分。必返。
        payer_mchid: 回补出款方，须与原二级商户号一致。必返。
        payer_account: 垫付退款回补时的付款账户类型。必返，最多 32 个字符。
        payee_mchid: 回补入账方，须与当前签名平台商户号一致。必返。
        payee_account: 垫付退款回补时的收款账户类型。必返，最多 32 个字符。
        result: PROCESSING 时按原退款单补查，SUCCESS 已回补，FAILED 不可重新发起。必返，最多 32 个字符。
        success_time: 垫付退款回补成功时间。可省略。
    """

    refund_id: str
    advance_return_id: str
    return_amount: int
    payer_mchid: str
    payer_account: str
    payee_mchid: str
    payee_account: str
    result: str
    success_time: Optional[str] = None


class EcommerceSubMerchantBalance(Response):
    """EcommerceSubMerchantBalance 响应字段.

    Attributes:
        available_amount: 可用余额，单位为分。仅此部分可用于提现。必返。
        pending_amount: 不可用余额，单位为分。字段缺失时不要据此推断总余额。可省略。
        sub_mchid: 平台收付通二级商户号，由微信支付分配。必返。
        account_type: 微信支付回显的二级商户账户类型，可能省略。可省略。
    """

    available_amount: int
    pending_amount: Optional[int] = None
    sub_mchid: str
    account_type: Optional[Literal["BASIC", "OPERATION", "FEES", "DEPOSIT"]] = None


class EcommerceSubMerchantDayEndBalance(Response):
    """EcommerceSubMerchantDayEndBalance 响应字段.

    Attributes:
        available_amount: 可用余额，单位为分。仅此部分可用于提现。必返。
        pending_amount: 不可用余额，单位为分。字段缺失时不要据此推断总余额。可省略。
        sub_mchid: 平台收付通二级商户号，由微信支付分配。必返。
        account_type: 微信支付回显的二级商户账户类型，可能省略。可省略。
    """

    available_amount: int
    pending_amount: Optional[int] = None
    sub_mchid: str
    account_type: Optional[Literal["BASIC", "DEPOSIT"]] = None


class EcommerceWithdrawalSubMerchantCreated(Response):
    """EcommerceWithdrawalSubMerchantCreated 响应字段.

    Attributes:
        sub_mchid: 原预约提现的二级商户号。必返。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必返，最多 128 个字符。
        out_request_no: 申请时的商户预约提现单号。必返。
    """

    sub_mchid: str
    withdraw_id: str
    out_request_no: str


class EcommerceWithdrawalSubMerchantDetail(Response):
    """EcommerceWithdrawalSubMerchantDetail 响应字段.

    Attributes:
        sp_mchid: 发起提现的平台商户号。必返。
        sub_mchid: 原预约提现的二级商户号。必返。
        status: INIT 可核实后按原参数重试，CREATE_SUCCESS 等待查单。SUCCESS 后仍可能发生银行退票。必返。
        withdraw_id: 微信支付预约提现单号，按原始字符串保存。必返，最多 128 个字符。
        out_request_no: 申请时的商户预约提现单号。必返。
        amount: 预约提现金额，单位分，最大 8 亿元。必返。
        create_time: 提交预约的时间，格式为 RFC 3339。必返。
        update_time: 状态更新时间，格式为 RFC 3339。处理通知时注意重复及乱序。必返。
        reason: 提现失败、退票或关单时的原因。必返，最多 255 个字符。
        remark: 商户提现备注。必返，最多 255 个字符。
        bank_memo: 银行附言，最多 32 个数字、字母或汉字。展示效果取决于银行。必返，最多 32 个字符。
        account_type: 出款账户类型。BASIC 为基本账户，FEES 为手续费账户，OPERATION 为运营账户。必返。
        account_number: 入账银行账号后四位。必返，最多 4 个字符。
        account_bank: 入账开户银行。必返，最多 10 个字符。
        bank_name: 入账银行全称，含支行。可省略，最多 128 个字符。
    """

    sp_mchid: str
    sub_mchid: str
    status: Literal["CREATE_SUCCESS", "SUCCESS", "FAIL", "REFUND", "CLOSE", "INIT"]
    withdraw_id: str
    out_request_no: str
    amount: int
    create_time: str
    update_time: str
    reason: str
    remark: str
    bank_memo: str
    account_type: Literal["BASIC", "FEES", "OPERATION"]
    account_number: str
    account_bank: str
    bank_name: Optional[str] = None


class LegacyCancellationApplication(Response):
    """LegacyCancellationApplication 响应字段.

    Attributes:
        out_apply_no: 原商户注销申请单号。可省略，最多 32 个字符。
        sub_mchid: 申请注销的二级商户号，须与原单核对。可省略。
        reject_reason: 驳回原因。可省略，最多 512 个字符。
        cancel_state: 审核中、驳回或注销成功。注销成功不代表已提现。可省略。
        update_time: 最后更新时间。可省略，最多 32 个字符。
    """

    out_apply_no: Optional[str] = None
    sub_mchid: Optional[str] = None
    reject_reason: Optional[str] = None
    cancel_state: Optional[Literal["REVIEWING", "REJECTED", "CANCEL_SUCCESS"]] = None
    update_time: Optional[str] = None


class LegacyCancellationImage(Response):
    """LegacyCancellationImage 响应字段.

    Attributes:
        media_id: 旧版注销申请书图片标识。必返。
    """

    media_id: str


for _model in (
    EcommerceApplicationCreated,
    EcommerceApplicationRevoked,
    EcommerceApplicationValidation,
    EcommerceApplicationAudit,
    EcommerceApplication,
    EcommerceCancellationEligibility,
    EcommerceCancellationBalance,
    EcommerceCancellationBlockReason,
    EcommerceCancellationCreated,
    EcommerceCancellation,
    EcommerceCancellationWithdrawal,
    EcommerceCancellationConfirmation,
    EcommerceSubjectList,
    EcommerceSubjectListItem,
    EcommerceSharingDetail,
    EcommerceSharingCreated,
    EcommerceSharingOrder,
    EcommerceSharingReturn,
    EcommerceSharingUnfrozen,
    EcommerceSharingRemaining,
    EcommerceSharingReceiver,
    EcommerceSubsidyCanceled,
    EcommerceSubsidy,
    EcommerceSubsidySource,
    EcommerceSubsidyReturn,
    EcommerceRefundSource,
    EcommerceRefundAmount,
    EcommerceRefundPromotion,
    EcommerceRefundCreated,
    EcommerceRefund,
    EcommerceRefundAdvanceReturn,
    EcommerceSubMerchantBalance,
    EcommerceSubMerchantDayEndBalance,
    EcommerceWithdrawalSubMerchantCreated,
    EcommerceWithdrawalSubMerchantDetail,
    LegacyCancellationApplication,
    LegacyCancellationImage,
):
    _model.__module__ = f"{__package__}.responses"
