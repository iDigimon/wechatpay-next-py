"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional, Union

from . import Response
from ._responses_shared import (
    DeviceScene,
    PaidCombineAmount,
    PaymentPromotion,
    Promotion,
    TransferAuthorizationCloseInfo,
)


class PaidAmount(Response):
    """PaidAmount 响应字段.

    Attributes:
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必返。
        payer_total: 用户实际支付的现金金额，单位为分，优惠抵扣后可为零。必返。
        currency: 金额币种，境内人民币使用 CNY。必返。
        payer_currency: 用户实际支付金额的币种。必返。
    """

    total: int
    payer_total: int
    currency: Literal["CNY"]
    payer_currency: Literal["CNY"]


class PaidPayer(Response):
    """PaidPayer 响应字段.

    Attributes:
        openid: 付款人在下单 AppID 下的 OpenID。必返，最多 128 个字符。
    """

    openid: str


class PaidTransaction(Response):
    """PaidTransaction 响应字段.

    Attributes:
        scene_info: 交易发生时的场景信息。可省略。
        appid: 原支付订单所属应用的 AppID，应与下单记录一致。必返。
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返，最多 32 个字符。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返，最多 16 个字符。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返，最多 256 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略，最多 128 个字符。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        bank_type: 支付银行或支付方式的编码。必返，最多 32 个字符。
        success_time: 微信支付确认付款成功的时间。必返。
        payer: 付款人在对应 AppID 下的用户标识信息。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
    """

    scene_info: Optional[DeviceScene] = None
    appid: str
    mchid: str
    out_trade_no: str
    transaction_id: str
    trade_type: str
    trade_state_desc: str
    attach: Optional[str] = None
    trade_state: Literal["SUCCESS"]
    bank_type: str
    success_time: str
    payer: PaidPayer
    amount: PaidAmount
    promotion_detail: Optional[list[PaymentPromotion]] = None


class PartnerPaidPayer(Response):
    """PartnerPaidPayer 响应字段.

    Attributes:
        sp_openid: 付款人在服务商 AppID 下的 OpenID。必返，最多 128 个字符。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略，最多 128 个字符。
    """

    sp_openid: str
    sub_openid: Optional[str] = None


class PartnerPaidTransaction(Response):
    """PartnerPaidTransaction 响应字段.

    Attributes:
        sp_appid: 服务商的 AppID。必返。
        sp_mchid: 签名服务商的商户号。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        scene_info: 交易发生时的场景信息。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返，最多 32 个字符。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返，最多 16 个字符。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返，最多 256 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略，最多 128 个字符。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        bank_type: 支付银行或支付方式的编码。必返，最多 32 个字符。
        success_time: 微信支付确认付款成功的时间。必返。
        payer: 付款人在对应 AppID 下的用户标识信息。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
    """

    sp_appid: str
    sp_mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: str
    scene_info: Optional[DeviceScene] = None
    promotion_detail: Optional[list[Promotion]] = None
    out_trade_no: str
    transaction_id: str
    trade_type: str
    trade_state_desc: str
    attach: Optional[str] = None
    trade_state: Literal["SUCCESS"]
    bank_type: str
    success_time: str
    payer: PartnerPaidPayer
    amount: PaidAmount


class RefundNotificationAmount(Response):
    """RefundNotificationAmount 响应字段.

    Attributes:
        total: 原支付订单的总金额，单位为分，须与下单记录一致。必返。
        refund: 本次退款金额，单位为分，不得超过原订单总金额。必返。
        payer_total: 用户实际支付的现金金额，单位为分，优惠抵扣后可为零。必返。
        payer_refund: 退给用户的现金金额，单位为分，不含退回的优惠券金额。必返。
        currency: 金额币种，境内人民币使用 CNY。可省略。
    """

    total: int
    refund: int
    payer_total: int
    payer_refund: int
    currency: Optional[Literal["CNY"]] = None


class RefundNotificationData(Response):
    """RefundNotificationData 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返，最多 32 个字符。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返，最多 64 个字符。
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返，最多 32 个字符。
        refund_status: 退款通知中的处理状态，只有 SUCCESS 表示退款成功。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返，最多 64 个字符。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
    """

    mchid: str
    out_trade_no: str
    transaction_id: str
    out_refund_no: str
    refund_id: str
    refund_status: str
    success_time: Optional[str] = None
    user_received_account: str
    amount: RefundNotificationAmount


class PartnerRefundNotificationData(Response):
    """PartnerRefundNotificationData 响应字段.

    Attributes:
        sp_mchid: 签名服务商的商户号。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返，最多 32 个字符。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返，最多 64 个字符。
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返，最多 32 个字符。
        refund_status: 退款通知中的处理状态，只有 SUCCESS 表示退款成功。必返。
        success_time: 微信支付确认退款成功的时间。可省略。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返，最多 64 个字符。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
    """

    sp_mchid: str
    sub_mchid: str
    out_trade_no: str
    transaction_id: str
    out_refund_no: str
    refund_id: str
    refund_status: str
    success_time: Optional[str] = None
    user_received_account: str
    amount: RefundNotificationAmount


class PaidCombineOrder(Response):
    """PaidCombineOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返。
        bank_type: 支付银行或支付方式的编码。必返。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。必返。
        success_time: 微信支付确认付款成功的时间。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
    """

    mchid: str
    out_trade_no: str
    promotion_detail: Optional[list[PaymentPromotion]] = None
    trade_state: Literal["SUCCESS"]
    transaction_id: str
    trade_type: str
    bank_type: str
    attach: str
    success_time: str
    amount: PaidCombineAmount


class PartnerPaidCombineOrder(Response):
    """PartnerPaidCombineOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返。
        bank_type: 支付银行或支付方式的编码。必返。
        success_time: 微信支付确认付款成功的时间。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略。
    """

    mchid: str
    out_trade_no: str
    promotion_detail: Optional[list[PaymentPromotion]] = None
    trade_state: Literal["SUCCESS"]
    transaction_id: str
    trade_type: str
    bank_type: str
    success_time: str
    amount: PaidCombineAmount
    attach: Optional[str] = None
    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None


class PaidCombineTransaction(Response):
    """PaidCombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。必返。
        sub_orders: 合单下各商品单的明细，请逐笔核对商户号、金额和交易状态。必返。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[DeviceScene] = None
    combine_payer_info: PaidPayer
    sub_orders: list[PaidCombineOrder]


class PartnerPaidCombineTransaction(Response):
    """PartnerPaidCombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。必返。
        sub_orders: 合单下各商品单的明细，请逐笔核对商户号、金额和交易状态。必返。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[DeviceScene] = None
    combine_payer_info: PaidPayer
    sub_orders: list[PartnerPaidCombineOrder]


class SecurityNotificationData(Response):
    """SecurityNotificationData 响应字段.

    Attributes:
        echo_message: 用于核对请求或通知的回显内容。必返，最多 256 个字符。
        encrypt_echo_message: 通知内层密文。需要时可用 security.decrypt_security_echo 单独解密。可省略。
    """

    echo_message: str
    encrypt_echo_message: Optional[str] = None


class PartnerSecurityNotificationData(Response):
    """PartnerSecurityNotificationData 响应字段.

    Attributes:
        echo_message: 用于核对请求或通知的回显内容。必返，最多 256 个字符。
        encrypt_echo_message: 通知内层密文。需要时可用 security.decrypt_security_echo 单独解密。可省略。
    """

    echo_message: str
    encrypt_echo_message: Optional[str] = None


class ProfitSharingNotificationReceiver(Response):
    """ProfitSharingNotificationReceiver 响应字段.

    Attributes:
        type: 分账动账通知仅发给商户接收方。必返。
        account: 本次动账通知的接收方商户号，须与接收通知的商户号一致。必返。
        amount: 本次动账金额，单位为分。分账和分账回退共用同一事件名。必返。
        description: 分给该接收方的款项用途说明。必返，最多 80 个字符。
    """

    type: Literal["MERCHANT_ID"]
    account: str
    amount: int
    description: str


class ProfitSharingNotificationData(Response):
    """ProfitSharingNotificationData 响应字段.

    Attributes:
        mchid: 分账发起及出资商户号，需按本地记录核对。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        order_id: 微信支付分账单号或回退单号。必返，最多 64 个字符。
        out_order_no: 分账方系统的分账单号或回退单号。必返。
        receiver: 本次分账通知对应的接收方明细。必返。
        success_time: 本次分账或回退成功的时间。必返。
    """

    mchid: str
    transaction_id: str
    order_id: str
    out_order_no: str
    receiver: ProfitSharingNotificationReceiver
    success_time: str


class PartnerProfitSharingNotificationData(Response):
    """PartnerProfitSharingNotificationData 响应字段.

    Attributes:
        sp_mchid: 分账发起方服务商号，需按本地记录核对。必返。
        sub_mchid: 分账出资方子商户号。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        order_id: 微信支付分账单号或回退单号。必返，最多 64 个字符。
        out_order_no: 分账方系统的分账单号或回退单号。必返。
        receiver: 本次分账通知对应的接收方明细。必返。
        success_time: 本次分账或回退成功的时间。必返。
    """

    sp_mchid: str
    sub_mchid: str
    transaction_id: str
    order_id: str
    out_order_no: str
    receiver: ProfitSharingNotificationReceiver
    success_time: str


class TransferBatchNotificationData(Response):
    """TransferBatchNotificationData 响应字段.

    Attributes:
        out_batch_no: 商家批次单号，须与本地申请、发起商户及批次总额核对。必返，最多 32 个字符。
        batch_id: 微信批次单号。必返，最多 64 个字符。
        batch_status: 存量商家转账到零钱的批次终态。FINISHED 仅表示处理完成，各明细结果请另行查单。必返。
        total_num: 批次转账总笔数。必返。
        total_amount: 批次转账总金额，单位为分。必返。
        success_amount: 批次完成时的转账成功金额，单位为分。可省略。
        success_num: 批次完成时的转账成功笔数。可省略。
        fail_amount: 批次完成时的转账失败金额，单位为分。可省略。
        fail_num: 批次完成时的转账失败笔数。可省略。
        mchid: 商户号。关闭通知必填，完成通知仅示例包含，返回时须与配置一致。可省略。
        close_reason: 仅批次关闭时提供的关闭原因，保留平台新增值。可省略，最多 64 个字符。
        update_time: 批次更新时间，遵循 RFC 3339。必返。
    """

    out_batch_no: str
    batch_id: str
    batch_status: Literal["FINISHED", "CLOSED"]
    total_num: int
    total_amount: int
    success_amount: Optional[int] = None
    success_num: Optional[int] = None
    fail_amount: Optional[int] = None
    fail_num: Optional[int] = None
    mchid: Optional[str] = None
    close_reason: Optional[str] = None
    update_time: str


class TransferNotificationData(Response):
    """TransferNotificationData 响应字段.

    Attributes:
        out_bill_no: 商户转账单号，业务系统需与本地申请核对。必返。
        transfer_bill_no: 微信转账单号。必返，最多 64 个字符。
        state: 仅 SUCCESS 表示已向用户转账。FAIL 为失败，CANCELLED 为已撤销。必返。
        mch_id: 发起转账的商户号，须与通知配置的 mchId 一致。必返。
        transfer_amount: 转账总金额，单位为分。必返。
        openid: 收款用户在发起转账的应用下的 OpenID。必返，最多 64 个字符。
        fail_reason: 转账失败原因，排查时应结合转账单状态。可省略，最多 256 个字符。
        create_time: 微信支付创建转账单的时间，是否到账请核对转账单状态。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
        payment_method_type: 用户收款方式，CFT 为微信零钱，WPHK 为香港钱包零钱。可省略。
    """

    out_bill_no: str
    transfer_bill_no: str
    state: Literal["SUCCESS", "FAIL", "CANCELLED"]
    mch_id: str
    transfer_amount: int
    openid: str
    fail_reason: Optional[str] = None
    create_time: str
    update_time: str
    payment_method_type: Optional[str] = None


class TransferAuthorizationNotificationData(Response):
    """TransferAuthorizationNotificationData 响应字段.

    Attributes:
        out_authorization_no: 商户侧免确认收款授权单号。必返，最多 32 个字符。
        appid: 授权所属的商户 AppID，须与通知配置的 appId 一致。必返。
        openid: 授权用户在商户应用下的 OpenID。必返，最多 64 个字符。
        user_display_name: 用户在商户侧的账户展示名，最长 32 个字符，不能含表情。必返，最多 32 个字符。
        authorization_id: 微信免确认收款授权单号。必返，最多 32 个字符。
        state: TAKING_EFFECT 为已生效，CLOSED 为已关闭。已关闭的授权不能因迟到的确认通知而恢复。必返。
        authorize_time: 用户确认免确认收款授权的时间。必返。
        close_info: 仅关闭通知带有关闭时间和原因。可省略。
    """

    out_authorization_no: str
    appid: str
    openid: str
    user_display_name: str
    authorization_id: str
    state: Literal["TAKING_EFFECT", "CLOSED"]
    authorize_time: str
    close_info: Optional[TransferAuthorizationCloseInfo] = None


class MerchantSubscriptionTopic(Response):
    """MerchantSubscriptionTopic 响应字段.

    Attributes:
        topic_english_name: 与已订阅的主题标识核对后再分派业务。必返。
        topic_chinese_name: 订阅主题的中文名称。必返。
    """

    topic_english_name: str
    topic_chinese_name: str


class MerchantSubscriptionContent(Response):
    """MerchantSubscriptionContent 响应字段.

    Attributes:
        merchant_code: 按主题返回的商户号。绑定子商户时必须存在且一致。可省略。
        merchant_company_name: 被通知商户的主体名称。可省略。
        business_time: 订阅业务状态发生变更的时间。可省略。
        business_code: 业务单号。管控流水主题可用此字段关联补查结果。可省略。
        business_state: 订阅业务的当前状态。可省略。
    """

    merchant_code: Optional[str] = None
    merchant_company_name: Optional[str] = None
    business_time: Optional[str] = None
    business_code: Optional[str] = None
    business_state: Optional[str] = None


class MerchantSubscriptionData(Response):
    """MerchantSubscriptionData 响应字段.

    Attributes:
        message_content: 消息字段因主题而异，扩展字段需在业务层校验。必返。
        topic_name: 通知对应的订阅主题信息。必返。
    """

    message_content: MerchantSubscriptionContent
    topic_name: MerchantSubscriptionTopic


class ComplaintNotificationData(Response):
    """ComplaintNotificationData 响应字段.

    Attributes:
        complaint_id: 投诉单号。通知不含被诉商户号，请使用可信入口对应的客户端查询详情并核对归属。必返。
        action_type: CREATE_COMPLAINT 表示用户提交投诉。状态变更可含用户留言、平台介入及退款等动作，未知动作保留原文。必返，最多 64 个字符。
    """

    complaint_id: str
    action_type: str


class PartnerComplaintNotificationData(Response):
    """PartnerComplaintNotificationData 响应字段.

    Attributes:
        complaint_id: 投诉单号。通知不含被诉商户号，请使用可信入口对应的客户端查询详情并核对归属。必返。
        action_type: CREATE_COMPLAINT 表示用户提交投诉。状态变更可含用户留言、平台介入及退款等动作，未知动作保留原文。必返，最多 64 个字符。
    """

    complaint_id: str
    action_type: str


class PartnerEcommercePaidTransaction(Response):
    """PartnerEcommercePaidTransaction 响应字段.

    Attributes:
        sp_appid: 服务商的 AppID。必返。
        sp_mchid: 签名服务商的商户号。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_mchid: 平台收付通的二级商户号，须和本地订单核对。必返。
        scene_info: 交易发生时的场景信息。可省略。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        payer: 付款人在对应 AppID 下的用户标识信息。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返，最多 16 个字符。
        trade_state_desc: 交易状态的文字说明，业务判断应使用 trade_state。必返，最多 256 个字符。
        bank_type: 支付银行或支付方式的编码。必返，最多 32 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略，最多 128 个字符。
        success_time: 微信支付确认付款成功的时间。必返。
    """

    sp_appid: str
    sp_mchid: str
    sub_appid: Optional[str] = None
    sub_mchid: str
    scene_info: Optional[DeviceScene] = None
    promotion_detail: Optional[list[Promotion]] = None
    trade_state: Literal["SUCCESS"]
    payer: PartnerPaidPayer
    amount: PaidAmount
    out_trade_no: str
    transaction_id: str
    trade_type: str
    trade_state_desc: str
    bank_type: str
    attach: Optional[str] = None
    success_time: str


class PartnerEcommercePaidCombineOrder(Response):
    """PartnerEcommercePaidCombineOrder 响应字段.

    Attributes:
        mchid: 微信支付商户号，核对订单归属时须与下单记录一致。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        promotion_detail: 本次交易或退款涉及的优惠明细列表。可省略。
        trade_state: 交易状态，只有 SUCCESS 表示支付成功。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        success_time: 微信支付确认付款成功的时间。必返。
        amount: 订单金额明细，人民币金额以分为单位。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        sub_appid: 与特约商户绑定的 AppID，使用 sub_openid 下单时必填。可省略。
        sub_openid: 付款人在子商户 AppID 下的 OpenID。可省略。
        attach: 平台合单支付通知中的商品单附加数据。必返，最多 128 个字符。
        trade_type: 原订单的支付交易类型，如 JSAPI、APP 或 NATIVE。必返，最多 16 个字符。
        bank_type: 支付银行或支付方式的编码。必返，最多 32 个字符。
    """

    mchid: str
    out_trade_no: str
    promotion_detail: Optional[list[PaymentPromotion]] = None
    trade_state: Literal["SUCCESS"]
    transaction_id: str
    success_time: str
    amount: PaidCombineAmount
    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None
    attach: str
    trade_type: str
    bank_type: str


class PartnerEcommercePaidCombineTransaction(Response):
    """PartnerEcommercePaidCombineTransaction 响应字段.

    Attributes:
        combine_appid: 合单发起方的 AppID。必返。
        combine_mchid: 合单发起方的商户号。必返。
        combine_out_trade_no: 合单商户订单号，在同一合单发起方下唯一。必返。
        scene_info: 交易发生时的场景信息。可省略。
        combine_payer_info: 合单付款人的用户标识信息。必返。
        sub_orders: 平台合单内的全部商品单。逐笔核对二级商户、订单号和金额。必返。
    """

    combine_appid: str
    combine_mchid: str
    combine_out_trade_no: str
    scene_info: Optional[DeviceScene] = None
    combine_payer_info: PaidPayer
    sub_orders: list[PartnerEcommercePaidCombineOrder]


class PartnerEcommerceProfitSharingNotificationData(Response):
    """PartnerEcommerceProfitSharingNotificationData 响应字段.

    Attributes:
        sp_mchid: 发起分账的平台商户号。通知密钥属于接收方。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        order_id: 微信支付分账单号。必返，最多 64 个字符。
        out_order_no: 商户分账单号，商户系统内唯一。同一笔分账或解冻使用原单号核实结果。必返。
        receiver: 接收动账通知的商户。分账和回退共用同一事件名，按本地单据核实方向。必返。
        success_time: 分账成功时间。必返。
    """

    sp_mchid: str
    sub_mchid: str
    transaction_id: str
    order_id: str
    out_order_no: str
    receiver: ProfitSharingNotificationReceiver
    success_time: str


class PartnerEcommerceRefundNotificationData(Response):
    """PartnerEcommerceRefundNotificationData 响应字段.

    Attributes:
        sp_mchid: 签名服务商的商户号。必返。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必返。
        amount: 退款金额明细，区分本次退款总额与实际退给用户的金额，单位为分。必返。
        out_trade_no: 商户系统内的支付订单号，查单、退款或核对通知时与原订单对应。必返。
        transaction_id: 微信支付生成的支付订单号，以字符串传递。必返，最多 32 个字符。
        out_refund_no: 商户系统内的退款单号，同一次退款保持不变，不同退款分别编号。必返。
        refund_id: 微信支付生成的退款单号，与商户退款单号分别保存。必返，最多 32 个字符。
        refund_status: 退款通知中的处理状态，只有 SUCCESS 表示退款成功。必返。
        success_time: 退款成功时返回的时间。可省略。
        user_received_account: 用户收取退款的账户说明，注意保护个人信息。必返，最多 64 个字符。
        refund_account: 平台垫资退款参数。实际出款账户以退款受理或查询结果为准。可省略。
    """

    sp_mchid: str
    sub_mchid: str
    amount: RefundNotificationAmount
    out_trade_no: str
    transaction_id: str
    out_refund_no: str
    refund_id: str
    refund_status: Literal["SUCCESS", "ABNORMAL", "CLOSED"]
    success_time: Optional[str] = None
    user_received_account: str
    refund_account: Optional[
        Literal["REFUND_SOURCE_PARTNER_ADVANCE", "REFUND_SOURCE_SUB_MERCHANT"]
    ] = None


class PartnerEcommerceWithdrawalNotificationData(Response):
    """PartnerEcommerceWithdrawalNotificationData 响应字段.

    Attributes:
        out_request_no: 商户系统生成的请求流水号，同一业务请求保持不变。必返，最多 32 个字符。
        withdraw_id: 微信支付提现单号。平台预约提现通知不含二级商户号，须按可信回调路由和本地提现单核对。必返，最多 128 个字符。
        status: 预约提现成功、失败、退票或关单，按日终余额提现为完成或异常。银行后续发生退票仍可再次通知。必返。
        create_time: 业务记录创建时间，不代表处理成功。必返。
        update_time: 平台最近一次更新该记录的时间。必返。
        account_type: 资金或结算账户类型。必返。
        account_number: 提现到账银行卡的尾号。必返，最多 4 个字符。
        account_bank: 结算或提现使用的开户银行名称。必返，最多 10 个字符。
    """

    out_request_no: str
    withdraw_id: str
    status: Literal["SUCCESS", "FAIL", "REFUND", "CLOSE", "FINISHED", "ABNORMAL"]
    create_time: str
    update_time: str
    account_type: Literal["BASIC", "OPERATION", "FEES"]
    account_number: str
    account_bank: str


class MarketingUseSingleItem(Response):
    """MarketingUseSingleItem 响应字段.

    Attributes:
        single_price_max: 单品最高优惠价格，单位分。可省略。
    """

    single_price_max: Optional[int] = None


class MarketingUseDiscountTo(Response):
    """MarketingUseDiscountTo 响应字段.

    Attributes:
        cut_to_price: 优惠后单价，单位分。可省略。
        max_price: 可享受优惠的最高价格，单位分。可省略。
    """

    cut_to_price: Optional[int] = None
    max_price: Optional[int] = None


class MarketingUseNormalCoupon(Response):
    """MarketingUseNormalCoupon 响应字段.

    Attributes:
        coupon_amount: 券或消费金面额，单位分。必返。
        transaction_minimum: 满减门槛，单位分。必返。
    """

    coupon_amount: int
    transaction_minimum: int


class MarketingUseGoods(Response):
    """MarketingUseGoods 响应字段.

    Attributes:
        goods_id: 单品编码。必返，最多 128 个字符。
        quantity: 本单中该商品的购买件数。必返。
        price: 单品单价，单位分。必返。
        discount_amount: 本单该商品优惠金额，单位分。必返。
    """

    goods_id: str
    quantity: int
    price: int
    discount_amount: int


class MarketingUseConsumption(Response):
    """MarketingUseConsumption 响应字段.

    Attributes:
        consume_time: 核销时间。必返。
        consume_mchid: 收款商户号。间连模式可能为清算机构商户号，实际二级商户需查核销明细。必返。
        transaction_id: 核销交易对应的微信支付订单号。必返，最多 32 个字符。
        consume_amount: 本次核销金额，单位分，仅消费金 MULTIUSE 可能返回。可省略。
        goods_detail: 商户下单时传入的单品信息。可省略。
    """

    consume_time: str
    consume_mchid: str
    transaction_id: str
    consume_amount: Optional[int] = None
    goods_detail: Optional[list[MarketingUseGoods]] = None


class MarketingFavorUseData(Response):
    """MarketingFavorUseData 响应字段.

    Attributes:
        stock_creator_mchid: 代金券批次创建方商户号，按接收通知的商户号核对。必返。
        stock_id: 微信支付分配的批次号。必返，最多 20 个字符。
        coupon_id: 代金券或消费金标识。同一消费金可多次使用，去重还需核对交易号。必返，最多 20 个字符。
        singleitem_discount_off: 单品优惠信息。可省略。
        discount_to: 减至券优惠限定。可省略。
        coupon_name: 代金券或消费金名称。必返，最多 20 个字符。
        status: 当前券状态。入账前仍须核对实际核销记录。必返。
        description: 代金券或消费金说明。必返，最多 3000 个字符。
        create_time: 用户领券时间。必返。
        coupon_type: NORMAL 为满减券，CUT_TO 为减至券。必返。
        no_cash: 是否无资金流。必返。
        available_begin_time: 可用开始时间。必返。
        available_end_time: 可用结束时间。必返。
        singleitem: 是否单品优惠。必返。
        normal_coupon_information: 满减券或消费金的面额和门槛。可省略。
        consume_information: 核销记录。缺少明细时先补查，勿直接确认核销。可省略。
        business_type: 消费金可能返回 MULTIUSE。可省略。
        openid: 核销用户在设置回调地址时指定的 AppID 下的 OpenID。可省略，最多 32 个字符。
    """

    stock_creator_mchid: str
    stock_id: str
    coupon_id: str
    singleitem_discount_off: Optional[MarketingUseSingleItem] = None
    discount_to: Optional[MarketingUseDiscountTo] = None
    coupon_name: str
    status: Literal["SENDED", "USED", "EXPIRED"]
    description: str
    create_time: str
    coupon_type: Literal["NORMAL", "CUT_TO"]
    no_cash: bool
    available_begin_time: str
    available_end_time: str
    singleitem: bool
    normal_coupon_information: Optional[MarketingUseNormalCoupon] = None
    consume_information: Optional[MarketingUseConsumption] = None
    business_type: Optional[Literal["MULTIUSE"]] = None
    openid: Optional[str] = None


class MarketingCircleAuthorizationData(Response):
    """MarketingCircleAuthorizationData 响应字段.

    Attributes:
        openid: 商圈会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        code: 用户领取会员卡后获得的卡号。必返，最多 32 个字符。
        mchid: 用户开卡时的商圈商户号。服务商可用 forSubMerchant 绑定该商户号。必返。
        auth_type: REGISTERED_MODE 仅开卡，REGISTERED_AND_AUTHORIZATION_MODE 才已授权积分服务。必返。
    """

    openid: str
    code: str
    mchid: str
    auth_type: Literal["REGISTERED_MODE", "REGISTERED_AND_AUTHORIZATION_MODE"]


class MarketingCirclePaymentData(Response):
    """MarketingCirclePaymentData 响应字段.

    Attributes:
        mchid: 商圈商户号。服务商代管时用 forSubMerchant 绑定。必返。
        merchant_name: 商圈商户名称。必返，最多 128 个字符。
        shop_name: 商圈小程序登记的门店名称。必返，最多 32 个字符。
        shop_number: 商圈门店编号，须与本地门店对应。必返，最多 128 个字符。
        appid: 会员授权积分的小程序 AppID。必返。
        openid: 会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        time_end: 微信支付交易完成时间。必返。
        amount: 会员实际消费金额，单位分。必返。
        transaction_id: 微信支付订单号。核实授权后再发放积分。必返，最多 32 个字符。
        commit_tag: 手动申请积分的提交标记，自动提交时不返回。可省略，最多 32 个字符。
        code: 商圈会员卡号。可省略，最多 32 个字符。
    """

    mchid: str
    merchant_name: str
    shop_name: str
    shop_number: str
    appid: str
    openid: str
    time_end: str
    amount: int
    transaction_id: str
    commit_tag: Optional[str] = None
    code: Optional[str] = None


class MarketingCircleRefundData(Response):
    """MarketingCircleRefundData 响应字段.

    Attributes:
        mchid: 商圈商户号。服务商代管时用 forSubMerchant 绑定。必返。
        merchant_name: 商圈商户名称。必返，最多 128 个字符。
        shop_name: 商圈小程序登记的门店名称。必返，最多 32 个字符。
        shop_number: 商圈门店编号，须与本地门店对应。必返，最多 128 个字符。
        appid: 会员授权积分的小程序 AppID。必返。
        openid: 会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        refund_time: 退款完成时间。必返。
        pay_amount: 会员原交易实际消费金额，单位分。必返。
        refund_amount: 本次退款金额，单位分。须累计核对已退金额。必返。
        transaction_id: 原微信支付订单号。必返，最多 32 个字符。
        refund_id: 微信支付退款单号。同一笔消费可能有多笔退款。必返，最多 32 个字符。
        code: 商圈会员卡号。可省略，最多 32 个字符。
    """

    mchid: str
    merchant_name: str
    shop_name: str
    shop_number: str
    appid: str
    openid: str
    refund_time: str
    pay_amount: int
    refund_amount: int
    transaction_id: str
    refund_id: str
    code: Optional[str] = None


class PartnerMarketingFavorUseData(Response):
    """PartnerMarketingFavorUseData 响应字段.

    Attributes:
        stock_creator_mchid: 代金券批次创建方商户号，按接收通知的商户号核对。必返。
        stock_id: 微信支付分配的批次号。必返，最多 20 个字符。
        coupon_id: 代金券或消费金标识。同一消费金可多次使用，去重还需核对交易号。必返，最多 20 个字符。
        singleitem_discount_off: 单品优惠信息。可省略。
        discount_to: 减至券优惠限定。可省略。
        coupon_name: 代金券或消费金名称。必返，最多 20 个字符。
        description: 代金券或消费金说明。必返，最多 3000 个字符。
        create_time: 用户领券时间。必返。
        coupon_type: NORMAL 为满减券，CUT_TO 为减至券。必返。
        no_cash: 是否无资金流。必返。
        available_begin_time: 可用开始时间。必返。
        available_end_time: 可用结束时间。必返。
        singleitem: 是否单品优惠。必返。
        normal_coupon_information: 满减券或消费金的面额和门槛。可省略。
        consume_information: 核销记录。缺少明细时先补查，勿直接确认核销。可省略。
        business_type: 消费金可能返回 MULTIUSE。可省略。
        openid: 核销用户在设置回调地址时指定的 AppID 下的 OpenID。可省略，最多 32 个字符。
        status: 当前券状态。入账前仍须核对实际核销记录。必返。
    """

    stock_creator_mchid: str
    stock_id: str
    coupon_id: str
    singleitem_discount_off: Optional[MarketingUseSingleItem] = None
    discount_to: Optional[MarketingUseDiscountTo] = None
    coupon_name: str
    description: str
    create_time: str
    coupon_type: Literal["NORMAL", "CUT_TO"]
    no_cash: bool
    available_begin_time: str
    available_end_time: str
    singleitem: bool
    normal_coupon_information: Optional[MarketingUseNormalCoupon] = None
    consume_information: Optional[MarketingUseConsumption] = None
    business_type: Optional[Literal["MULTIUSE"]] = None
    openid: Optional[str] = None
    status: Literal["SENDED", "USED", "EXPIRED", "RECOVER"]


class PartnerMarketingCircleAuthorizationData(Response):
    """PartnerMarketingCircleAuthorizationData 响应字段.

    Attributes:
        openid: 商圈会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        code: 用户领取会员卡后获得的卡号。必返，最多 32 个字符。
        mchid: 用户开卡时的商圈商户号。服务商可用 forSubMerchant 绑定该商户号。必返。
        auth_type: REGISTERED_MODE 仅开卡，REGISTERED_AND_AUTHORIZATION_MODE 才已授权积分服务。必返。
    """

    openid: str
    code: str
    mchid: str
    auth_type: Literal["REGISTERED_MODE", "REGISTERED_AND_AUTHORIZATION_MODE"]


class PartnerMarketingCirclePaymentData(Response):
    """PartnerMarketingCirclePaymentData 响应字段.

    Attributes:
        mchid: 商圈商户号。服务商代管时用 forSubMerchant 绑定。必返。
        merchant_name: 商圈商户名称。必返，最多 128 个字符。
        shop_name: 商圈小程序登记的门店名称。必返，最多 32 个字符。
        shop_number: 商圈门店编号，须与本地门店对应。必返，最多 128 个字符。
        appid: 会员授权积分的小程序 AppID。必返。
        openid: 会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        time_end: 微信支付交易完成时间。必返。
        amount: 会员实际消费金额，单位分。必返。
        transaction_id: 微信支付订单号。核实授权后再发放积分。必返，最多 32 个字符。
        commit_tag: 手动申请积分的提交标记，自动提交时不返回。可省略，最多 32 个字符。
        code: 商圈会员卡号。可省略，最多 32 个字符。
    """

    mchid: str
    merchant_name: str
    shop_name: str
    shop_number: str
    appid: str
    openid: str
    time_end: str
    amount: int
    transaction_id: str
    commit_tag: Optional[str] = None
    code: Optional[str] = None


class PartnerMarketingCircleRefundData(Response):
    """PartnerMarketingCircleRefundData 响应字段.

    Attributes:
        mchid: 商圈商户号。服务商代管时用 forSubMerchant 绑定。必返。
        merchant_name: 商圈商户名称。必返，最多 128 个字符。
        shop_name: 商圈小程序登记的门店名称。必返，最多 32 个字符。
        shop_number: 商圈门店编号，须与本地门店对应。必返，最多 128 个字符。
        appid: 会员授权积分的小程序 AppID。必返。
        openid: 会员在授权小程序中的 OpenID。必返，最多 128 个字符。
        refund_time: 退款完成时间。必返。
        pay_amount: 会员原交易实际消费金额，单位分。必返。
        refund_amount: 本次退款金额，单位分。须累计核对已退金额。必返。
        transaction_id: 原微信支付订单号。必返，最多 32 个字符。
        refund_id: 微信支付退款单号。同一笔消费可能有多笔退款。必返，最多 32 个字符。
        code: 商圈会员卡号。可省略，最多 32 个字符。
    """

    mchid: str
    merchant_name: str
    shop_name: str
    shop_number: str
    appid: str
    openid: str
    refund_time: str
    pay_amount: int
    refund_amount: int
    transaction_id: str
    refund_id: str
    code: Optional[str] = None


class BrandMemberNoticeValidity(Response):
    """BrandMemberNoticeValidity 响应字段.

    Attributes:
        type: 固定起止时间、领卡后若干天或永久有效。必返。
        available_begin_time: 固定有效期开始时间。可省略。
        available_end_time: 固定有效期结束时间，须晚于开始时间。可省略。
        available_day_after_receive: 领卡后有效天数，最长 30 年。可省略。
    """

    type: Literal["FIX_TIME_RANGE", "FIX_TERM", "PERMANENT"]
    available_begin_time: Optional[str] = None
    available_end_time: Optional[str] = None
    available_day_after_receive: Optional[int] = None


class BrandMemberNoticeCommonField(Response):
    """BrandMemberNoticeCommonField 响应字段.

    Attributes:
        name: 用户填写的开卡信息名称。可省略。
        value: 用户填写的内容，可能包含个人信息。可省略，最多 128 个字符。
    """

    name: Optional[
        Literal[
            "USER_FORM_FLAG_SEX",
            "USER_FORM_FLAG_NAME",
            "USER_FORM_FLAG_BIRTHDAY",
            "USER_FORM_FLAG_ADDRESS",
            "USER_FORM_FLAG_EMAIL",
            "USER_FORM_FLAG_CITY",
        ]
    ] = None
    value: Optional[str] = None


class BrandMemberNoticeCustomField(Response):
    """BrandMemberNoticeCustomField 响应字段.

    Attributes:
        name: 商户自定义的开卡字段名称。可省略，最多 128 个字符。
        user_chosen_values: 用户选择的自定义选项，最多 10 个。可省略，每项最多 8 个字符。
    """

    name: Optional[str] = None
    user_chosen_values: Optional[list[str]] = None


class BrandMemberNoticeUserInformation(Response):
    """BrandMemberNoticeUserInformation 响应字段.

    Attributes:
        common_field_list: 平台提供的通用开卡字段。可省略。
        custom_field_list: 商户自定义的开卡字段。可省略。
    """

    common_field_list: Optional[list[BrandMemberNoticeCommonField]] = None
    custom_field_list: Optional[list[BrandMemberNoticeCustomField]] = None


class PartnerBrandMemberCardNotificationData(Response):
    """PartnerBrandMemberCardNotificationData 响应字段.

    Attributes:
        brand_id: 会员所属品牌 ID，须核对本地授权关系。必返，最多 32 个字符。
        card_id: 会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在模板 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 平台分配时开卡通知中有值，商家分配时由商家确认开卡时填写。删卡通知也可能无卡码。可省略，最多 32 个字符。
        card_color: 卡面 RGB 颜色，格式为 #RRGGBB。必返，最多 7 个字符。
        card_picture_url: 会员卡背景图。必返，最多 512 个字符。
        card_type: 付费、普通、储值三种会员卡。必返。
        phone_number: 已解密的注册手机号。须保护个人信息，不应记录通知明文。可省略，最多 32 个字符。
        level: 商户自定义的会员等级。可省略，最多 10 个字符。
        valid_date_information: 会员有效期。必返。
        pickup_time: 用户领卡时间。必返。
        user_information: 用户开卡时填写的资料。可省略。
        attach: 商户自定义数据，不能代替归属核验。可省略，最多 256 个字符。
        user_card_state: 已领取未激活、生效、过期或失效，删除事件需按 event_type 判断。必返。
        invalid_reason: 商户作废会员卡时提供的原因。可省略，最多 256 个字符。
        invalid_time: 商户作废会员卡的时间。可省略。
        create_time: 会员卡创建时间。必返。
        modify_time: 会员卡更新时间。乱序或重开卡时须核对本地记录。必返。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: Optional[str] = None
    card_color: str
    card_picture_url: str
    card_type: Literal["PURCHASE", "NORMAL", "BALANCE"]
    phone_number: Optional[str] = None
    level: Optional[str] = None
    valid_date_information: BrandMemberNoticeValidity
    pickup_time: str
    user_information: Optional[BrandMemberNoticeUserInformation] = None
    attach: Optional[str] = None
    user_card_state: Literal["UNACTIVATED", "EFFECTIVE", "EXPIRED", "INVALID"]
    invalid_reason: Optional[str] = None
    invalid_time: Optional[str] = None
    create_time: str
    modify_time: str


class PartnerBrandMemberExchangeNotificationData(Response):
    """PartnerBrandMemberExchangeNotificationData 响应字段.

    Attributes:
        record_id: 积分兑券记录 ID，决策和回滚均按记录幂等。必返，最多 64 个字符。
        brand_id: 会员所属品牌 ID，须核对本地授权关系。必返，最多 32 个字符。
        card_id: 会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在模板 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 会员卡在当前模板下的唯一码。必返，最多 32 个字符。
        appid: 会员卡模板的商家 AppID，不是服务商的应用。必返。
        exchange_coupon_template_id: 积分兑券模板 ID。必返，最多 32 个字符。
        deduct_points: 兑券消耗积分。超出安全整数时返回原始十进制字符串。必返。
        product_coupon_id: 商品券 ID。必返。
        product_coupon_stock_type: 商家券、代金券或商品券 2.0 批次。必返。
        stock_id: 本次兑券批次 ID。必返，最多 128 个字符。
    """

    record_id: str
    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    appid: str
    exchange_coupon_template_id: str
    deduct_points: Union[int, str]
    product_coupon_id: str
    product_coupon_stock_type: Literal[
        "PRODUCT_COUPON_STOCK_TYPE_BUSI_FAVOR",
        "PRODUCT_COUPON_STOCK_TYPE_CASH_FAVOR",
        "PRODUCT_COUPON_STOCK_TYPE_BRAND_FAVOR",
    ]
    stock_id: str


class PartnerBrandMemberPointsNotificationData(Response):
    """PartnerBrandMemberPointsNotificationData 响应字段.

    Attributes:
        brand_id: 会员所属品牌 ID，须核对本地授权关系。必返，最多 32 个字符。
        card_id: 会员卡模板 ID。必返，最多 32 个字符。
        openid: 用户在模板 AppID 下的 OpenID。必返，最多 128 个字符。
        user_card_code: 会员卡在当前模板下的唯一码。必返，最多 32 个字符。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str


class PartnerBrandProfitSharingNotificationData(Response):
    """PartnerBrandProfitSharingNotificationData 响应字段.

    Attributes:
        sp_mchid: 分账发起方服务商号，不是接收通知的商户号。必返。
        sub_mchid: 分账出资商户号。可用 forSubMerchant 绑定。必返。
        transaction_id: 原微信支付订单号。必返，最多 32 个字符。
        order_id: 微信分账或回退单号。必返，最多 64 个字符。
        out_order_no: 发起方的分账或回退单号。必返。
        receiver: 分账接收方，只有商户号类型可接收动账通知。必返。
        success_time: 分账或回退成功时间。必返。
    """

    sp_mchid: str
    sub_mchid: str
    transaction_id: str
    order_id: str
    out_order_no: str
    receiver: ProfitSharingNotificationReceiver
    success_time: str


class PartnerDeliveryPlanNotificationData(Response):
    """PartnerDeliveryPlanNotificationData 响应字段.

    Attributes:
        plan_id: 微信支付投放计划 ID。须与该服务商名下的原计划核对。必返，最多 40 个字符。
        plan_state: 创建成功、投放中、暂停、终止或过期。与审核状态分别处理。必返。
        audit_state: 待提审、审核中、通过或驳回。必返。
        change_reason: 计划状态或审核状态的变更原因。必返。
        modify_time: 平台记录的修改时间。用于识别乱序通知，同一时刻状态不一致时请补查。必返。
    """

    plan_id: str
    plan_state: Literal["CREATED", "DELIVERING", "PAUSED", "TERMINATED", "EXPIRED"]
    audit_state: Literal["INITIAL", "PROCESSING", "PASSED", "REJECTED"]
    change_reason: str
    modify_time: str


class PartnerProductCouponNotificationData(Response):
    """PartnerProductCouponNotificationData 响应字段.

    Attributes:
        coupon_code: 本次领取的用户券码，兼容发券和预上传的 40 位上限。多次优惠按券逐次回调、逐券确认。必返，最多 40 个字符。
        brand_id: 商品券归属品牌 ID。请核对本地授权。必返，最多 40 个字符。
        product_coupon_id: 商品券 ID。必返，最多 40 个字符。
        stock_id: 本张券对应的批次 ID。必返，最多 40 个字符。
        stock_bundle_id: 仅多次优惠提供，批次组 ID。可省略，最多 40 个字符。
        user_coupon_bundle_id: 仅多次优惠提供，用户券组 ID。不能用作单张券的去重键。可省略，最多 40 个字符。
        appid: 该批次配置的通知 AppID，用来确定用户 OpenID。必返。
        openid: 领券用户在通知 AppID 下的 OpenID。必返。
        unionid: 领券用户在对应微信开放平台账号下的 UnionID。必返。
        receive_time: 用户领取本张券的时间。必返。
        send_request_no: 原发券请求流水号。必返。
        send_channel: 发券渠道。会员卡积分兑券不发送此通知。必返。
        valid_begin_time: 本张用户券可使用的开始时间。必返。
        valid_end_time: 本张用户券的有效期结束时间。必返。
        phone_number: 用户授权后返回的手机号。请保护个人信息，勿记录明文。可省略。
        country_code: 电话国际区号，不含加号。可省略。
        attach: 发券或预发券时设置的附加信息，不能作为身份依据。可省略，最多 150 个字符。
        channel_custom_info: 发券渠道设置的活动信息，按原始字符串返回。可省略。
    """

    coupon_code: str
    brand_id: str
    product_coupon_id: str
    stock_id: str
    stock_bundle_id: Optional[str] = None
    user_coupon_bundle_id: Optional[str] = None
    appid: str
    openid: str
    unionid: str
    receive_time: str
    send_request_no: str
    send_channel: Literal[
        "BRAND_MANAGE", "API", "RECEIVE_COMPONENT", "MEMBER", "STICKER_GIFT"
    ]
    valid_begin_time: str
    valid_end_time: str
    phone_number: Optional[str] = None
    country_code: Optional[str] = None
    attach: Optional[str] = None
    channel_custom_info: Optional[str] = None


class ProductImageNoticeResult(Response):
    """ProductImageNoticeResult 响应字段.

    Attributes:
        image_url: 图片生成成功后返回的图片地址。必返。
    """

    image_url: str


class PartnerProductImageNotificationData(Response):
    """PartnerProductImageNotificationData 响应字段.

    Attributes:
        task_id: 品牌侧的图片任务 ID，按原任务和品牌核对。必返，最多 40 个字符。
        brand_id: 图片任务所属品牌 ID。必返，最多 40 个字符。
        image_generation_type: 拼图或抠图。必返。
        task_state: 任务执行中、成功或失败。仅成功时有对应类型的图片。必返。
        combine_image_result: 拼图成功时的图片。可省略。
        cut_out_result: 抠图成功时的图片。可省略。
    """

    task_id: str
    brand_id: str
    image_generation_type: Literal["COMBINE_IMAGE", "CUT_OUT"]
    task_state: Literal["PROCESSING", "SUCCESS", "FAIL"]
    combine_image_result: Optional[ProductImageNoticeResult] = None
    cut_out_result: Optional[ProductImageNoticeResult] = None


class PartnerParkingFeeQueryData(Response):
    """PartnerParkingFeeQueryData 响应字段.

    Attributes:
        out_serial_number: 商户停车单号，同一次停车的入场、缴费和离场使用同一编号。必返，最多 64 个字符。
        plate_number: 停车车辆的车牌号码。可省略，最多 16 个字符。
        out_parking_id: 商户系统中的停车场编号。可省略，最多 64 个字符。
    """

    out_serial_number: str
    plate_number: Optional[str] = None
    out_parking_id: Optional[str] = None


class TrafficNoticeAmount(Response):
    """TrafficNoticeAmount 响应字段.

    Attributes:
        total: 订单总金额，单位为分。必返。
        payer_total: 用户实际支付金额，单位为分。可以全额抵扣。可省略。
        currency: 未指定币种时可省略。
    """

    total: int
    payer_total: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None


class TrafficNoticeParkingAmount(Response):
    """TrafficNoticeParkingAmount 响应字段.

    Attributes:
        total: 订单总金额，单位为分。必返。
        payer_total: 实际支付金额，单位为分。可省略。
        currency: 订单币种。可省略。
        discount_total: 停车订单优惠总金额，单位为分。可省略。
    """

    total: int
    payer_total: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    discount_total: Optional[int] = None


class TrafficNoticeDevice(Response):
    """TrafficNoticeDevice 响应字段.

    Attributes:
        device_id: 通行设备号。可省略，最多 32 个字符。
        device_ip: 下单设备 IP，支持 IPv4 和 IPv6。可省略。
    """

    device_id: Optional[str] = None
    device_ip: Optional[str] = None


class TrafficNoticeMobilePromotion(Response):
    """TrafficNoticeMobilePromotion 响应字段.

    Attributes:
        promotion_id: 优惠 ID。可省略，最多 32 个字符。
        name: 优惠名称。可省略，最多 64 个字符。
        scope: 优惠范围。可省略，最多 32 个字符。
        type: 优惠类型。可省略，最多 32 个字符。
        amount: 优惠券面额，单位为分。可省略。
        activity_id: 活动批次 ID。可省略，最多 32 个字符。
        wxpay_contribute: 微信支付出资，单位为分。可省略。
        merchant_contribute: 商户出资，单位为分。可省略。
        other_contribute: 其他出资，单位为分。可省略。
    """

    promotion_id: Optional[str] = None
    name: Optional[str] = None
    scope: Optional[str] = None
    type: Optional[str] = None
    amount: Optional[int] = None
    activity_id: Optional[str] = None
    wxpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None


class TrafficNoticeScoreGoods(Response):
    """TrafficNoticeScoreGoods 响应字段.

    Attributes:
        goods_id: 商品编码。必返，最多 32 个字符。
        quantity: 本次优惠涉及的商品件数。可省略。
        unit_price: 商品单价，单位为分。可省略。
        discount_amount: 商品优惠，单位为分。可省略。
        goods_remark: 商品备注。可省略，最多 128 个字符。
    """

    goods_id: str
    quantity: Optional[int] = None
    unit_price: Optional[int] = None
    discount_amount: Optional[int] = None
    goods_remark: Optional[str] = None


class TrafficNoticeScorePromotion(Response):
    """TrafficNoticeScorePromotion 响应字段.

    Attributes:
        coupon_id: 代金券 ID。必返，最多 32 个字符。
        scope: 适用全场或单品。可省略。
        type: 充值券或免充值券。可省略。
        amount: 本张代金券优惠金额，单位为分。必返。
        wechatpay_contribute: 微信支付出资，单位为分。可省略。
        merchant_contribute: 商户出资，单位为分。可省略。
        other_contribute: 其他出资，单位为分。可省略。
        currency: 优惠币种。可省略。
        name: 代金券名称。可省略，最多 64 个字符。
        stock_id: 代金券对应批次。可省略，最多 32 个字符。
        goods_detail: 适用商品明细。可省略。
    """

    coupon_id: str
    scope: Optional[Literal["GLOBAL", "SINGLE"]] = None
    type: Optional[Literal["CASH", "NOCASH"]] = None
    amount: int
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    name: Optional[str] = None
    stock_id: Optional[str] = None
    goods_detail: Optional[list[TrafficNoticeScoreGoods]] = None


class TrafficNoticeParkingPromotion(Response):
    """TrafficNoticeParkingPromotion 响应字段.

    Attributes:
        coupon_id: 代金券 ID。必返，最多 32 个字符。
        scope: 适用全场或单品。可省略。
        type: 充值券或免充值券。可省略。
        amount: 本张代金券优惠金额，单位为分。必返。
        wechatpay_contribute: 微信支付出资，单位为分。可省略。
        merchant_contribute: 商户出资，单位为分。可省略。
        other_contribute: 其他出资，单位为分。可省略。
        currency: 优惠币种。可省略。
        name: 优惠名称。可省略，最多 128 个字符。
        activity_id: 活动批次 ID。可省略，最多 32 个字符。
    """

    coupon_id: str
    scope: Optional[Literal["GLOBAL", "SINGLE"]] = None
    type: Optional[Literal["CASH", "NOCASH"]] = None
    amount: int
    wechatpay_contribute: Optional[int] = None
    merchant_contribute: Optional[int] = None
    other_contribute: Optional[int] = None
    currency: Optional[Literal["CNY"]] = None
    name: Optional[str] = None
    activity_id: Optional[str] = None


class TrafficNoticeScorePayment(Response):
    """TrafficNoticeScorePayment 响应字段.

    Attributes:
        name: 付费项目名称。按行业规范填写。可省略，最多 20 个字符。
        amount: 付费项目合计金额，单位为分。可省略。
        description: 项目计费说明。可省略，最多 30 个字符。
        count: 付费数量。可省略。
    """

    name: Optional[str] = None
    amount: Optional[int] = None
    description: Optional[str] = None
    count: Optional[int] = None


class TrafficNoticeScoreDiscount(Response):
    """TrafficNoticeScoreDiscount 响应字段.

    Attributes:
        name: 同单不可重复的优惠名称。可省略，最多 20 个字符。
        amount: 已抵扣金额，单位为分。可省略。
        description: 优惠条件说明。可省略，最多 30 个字符。
    """

    name: Optional[str] = None
    amount: Optional[int] = None
    description: Optional[str] = None


class TrafficNoticeScoreRisk(Response):
    """TrafficNoticeScoreRisk 响应字段.

    Attributes:
        name: 前三种属于先免模式，预估费用属于先享模式。必返。
        amount: 风险金额，单位为分。先免模式下也是实际收款上限。必返。
        description: 风险金说明。可省略，最多 30 个字符。
    """

    name: Literal["DEPOSIT", "ADVANCE", "CASH_DEPOSIT", "ESTIMATE_ORDER_COST"]
    amount: int
    description: Optional[str] = None


class TrafficNoticeScoreRange(Response):
    """TrafficNoticeScoreRange 响应字段.

    Attributes:
        start_time: 服务开始时间，支持 yyyyMMdd、yyyyMMddHHmmss 或 OnAccept。必返，最多 14 个字符。
        start_time_remark: 开始时间备注。可省略，最多 20 个字符。
        end_time: 服务结束时间，支持 yyyyMMdd 或 yyyyMMddHHmmss。可省略，最多 14 个字符。
        end_time_remark: 结束时间备注。可省略，最多 20 个字符。
    """

    start_time: str
    start_time_remark: Optional[str] = None
    end_time: Optional[str] = None
    end_time_remark: Optional[str] = None


class TrafficNoticeScoreLocation(Response):
    """TrafficNoticeScoreLocation 响应字段.

    Attributes:
        start_location: 服务开始位置。可省略，最多 20 个字符。
        end_location: 服务结束位置。可省略，最多 20 个字符。
    """

    start_location: Optional[str] = None
    end_location: Optional[str] = None


class TrafficNoticeScoreCollectionDetail(Response):
    """TrafficNoticeScoreCollectionDetail 响应字段.

    Attributes:
        seq: 收款明细序号，从 1 起算。可省略。
        amount: 此笔收款金额，单位为分。必返。
        paid_type: NEWTON 表示通过支付分收款，MCH 表示商户同步其他渠道的收款。可省略。
        paid_time: 收款成功时间，格式为 yyyyMMddHHmmss。必返，最多 14 个字符。
        transaction_id: 支付分渠道的微信支付交易单号。退款时使用此单号，不能用服务订单号替代。可省略，最多 200 个字符。
        promotion_detail: 使用的代金券及单品明细。可省略。
    """

    seq: Optional[int] = None
    amount: int
    paid_type: Optional[Literal["NEWTON", "MCH"]] = None
    paid_time: str
    transaction_id: Optional[str] = None
    promotion_detail: Optional[list[TrafficNoticeScorePromotion]] = None


class TrafficNoticeScoreCollection(Response):
    """TrafficNoticeScoreCollection 响应字段.

    Attributes:
        state: 支付成功通知中的收款状态。必返。
        total_amount: 订单最终收款金额，单位为分。必返。
        paying_amount: 用户待支付的金额，单位为分，支付成功后为零。必返。
        paid_amount: 用户已支付的金额，单位为分，收款成功时等于收款总额。必返。
        details: 收款明细。按实际扣款渠道处理退款。可省略。
    """

    state: Literal["USER_PAID"]
    total_amount: int
    paying_amount: int
    paid_amount: int
    details: Optional[list[TrafficNoticeScoreCollectionDetail]] = None


class TrafficNoticeParkingInfo(Response):
    """TrafficNoticeParkingInfo 响应字段.

    Attributes:
        parking_id: 创建停车入场时取得的微信停车入场标识。必返，最多 32 个字符。
        plate_number: 车牌号，与车牌颜色和入场单共同核对。请勿记录明文。必返，最多 32 个字符。
        plate_color: 车牌颜色。必返。
        start_time: 入场时间。必返。
        parking_name: 停车场名称。必返，最多 32 个字符。
        end_time: 出场时间。必返。
        charging_duration: 计费时长，单位为秒。必返。
        device_id: 停车设备号。必返，最多 32 个字符。
    """

    parking_id: str
    plate_number: str
    plate_color: Literal["BLUE", "GREEN", "YELLOW", "BLACK", "WHITE", "LIMEGREEN"]
    start_time: str
    parking_name: str
    end_time: str
    charging_duration: int
    device_id: str


class TrafficNoticePayer(Response):
    """TrafficNoticePayer 响应字段.

    Attributes:
        openid: 付款人在调用方应用内的标识。必返，最多 128 个字符。
    """

    openid: str


class TrafficMobileContractNotificationData(Response):
    """TrafficMobileContractNotificationData 响应字段.

    Attributes:
        mchid: 字段表中的商户号，服务商模式下为服务商号。与 mch_id 二选一。可省略。
        mch_id: 开发指引及示例中的商户号。与 mchid 二选一。可省略。
        appid: 商户申请签约时的应用 ID。必返。
        openid: 商户 AppID 对应的用户标识。必返，最多 128 个字符。
        plan_id: 签约方案 ID。必返，最多 32 个字符。
        contract_id: 微信支付签约协议号，对应查约的 contract_no。必返，最多 32 个字符。
        contract_code: 商户签约号，对应预签约的 out_contract_code。必返，最多 64 个字符。
        change_type: ADD 表示已签约。DELETE 是已解约终态，同一协议不应被迟到的 ADD 恢复。必返。
        operate_time: 签约或解约发生时间。必返。
        plate_number: 签约车牌号，须与原始协议核对。请勿记录明文。必返，最多 32 个字符。
        plate_color: 字段表为颜色字符串，指引也使用 1 至 6，依次代表蓝、黄、黑、白、绿、黄绿。必返。
    """

    mchid: Optional[str] = None
    mch_id: Optional[str] = None
    appid: str
    openid: str
    plan_id: str
    contract_id: str
    contract_code: str
    change_type: Literal["ADD", "DELETE"]
    operate_time: str
    plate_number: str
    plate_color: Union[int, str]


class TrafficMobilePaymentNotificationData(Response):
    """TrafficMobilePaymentNotificationData 响应字段.

    Attributes:
        mchid: 提交业务请求的商户号，服务商模式下为服务商号。必返。
        appid: 创建扣款订单的应用 ID。必返。
        out_trade_no: 下单使用的商户订单号。必返，最多 32 个字符。
        transaction_id: 成功扣款后返回的微信支付交易单号。可省略，最多 32 个字符。
        attach: 创建订单时配置的附加数据，不能作为身份依据。可省略，最多 128 个字符。
        trade_type: 高速手机免密扣费。必返。
        trade_state: 仅成功或失败事件。接口受理不能作为到账凭证。必返。
        trade_state_desc: 本次扣款结果说明。可省略，最多 256 个字符。
        bank_type: 付款银行。失败时可为空。可省略，最多 32 个字符。
        success_time: 扣款成功时间。可省略。
        payer: 付款人的服务商或直连应用标识，以及可选的特约商户标识。必返。
        amount: 订单金额，须与本地订单核对。必返。
        discount_total: 优惠总金额，单位为分。可省略。
        device_info: 下单设备信息。可省略。
        promotion_detail: 高速扣款优惠明细。可省略。
    """

    mchid: str
    appid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    attach: Optional[str] = None
    trade_type: Literal["AUTH"]
    trade_state: Literal["SUCCESS", "PAY_FAIL"]
    trade_state_desc: Optional[str] = None
    bank_type: Optional[str] = None
    success_time: Optional[str] = None
    payer: TrafficNoticePayer
    amount: TrafficNoticeAmount
    discount_total: Optional[int] = None
    device_info: Optional[TrafficNoticeDevice] = None
    promotion_detail: Optional[list[TrafficNoticeMobilePromotion]] = None


class TrafficPayScoreNotificationData(Response):
    """TrafficPayScoreNotificationData 响应字段.

    Attributes:
        mchid: 提交业务请求的商户号，服务商模式下为服务商号。必返。
        openid: 商户应用下的用户标识。必返，最多 128 个字符。
        notify_url: 直连支付成功时的通知地址。可省略，最多 255 个字符。
        appid: 创建服务订单的应用 ID。必返。
        out_order_no: 商户服务订单号。与实际扣款的交易单号不同。必返，最多 32 个字符。
        service_id: 商户获准使用的支付分服务 ID。必返，最多 32 个字符。
        state: DOING 表示用户已确认，DONE 表示支付成功。必返。
        state_description: 仅用户确认时返回。可省略。
        total_amount: 完结后的订单总金额，单位为分。零元完结时没有收款对象。可省略。
        service_introduction: 服务介绍。必返，最多 20 个字符。
        post_payments: 按行业约定的后付费项目。必返。
        post_discounts: 商户优惠，最多 30 项。可省略。
        risk_fund: 风险金及模式。必返。
        time_range: 服务时间。必返。
        location: 服务地点。可省略。
        attach: 原单附加数据，不能作为身份或金额凭据。可省略，最多 256 个字符。
        order_id: 微信支付分服务单号。可省略，最多 64 个字符。
        need_collection: 是否需要收款。可省略。
        collection: 收款信息。用户确认时尚未收款。可省略。
    """

    mchid: str
    openid: str
    notify_url: Optional[str] = None
    appid: str
    out_order_no: str
    service_id: str
    state: Literal["DOING", "DONE"]
    state_description: Optional[Literal["USER_CONFIRM"]] = None
    total_amount: Optional[int] = None
    service_introduction: str
    post_payments: list[TrafficNoticeScorePayment]
    post_discounts: Optional[list[TrafficNoticeScoreDiscount]] = None
    risk_fund: TrafficNoticeScoreRisk
    time_range: TrafficNoticeScoreRange
    location: Optional[TrafficNoticeScoreLocation] = None
    attach: Optional[str] = None
    order_id: Optional[str] = None
    need_collection: Optional[Literal[True]] = None
    collection: Optional[TrafficNoticeScoreCollection] = None


class TrafficParkingEntryNotificationData(Response):
    """TrafficParkingEntryNotificationData 响应字段.

    Attributes:
        sp_mchid: 调用接口的商户号，直连场景也使用此字段。必返。
        parking_id: 创建停车入场时取得的微信停车入场标识。必返，最多 32 个字符。
        plate_number: 车牌号，与车牌颜色和入场单共同核对。请勿记录明文。必返，最多 32 个字符。
        plate_color: 车牌颜色。必返。
        start_time: 入场时间。必返。
        parking_name: 停车场名称。必返，最多 32 个字符。
        out_parking_no: 商户入场编号。请同时核对微信入场标识。必返，最多 32 个字符。
        free_duration: 免费停车时长，单位为秒。必返。
        parking_state: 本次入场可用或不可用。入场状态不代表已支付。必返。
        blocked_state_description: 不可用原因，分别表示暂停服务、欠费或移除车牌。可省略。
        state_update_time: 状态变动时间，保留毫秒精度，用于防止旧通知覆盖新状态。必返。
    """

    sp_mchid: str
    parking_id: str
    plate_number: str
    plate_color: Literal["BLUE", "GREEN", "YELLOW", "BLACK", "WHITE", "LIMEGREEN"]
    start_time: str
    parking_name: str
    out_parking_no: str
    free_duration: int
    parking_state: Literal["NORMAL", "BLOCKED"]
    blocked_state_description: Optional[Literal["PAUSE", "OVERDUE", "REMOVE"]] = None
    state_update_time: str


class TrafficParkingPaymentNotificationData(Response):
    """TrafficParkingPaymentNotificationData 响应字段.

    Attributes:
        sp_mchid: 调用接口的商户号，直连场景也使用此字段。必返。
        appid: 扣费商户或服务商的应用 ID。必返。
        out_trade_no: 商户扣费订单号。必返。
        transaction_id: 微信支付交易单号。可省略，最多 32 个字符。
        description: 扣费服务描述。必返，最多 128 个字符。
        create_time: 解密后的停车扣费订单时间，区别于通知信封的创建时间。必返。
        trade_state: 扣费成功或失败。垫资还款事件也使用 SUCCESS。必返。
        trade_state_description: 扣费状态说明。可省略，最多 256 个字符。
        success_time: 扣费成功时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 32 个字符。
        attach: 下单附加数据。可省略，最多 128 个字符。
        user_repaid: 仅垫资成功时有效。收到还款通知不能再次入账。可省略。
        trade_scene: 停车场景。必返。
        parking_info: 本次停车及计费信息。必返。
        payer: 付款人标识。可省略。
        amount: 订单金额，须与本地订单核对。必返。
        promotion_detail: 停车优惠。可省略。
    """

    sp_mchid: str
    appid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    description: str
    create_time: str
    trade_state: Literal["SUCCESS", "PAY_FAIL"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    trade_scene: Literal["PARKING"]
    parking_info: TrafficNoticeParkingInfo
    payer: Optional[TrafficNoticePayer] = None
    amount: TrafficNoticeParkingAmount
    promotion_detail: Optional[list[TrafficNoticeParkingPromotion]] = None


class TrafficRefundNotificationData(Response):
    """TrafficRefundNotificationData 响应字段.

    Attributes:
        mchid: 提交业务请求的商户号，服务商模式下为服务商号。必返。
        out_trade_no: 原扣款订单号。支付分下是扣费时生成的订单号，不是 out_order_no。必返，最多 32 个字符。
        transaction_id: 原扣款交易单号。须与原支付分收款明细或交通扣款记录核对。必返，最多 32 个字符。
        out_refund_no: 申请退款时传入的商户退款单号。必返。
        refund_id: 微信支付退款单号。必返，最多 32 个字符。
        refund_status: 退款成功、异常或关闭。异常时处理后主动查单。必返。
        success_time: 退款成功时间，仅在退款成功时返回。可省略。
        user_received_account: 退款入账方，须避免记录敏感信息。必返，最多 64 个字符。
        amount: 原扣款、退款及用户实付实退金额，单位为分。必返。
    """

    mchid: str
    out_trade_no: str
    transaction_id: str
    out_refund_no: str
    refund_id: str
    refund_status: Literal["SUCCESS", "ABNORMAL", "CLOSED"]
    success_time: Optional[str] = None
    user_received_account: str
    amount: RefundNotificationAmount


class PartnerTrafficNoticePayer(Response):
    """PartnerTrafficNoticePayer 响应字段.

    Attributes:
        openid: 付款人在调用方应用内的标识。必返，最多 128 个字符。
        sub_openid: 特约商户应用内的用户标识。可省略，最多 128 个字符。
    """

    openid: str
    sub_openid: Optional[str] = None


class PartnerTrafficMobileContractNotificationData(Response):
    """PartnerTrafficMobileContractNotificationData 响应字段.

    Attributes:
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        sub_appid: 特约商户的应用 ID。可省略。
        sub_openid: 特约商户应用内的用户标识。可省略，最多 128 个字符。
        mchid: 字段表中的商户号，服务商模式下为服务商号。与 mch_id 二选一。可省略。
        mch_id: 开发指引及示例中的商户号。与 mchid 二选一。可省略。
        appid: 商户申请签约时的应用 ID。必返。
        openid: 商户 AppID 对应的用户标识。必返，最多 128 个字符。
        plan_id: 签约方案 ID。必返，最多 32 个字符。
        contract_id: 微信支付签约协议号，对应查约的 contract_no。必返，最多 32 个字符。
        contract_code: 商户签约号，对应预签约的 out_contract_code。必返，最多 64 个字符。
        change_type: ADD 表示已签约。DELETE 是已解约终态，同一协议不应被迟到的 ADD 恢复。必返。
        operate_time: 签约或解约发生时间。必返。
        plate_number: 签约车牌号，须与原始协议核对。请勿记录明文。必返，最多 32 个字符。
        plate_color: 字段表为颜色字符串，指引也使用 1 至 6，依次代表蓝、黄、黑、白、绿、黄绿。必返。
    """

    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None
    mchid: Optional[str] = None
    mch_id: Optional[str] = None
    appid: str
    openid: str
    plan_id: str
    contract_id: str
    contract_code: str
    change_type: Literal["ADD", "DELETE"]
    operate_time: str
    plate_number: str
    plate_color: Union[int, str]


class PartnerTrafficMobilePaymentNotificationData(Response):
    """PartnerTrafficMobilePaymentNotificationData 响应字段.

    Attributes:
        mchid: 提交业务请求的商户号，服务商模式下为服务商号。必返。
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        sub_appid: 特约商户的应用 ID。可省略。
        appid: 创建扣款订单的应用 ID。必返。
        out_trade_no: 下单使用的商户订单号。必返，最多 32 个字符。
        transaction_id: 成功扣款后返回的微信支付交易单号。可省略，最多 32 个字符。
        attach: 创建订单时配置的附加数据，不能作为身份依据。可省略，最多 128 个字符。
        trade_type: 高速手机免密扣费。必返。
        trade_state: 仅成功或失败事件。接口受理不能作为到账凭证。必返。
        trade_state_desc: 本次扣款结果说明。可省略，最多 256 个字符。
        bank_type: 付款银行。失败时可为空。可省略，最多 32 个字符。
        success_time: 扣款成功时间。可省略。
        payer: 付款人的服务商或直连应用标识，以及可选的特约商户标识。必返。
        amount: 订单金额，须与本地订单核对。必返。
        discount_total: 优惠总金额，单位为分。可省略。
        device_info: 下单设备信息。可省略。
        promotion_detail: 高速扣款优惠明细。可省略。
    """

    mchid: str
    sub_mchid: str
    sub_appid: Optional[str] = None
    appid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    attach: Optional[str] = None
    trade_type: Literal["AUTH"]
    trade_state: Literal["SUCCESS", "PAY_FAIL"]
    trade_state_desc: Optional[str] = None
    bank_type: Optional[str] = None
    success_time: Optional[str] = None
    payer: PartnerTrafficNoticePayer
    amount: TrafficNoticeAmount
    discount_total: Optional[int] = None
    device_info: Optional[TrafficNoticeDevice] = None
    promotion_detail: Optional[list[TrafficNoticeMobilePromotion]] = None


class PartnerTrafficPayScoreNotificationData(Response):
    """PartnerTrafficPayScoreNotificationData 响应字段.

    Attributes:
        mchid: 提交业务请求的商户号，服务商模式下为服务商号。必返。
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        sub_appid: 特约商户的应用 ID。可省略。
        sub_openid: 特约商户应用内的用户标识。可省略，最多 128 个字符。
        openid: 未指定子商户应用时使用的服务商侧用户标识。可省略，最多 128 个字符。
        appid: 创建服务订单的应用 ID。必返。
        out_order_no: 商户服务订单号。与实际扣款的交易单号不同。必返，最多 32 个字符。
        service_id: 商户获准使用的支付分服务 ID。必返，最多 32 个字符。
        state: DOING 表示用户已确认，DONE 表示支付成功。必返。
        state_description: 仅用户确认时返回。可省略。
        total_amount: 完结后的订单总金额，单位为分。零元完结时没有收款对象。可省略。
        service_introduction: 服务介绍。必返，最多 20 个字符。
        post_payments: 按行业约定的后付费项目。必返。
        post_discounts: 商户优惠，最多 30 项。可省略。
        risk_fund: 风险金及模式。必返。
        time_range: 服务时间。必返。
        location: 服务地点。可省略。
        attach: 原单附加数据，不能作为身份或金额凭据。可省略，最多 256 个字符。
        order_id: 微信支付分服务单号。可省略，最多 64 个字符。
        need_collection: 是否需要收款。可省略。
        collection: 收款信息。用户确认时尚未收款。可省略。
    """

    mchid: str
    sub_mchid: str
    sub_appid: Optional[str] = None
    sub_openid: Optional[str] = None
    openid: Optional[str] = None
    appid: str
    out_order_no: str
    service_id: str
    state: Literal["DOING", "DONE"]
    state_description: Optional[Literal["USER_CONFIRM"]] = None
    total_amount: Optional[int] = None
    service_introduction: str
    post_payments: list[TrafficNoticeScorePayment]
    post_discounts: Optional[list[TrafficNoticeScoreDiscount]] = None
    risk_fund: TrafficNoticeScoreRisk
    time_range: TrafficNoticeScoreRange
    location: Optional[TrafficNoticeScoreLocation] = None
    attach: Optional[str] = None
    order_id: Optional[str] = None
    need_collection: Optional[Literal[True]] = None
    collection: Optional[TrafficNoticeScoreCollection] = None


class PartnerTrafficParkingEntryNotificationData(Response):
    """PartnerTrafficParkingEntryNotificationData 响应字段.

    Attributes:
        sp_mchid: 调用接口的商户号，直连场景也使用此字段。必返。
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        parking_id: 创建停车入场时取得的微信停车入场标识。必返，最多 32 个字符。
        plate_number: 车牌号，与车牌颜色和入场单共同核对。请勿记录明文。必返，最多 32 个字符。
        plate_color: 车牌颜色。必返。
        start_time: 入场时间。必返。
        parking_name: 停车场名称。必返，最多 32 个字符。
        out_parking_no: 商户入场编号。请同时核对微信入场标识。必返，最多 32 个字符。
        free_duration: 免费停车时长，单位为秒。必返。
        parking_state: 本次入场可用或不可用。入场状态不代表已支付。必返。
        blocked_state_description: 不可用原因，分别表示暂停服务、欠费或移除车牌。可省略。
        state_update_time: 状态变动时间，保留毫秒精度，用于防止旧通知覆盖新状态。必返。
    """

    sp_mchid: str
    sub_mchid: str
    parking_id: str
    plate_number: str
    plate_color: Literal["BLUE", "GREEN", "YELLOW", "BLACK", "WHITE", "LIMEGREEN"]
    start_time: str
    parking_name: str
    out_parking_no: str
    free_duration: int
    parking_state: Literal["NORMAL", "BLOCKED"]
    blocked_state_description: Optional[Literal["PAUSE", "OVERDUE", "REMOVE"]] = None
    state_update_time: str


class PartnerTrafficParkingPaymentNotificationData(Response):
    """PartnerTrafficParkingPaymentNotificationData 响应字段.

    Attributes:
        sp_mchid: 调用接口的商户号，直连场景也使用此字段。必返。
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        sub_appid: 特约商户的应用 ID。可省略。
        appid: 扣费商户或服务商的应用 ID。必返。
        out_trade_no: 商户扣费订单号。必返。
        transaction_id: 微信支付交易单号。可省略，最多 32 个字符。
        description: 扣费服务描述。必返，最多 128 个字符。
        create_time: 解密后的停车扣费订单时间，区别于通知信封的创建时间。必返。
        trade_state: 扣费成功或失败。垫资还款事件也使用 SUCCESS。必返。
        trade_state_description: 扣费状态说明。可省略，最多 256 个字符。
        success_time: 扣费成功时间。可省略。
        bank_type: BPA 表示微信垫资。可省略，最多 32 个字符。
        attach: 下单附加数据。可省略，最多 128 个字符。
        user_repaid: 仅垫资成功时有效。收到还款通知不能再次入账。可省略。
        trade_scene: 停车场景。必返。
        parking_info: 本次停车及计费信息。必返。
        payer: 付款人标识。可省略。
        amount: 订单金额，须与本地订单核对。必返。
        promotion_detail: 停车优惠。可省略。
    """

    sp_mchid: str
    sub_mchid: str
    sub_appid: Optional[str] = None
    appid: str
    out_trade_no: str
    transaction_id: Optional[str] = None
    description: str
    create_time: str
    trade_state: Literal["SUCCESS", "PAY_FAIL"]
    trade_state_description: Optional[str] = None
    success_time: Optional[str] = None
    bank_type: Optional[str] = None
    attach: Optional[str] = None
    user_repaid: Optional[Literal["Y", "N"]] = None
    trade_scene: Literal["PARKING"]
    parking_info: TrafficNoticeParkingInfo
    payer: Optional[PartnerTrafficNoticePayer] = None
    amount: TrafficNoticeParkingAmount
    promotion_detail: Optional[list[TrafficNoticeParkingPromotion]] = None


class PartnerTrafficRefundNotificationData(Response):
    """PartnerTrafficRefundNotificationData 响应字段.

    Attributes:
        sp_mchid: 申请退款的服务商号。必返。
        sub_mchid: 特约商户号。固定回调入口可用 forSubMerchant 在初始化时绑定。必返。
        out_trade_no: 原扣款订单号。支付分下是扣费时生成的订单号，不是 out_order_no。必返，最多 32 个字符。
        transaction_id: 原扣款交易单号。须与原支付分收款明细或交通扣款记录核对。必返，最多 32 个字符。
        out_refund_no: 申请退款时传入的商户退款单号。必返。
        refund_id: 微信支付退款单号。必返，最多 32 个字符。
        refund_status: 退款成功、异常或关闭。异常时处理后主动查单。必返。
        success_time: 退款成功时间，仅在退款成功时返回。可省略。
        user_received_account: 退款入账方，须避免记录敏感信息。必返，最多 64 个字符。
        amount: 原扣款、退款及用户实付实退金额，单位为分。必返。
    """

    sp_mchid: str
    sub_mchid: str
    out_trade_no: str
    transaction_id: str
    out_refund_no: str
    refund_id: str
    refund_status: Literal["SUCCESS", "ABNORMAL", "CLOSED"]
    success_time: Optional[str] = None
    user_received_account: str
    amount: RefundNotificationAmount


class MedicalNoticeCashAdd(Response):
    """MedicalNoticeCashAdd 响应字段.

    Attributes:
        cash_add_fee: 自费部分的加收金额，单位为分。必返。
        cash_add_type: 自费部分加收费用的类型。必返。
    """

    cash_add_fee: Union[int, str]
    cash_add_type: Literal["DEFAULT_ADD_TYPE", "FREIGHT", "OTHER_MEDICAL_EXPENSES"]


class MedicalNoticeCashReduce(Response):
    """MedicalNoticeCashReduce 响应字段.

    Attributes:
        cash_reduce_fee: 自费部分的减免金额，单位为分。必返。
        cash_reduce_type: 自费部分减免费用的类型。必返。
    """

    cash_reduce_fee: Union[int, str]
    cash_reduce_type: Literal[
        "DEFAULT_REDUCE_TYPE",
        "HOSPITAL_REDUCE",
        "PHARMACY_DISCOUNT",
        "DISCOUNT",
        "PRE_PAYMENT",
        "DEPOSIT_DEDUCTION",
    ]


class MedicalPaymentNotificationData(Response):
    """MedicalPaymentNotificationData 响应字段.

    Attributes:
        mix_trade_no: 医保自费混合订单号。核对本地原单及支付状态后再处理，不能以自费交易成功替代混合收款成功。必返，最多 32 个字符。
        mix_pay_status: 医保混合支付的整体状态。必返。
        self_pay_status: 自费部分的支付状态。可省略。
        med_ins_pay_status: 医保部分的支付状态。可省略。
        paid_time: 医保支付订单的支付成功时间。可省略。
        passthrough_response_content: 医保支付响应的透传内容。可省略，最多 2048 个字符。
        mix_pay_type: 医保与自费的支付组合方式。必返。
        order_type: 医保支付订单的业务类型。可省略。
        appid: 医疗机构的应用 ID。必返。
        openid: 用户在 appid 下的标识。必返，最多 128 个字符。
        pay_for_relatives: 是否为亲属代付。可省略。
        out_trade_no: 医疗机构订单号。必返，最多 64 个字符。
        serial_no: 医疗机构订单号。通知字段表上限为 20 个字符。可省略，最多 20 个字符。
        pay_order_id: 医保局返回的支付单 ID。可省略，最多 64 个字符。
        pay_auth_no: 医保局支付授权码。敏感信息不得写入日志。可省略，最多 40 个字符。
        geo_location: 用户所在位置的经度和纬度，以英文逗号分隔。可省略，最多 40 个字符。
        city_id: 接入医保支付的城市编码。必返，最多 8 个字符。
        med_inst_name: 医药机构名称。必返，最多 128 个字符。
        med_inst_no: 医药机构编号。必返，最多 32 个字符。
        med_ins_order_create_time: 医保订单创建时间。可省略。
        total_fee: 订单总金额，单位为分。通知中的金额按 uint64 核验，超出安全整数范围时保留十进制字符串。必返。
        med_ins_gov_fee: 医保结算后的统筹支付金额，单位为分。可省略。
        med_ins_self_fee: 医保结算后的个人账户支付金额，单位为分。可省略。
        med_ins_other_fee: 医保结算后的其他津贴支付金额，单位为分。可省略。
        med_ins_cash_fee: 医保结算后需自费的金额，单位为分。可省略。
        wechat_pay_cash_fee: 通过微信支付的自费金额，单位为分。可省略。
        cash_add_detail: 通知中的现金补充明细是单个对象。可省略。
        cash_reduce_detail: 通知中的现金减免明细是单个对象。可省略。
        callback_url: 平台推送业务结果通知的回调地址。必返，最多 256 个字符。
        prepay_id: 自费基础支付的预支付标识。以混合订单状态确认整笔收款。可省略。
        passthrough_request_content: 医保支付请求的透传内容。可省略，最多 2048 个字符。
        extends: 医保支付扩展信息。可省略，最多 512 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略，最多 128 个字符。
        channel_no: 分配给医药机构的医保支付渠道号。可省略，最多 32 个字符。
        med_ins_test_env: 与原单医保授权环境核对，避免将测试通知计入正式账本。可省略。
    """

    mix_trade_no: str
    mix_pay_status: Literal["MIX_PAY_SUCCESS"]
    self_pay_status: Optional[Literal["SELF_PAY_SUCCESS", "NO_SELF_PAY"]] = None
    med_ins_pay_status: Optional[Literal["MED_INS_PAY_SUCCESS", "NO_MED_INS_PAY"]] = (
        None
    )
    paid_time: Optional[str] = None
    passthrough_response_content: Optional[str] = None
    mix_pay_type: Literal["CASH_ONLY", "INSURANCE_ONLY", "CASH_AND_INSURANCE"]
    order_type: Optional[
        Literal[
            "REG_PAY",
            "DIAG_PAY",
            "COVID_EXAM_PAY",
            "IN_HOSP_PAY",
            "PHARMACY_PAY",
            "INSURANCE_PAY",
            "INT_REG_PAY",
            "INT_RE_DIAG_PAY",
            "INT_RX_PAY",
            "COVID_ANTIGEN_PAY",
            "MED_PAY",
        ]
    ] = None
    appid: str
    openid: str
    pay_for_relatives: Optional[bool] = None
    out_trade_no: str
    serial_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_auth_no: Optional[str] = None
    geo_location: Optional[str] = None
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: Optional[str] = None
    total_fee: Union[int, str]
    med_ins_gov_fee: Optional[Union[int, str]] = None
    med_ins_self_fee: Optional[Union[int, str]] = None
    med_ins_other_fee: Optional[Union[int, str]] = None
    med_ins_cash_fee: Optional[Union[int, str]] = None
    wechat_pay_cash_fee: Optional[Union[int, str]] = None
    cash_add_detail: Optional[MedicalNoticeCashAdd] = None
    cash_reduce_detail: Optional[MedicalNoticeCashReduce] = None
    callback_url: str
    prepay_id: Optional[str] = None
    passthrough_request_content: Optional[str] = None
    extends: Optional[str] = None
    attach: Optional[str] = None
    channel_no: Optional[str] = None
    med_ins_test_env: Optional[bool] = None


class PartnerMedicalPaymentNotificationData(Response):
    """PartnerMedicalPaymentNotificationData 响应字段.

    Attributes:
        mix_trade_no: 医保自费混合订单号。核对本地原单及支付状态后再处理，不能以自费交易成功替代混合收款成功。必返，最多 32 个字符。
        mix_pay_status: 医保混合支付的整体状态。必返。
        self_pay_status: 自费部分的支付状态。可省略。
        med_ins_pay_status: 医保部分的支付状态。可省略。
        paid_time: 医保支付订单的支付成功时间。可省略。
        passthrough_response_content: 医保支付响应的透传内容。可省略，最多 2048 个字符。
        mix_pay_type: 医保与自费的支付组合方式。必返。
        order_type: 医保支付订单的业务类型。可省略。
        appid: 从业机构或服务商的应用 ID。必返。
        pay_for_relatives: 是否为亲属代付。可省略。
        out_trade_no: 从业机构或服务商订单号。必返，最多 64 个字符。
        serial_no: 医疗机构订单号。通知字段表上限为 20 个字符。可省略，最多 20 个字符。
        pay_order_id: 医保局返回的支付单 ID。可省略，最多 64 个字符。
        pay_auth_no: 医保局支付授权码。敏感信息不得写入日志。可省略，最多 40 个字符。
        geo_location: 用户所在位置的经度和纬度，以英文逗号分隔。可省略，最多 40 个字符。
        city_id: 接入医保支付的城市编码。必返，最多 8 个字符。
        med_inst_name: 医药机构名称。必返，最多 128 个字符。
        med_inst_no: 医药机构编号。必返，最多 32 个字符。
        med_ins_order_create_time: 医保订单创建时间。可省略。
        total_fee: 订单总金额，单位为分。通知中的金额按 uint64 核验，超出安全整数范围时保留十进制字符串。必返。
        med_ins_gov_fee: 医保结算后的统筹支付金额，单位为分。可省略。
        med_ins_self_fee: 医保结算后的个人账户支付金额，单位为分。可省略。
        med_ins_other_fee: 医保结算后的其他津贴支付金额，单位为分。可省略。
        med_ins_cash_fee: 医保结算后需自费的金额，单位为分。可省略。
        wechat_pay_cash_fee: 通过微信支付的自费金额，单位为分。可省略。
        cash_add_detail: 通知中的现金补充明细是单个对象。可省略。
        cash_reduce_detail: 通知中的现金减免明细是单个对象。可省略。
        callback_url: 平台推送业务结果通知的回调地址。必返，最多 256 个字符。
        prepay_id: 自费基础支付的预支付标识。以混合订单状态确认整笔收款。可省略。
        passthrough_request_content: 医保支付请求的透传内容。可省略，最多 2048 个字符。
        extends: 医保支付扩展信息。可省略，最多 512 个字符。
        attach: 商户随请求传入的附加数据，请勿包含敏感信息。可省略，最多 128 个字符。
        channel_no: 分配给医药机构的医保支付渠道号。可省略，最多 32 个字符。
        med_ins_test_env: 与原单医保授权环境核对，避免将测试通知计入正式账本。可省略。
        sub_mchid: 医疗机构商户号。必返。
        sub_appid: 医疗机构应用 ID。必返。
        openid: 用户在 appid 下的标识。与 sub_openid 二选一。可省略，最多 128 个字符。
        sub_openid: 用户在 sub_appid 下的标识。与 openid 二选一。可省略，最多 128 个字符。
    """

    mix_trade_no: str
    mix_pay_status: Literal["MIX_PAY_SUCCESS"]
    self_pay_status: Optional[Literal["SELF_PAY_SUCCESS", "NO_SELF_PAY"]] = None
    med_ins_pay_status: Optional[Literal["MED_INS_PAY_SUCCESS", "NO_MED_INS_PAY"]] = (
        None
    )
    paid_time: Optional[str] = None
    passthrough_response_content: Optional[str] = None
    mix_pay_type: Literal["CASH_ONLY", "INSURANCE_ONLY", "CASH_AND_INSURANCE"]
    order_type: Optional[
        Literal[
            "REG_PAY",
            "DIAG_PAY",
            "COVID_EXAM_PAY",
            "IN_HOSP_PAY",
            "PHARMACY_PAY",
            "INSURANCE_PAY",
            "INT_REG_PAY",
            "INT_RE_DIAG_PAY",
            "INT_RX_PAY",
            "COVID_ANTIGEN_PAY",
            "MED_PAY",
        ]
    ] = None
    appid: str
    pay_for_relatives: Optional[bool] = None
    out_trade_no: str
    serial_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_auth_no: Optional[str] = None
    geo_location: Optional[str] = None
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: Optional[str] = None
    total_fee: Union[int, str]
    med_ins_gov_fee: Optional[Union[int, str]] = None
    med_ins_self_fee: Optional[Union[int, str]] = None
    med_ins_other_fee: Optional[Union[int, str]] = None
    med_ins_cash_fee: Optional[Union[int, str]] = None
    wechat_pay_cash_fee: Optional[Union[int, str]] = None
    cash_add_detail: Optional[MedicalNoticeCashAdd] = None
    cash_reduce_detail: Optional[MedicalNoticeCashReduce] = None
    callback_url: str
    prepay_id: Optional[str] = None
    passthrough_request_content: Optional[str] = None
    extends: Optional[str] = None
    attach: Optional[str] = None
    channel_no: Optional[str] = None
    med_ins_test_env: Optional[bool] = None
    sub_mchid: str
    sub_appid: str
    openid: Optional[str] = None
    sub_openid: Optional[str] = None


class InvoiceNoticeItem(Response):
    """InvoiceNoticeItem 响应字段.

    Attributes:
        fapiao_id: 商户发票单号，须核对该发票与本地申请单的关联。必返，最多 32 个字符。
        fapiao_status: 单张发票的开具或冲红状态，不能代表整个申请单。必返。
        card_status: 单张发票的微信卡包状态，与开票状态分别处理。必返。
    """

    fapiao_id: str
    fapiao_status: Literal[
        "ISSUE_ACCEPTED",
        "ISSUED",
        "ISSUE_FAILED",
        "REVERSE_ACCEPTED",
        "REVERSED",
        "REVERSE_FAILED",
    ]
    card_status: Literal["INSERT_ACCEPTED", "INSERTED", "DISCARD_ACCEPTED", "DISCARDED"]


class InvoiceCardNoticeItem(Response):
    """InvoiceCardNoticeItem 响应字段.

    Attributes:
        fapiao_id: 商户发票单号，须核对该发票与本地申请单的关联。必返，最多 32 个字符。
        fapiao_status: 单张发票的开具或冲红状态，不能代表整个申请单。必返。
        card_status: 单张发票的微信卡包状态，与开票状态分别处理。必返。
    """

    fapiao_id: str
    fapiao_status: Literal["ISSUE_ACCEPTED", "ISSUED", "REVERSE_ACCEPTED", "REVERSED"]
    card_status: Literal["INSERT_ACCEPTED", "INSERTED", "DISCARD_ACCEPTED", "DISCARDED"]


class InvoiceTitleNotificationData(Response):
    """InvoiceTitleNotificationData 响应字段.

    Attributes:
        mchid: 接收通知的服务商商户号。必返。
        sub_mchid: 子商户号可省略。绑定子商户的入口要求此字段存在且匹配。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时为微信支付订单号。必返，最多 64 个字符。
        apply_time: 用户完成抬头填写的时间，采用 RFC3339 格式。必返。
    """

    mchid: str
    sub_mchid: Optional[str] = None
    fapiao_apply_id: str
    apply_time: str


class InvoiceIssueNotificationData(Response):
    """InvoiceIssueNotificationData 响应字段.

    Attributes:
        mchid: 接收通知的服务商商户号。必返。
        sub_mchid: 服务商模式下的子商户号。必返。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时为微信支付订单号。必返，最多 64 个字符。
        fapiao_information: 申请单下全部发票的状态快照，按商户发票单号逐张核对。必返。
    """

    mchid: str
    sub_mchid: str
    fapiao_apply_id: str
    fapiao_information: list[InvoiceNoticeItem]


class InvoiceReverseNotificationData(Response):
    """InvoiceReverseNotificationData 响应字段.

    Attributes:
        mchid: 接收通知的服务商商户号。必返。
        sub_mchid: 服务商模式下的子商户号。必返。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时为微信支付订单号。必返，最多 64 个字符。
        fapiao_information: 申请单下全部发票的状态快照，按商户发票单号逐张核对。必返。
    """

    mchid: str
    sub_mchid: str
    fapiao_apply_id: str
    fapiao_information: list[InvoiceNoticeItem]


class InvoiceInsertNotificationData(Response):
    """InvoiceInsertNotificationData 响应字段.

    Attributes:
        mchid: 接收通知的服务商商户号。必返。
        sub_mchid: 服务商模式下的子商户号。必返。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时为微信支付订单号。必返，最多 64 个字符。
        fapiao_information: 申请单下全部发票的状态快照，按商户发票单号逐张核对。必返。
    """

    mchid: str
    sub_mchid: str
    fapiao_apply_id: str
    fapiao_information: list[InvoiceCardNoticeItem]


class InvoiceDiscardNotificationData(Response):
    """InvoiceDiscardNotificationData 响应字段.

    Attributes:
        mchid: 接收通知的服务商商户号。必返。
        sub_mchid: 服务商模式下的子商户号。必返。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时为微信支付订单号。必返，最多 64 个字符。
        fapiao_information: 申请单下全部发票的状态快照，按商户发票单号逐张核对。必返。
    """

    mchid: str
    sub_mchid: str
    fapiao_apply_id: str
    fapiao_information: list[InvoiceCardNoticeItem]


class LegacyViolationData(Response):
    """LegacyViolationData 响应字段.

    Attributes:
        sub_mchid: 收到平台处置记录的子商户号。按受理关系核对，建议在可信入口绑定。必返。
        company_name: 违规商户的主体名称。必返，最多 64 个字符。
        record_id: 旧处置记录标识。与子商户、事件类型一同核对，勿直接当成订阅流水编号。必返，最多 128 个字符。
        punish_plan: 平台给出的处罚方案原文，不能按固定枚举判断是否恢复权限。必返，最多 2048 个字符。
        punish_time: 平台处置时间，采用 RFC 3339 格式。必返。
        punish_description: 商户违规处罚说明。必返，最多 128 个字符。
        risk_type: 处置风险类型。申诉成功后仍须查询是否解除管控。必返。
        risk_description: 商户违规风险说明。必返，最多 2048 个字符。
    """

    sub_mchid: str
    company_name: str
    record_id: str
    punish_plan: str
    punish_time: str
    punish_description: str
    risk_type: Literal[
        "ONE_YUAN_PURCHASES",
        "MULTI_LEVEL_DISTRIBUTION_REBATE",
        "PROHIBITED_BUSINESS_CATEGORIES",
        "CASH_ADVANCE_VIA_CREDIT_CARD",
        "INDUCING_USERS_TO_MAKE_PAYMENTS",
        "FRAUD",
        "MALICIOUS_FAN_COUNT_BOOSTING",
        "CROSS_CATEGORY_ACTIVITIES",
        "CROSS_CATEGORY_BUSINESS",
        "GAMBLING",
        "LEWD_CONTENT",
        "UNLICENSED_PAYMENT_AND_SETTLEMENT_BUSINESS",
        "INVESTMENT",
        "TRANSACTION_DISPUTE",
        "CROSS_BORDER_USE_OF_DOMESTIC_PAYMENT_API",
        "OVERSEAS_ACTIVITIES_OUTSIDE_THE_BUSINESS_SCOPE_APPROVED_BY_REGULATORY_AUTHORITIES",
        "UNUSUAL_TRANSACTION",
        "UNLICENSED_BUSINESS",
        "WEALTH_INVESTMENT",
        "AFFILIATED_TO_A_VIOLATING_ENTITY",
        "INVOLVED_IN_A_JUDICIAL_CASE",
        "INCORRECT_INFORMATION_SUBMITTED",
        "APPEAL_SUCCESSFUL",
        "REPORTED_BY_OTHERS",
        "VIOLATING_SMART_CATERING_ACTIVITIES",
        "MORE_THAN_ONE_MERCHANT_UNDER_A_SINGLE_MERCHANT_ID",
        "CROSS_REGION_USE_OF_INTERNATIONAL_PAYMENT_API",
        "UNUSUAL_REAL_TIME_TRANSACTION",
        "UNACCEPTABLE_DOCUMENTS",
        "LARGE_AMOUNT_TRANSACTION",
        "ALL_MERCHANTS_HAVE_CONFIRMED_THE_WILLINGNESS_TO_OPEN_AN_ACCOUNT",
        "UNCONFIRMED_WILLINGNESS_TO_OPEN_AN_ACCOUNT",
        "INACTIVE_TRANSACTION",
        "OTHER_UNUSUAL_ACTIVITIES",
    ]
    risk_description: str


for _model in (
    PaidAmount,
    PaidPayer,
    PaidTransaction,
    PartnerPaidPayer,
    PartnerPaidTransaction,
    RefundNotificationAmount,
    RefundNotificationData,
    PartnerRefundNotificationData,
    PaidCombineOrder,
    PartnerPaidCombineOrder,
    PaidCombineTransaction,
    PartnerPaidCombineTransaction,
    SecurityNotificationData,
    PartnerSecurityNotificationData,
    ProfitSharingNotificationReceiver,
    ProfitSharingNotificationData,
    PartnerProfitSharingNotificationData,
    TransferBatchNotificationData,
    TransferNotificationData,
    TransferAuthorizationNotificationData,
    MerchantSubscriptionTopic,
    MerchantSubscriptionContent,
    MerchantSubscriptionData,
    ComplaintNotificationData,
    PartnerComplaintNotificationData,
    PartnerEcommercePaidTransaction,
    PartnerEcommercePaidCombineOrder,
    PartnerEcommercePaidCombineTransaction,
    PartnerEcommerceProfitSharingNotificationData,
    PartnerEcommerceRefundNotificationData,
    PartnerEcommerceWithdrawalNotificationData,
    MarketingUseSingleItem,
    MarketingUseDiscountTo,
    MarketingUseNormalCoupon,
    MarketingUseGoods,
    MarketingUseConsumption,
    MarketingFavorUseData,
    MarketingCircleAuthorizationData,
    MarketingCirclePaymentData,
    MarketingCircleRefundData,
    PartnerMarketingFavorUseData,
    PartnerMarketingCircleAuthorizationData,
    PartnerMarketingCirclePaymentData,
    PartnerMarketingCircleRefundData,
    BrandMemberNoticeValidity,
    BrandMemberNoticeCommonField,
    BrandMemberNoticeCustomField,
    BrandMemberNoticeUserInformation,
    PartnerBrandMemberCardNotificationData,
    PartnerBrandMemberExchangeNotificationData,
    PartnerBrandMemberPointsNotificationData,
    PartnerBrandProfitSharingNotificationData,
    PartnerDeliveryPlanNotificationData,
    PartnerProductCouponNotificationData,
    ProductImageNoticeResult,
    PartnerProductImageNotificationData,
    PartnerParkingFeeQueryData,
    TrafficNoticeAmount,
    TrafficNoticeParkingAmount,
    TrafficNoticeDevice,
    TrafficNoticeMobilePromotion,
    TrafficNoticeScoreGoods,
    TrafficNoticeScorePromotion,
    TrafficNoticeParkingPromotion,
    TrafficNoticeScorePayment,
    TrafficNoticeScoreDiscount,
    TrafficNoticeScoreRisk,
    TrafficNoticeScoreRange,
    TrafficNoticeScoreLocation,
    TrafficNoticeScoreCollectionDetail,
    TrafficNoticeScoreCollection,
    TrafficNoticeParkingInfo,
    TrafficNoticePayer,
    TrafficMobileContractNotificationData,
    TrafficMobilePaymentNotificationData,
    TrafficPayScoreNotificationData,
    TrafficParkingEntryNotificationData,
    TrafficParkingPaymentNotificationData,
    TrafficRefundNotificationData,
    PartnerTrafficNoticePayer,
    PartnerTrafficMobileContractNotificationData,
    PartnerTrafficMobilePaymentNotificationData,
    PartnerTrafficPayScoreNotificationData,
    PartnerTrafficParkingEntryNotificationData,
    PartnerTrafficParkingPaymentNotificationData,
    PartnerTrafficRefundNotificationData,
    MedicalNoticeCashAdd,
    MedicalNoticeCashReduce,
    MedicalPaymentNotificationData,
    PartnerMedicalPaymentNotificationData,
    InvoiceNoticeItem,
    InvoiceCardNoticeItem,
    InvoiceTitleNotificationData,
    InvoiceIssueNotificationData,
    InvoiceReverseNotificationData,
    InvoiceInsertNotificationData,
    InvoiceDiscardNotificationData,
    LegacyViolationData,
):
    _model.__module__ = f"{__package__}.responses"
