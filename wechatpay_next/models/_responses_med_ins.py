"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class MedicalCashAddInfo(Response):
    """MedicalCashAddInfo 响应字段.

    Attributes:
        cash_add_fee: 补充费用，单位分。必返。
        cash_add_type: 补充费用类别。必返。
    """

    cash_add_fee: int
    cash_add_type: Literal["DEFAULT_ADD_TYPE", "FREIGHT", "OTHER_MEDICAL_EXPENSES"]


class MedicalCashReduceInfo(Response):
    """MedicalCashReduceInfo 响应字段.

    Attributes:
        cash_reduce_fee: 减免金额，单位分。必返。
        cash_reduce_type: 减免类别。必返。
    """

    cash_reduce_fee: int
    cash_reduce_type: Literal[
        "DEFAULT_REDUCE_TYPE",
        "HOSPITAL_REDUCE",
        "PHARMACY_DISCOUNT",
        "DISCOUNT",
        "PRE_PAYMENT",
        "DEPOSIT_DEDUCTION",
    ]


class MedicalOrder(Response):
    """MedicalOrder 响应字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。必返，最多 32 个字符。
        mix_pay_status: 整单状态。只收到自费支付成功通知不能确认整单成功。必返。
        self_pay_status: 微信自费部分的支付状态。必返。
        med_ins_pay_status: 医保部分的支付状态。必返。
        paid_time: 整单支付时间，RFC 3339。可省略。
        passthrough_response_content: 医保机构透传的响应数据。可省略，最多 2048 个字符。
        appid: 下单方的应用 ID。必返。
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必返。
        order_type: 医疗业务订单类型。必返。
        openid: 用户在下单方 appid 下的标识。必返，最多 128 个字符。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。可省略。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必返，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必返，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。可省略，最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。可省略，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。可省略，最多 40 个字符。
        city_id: 接入时分配的城市 ID。必返，最多 8 个字符。
        med_inst_name: 医疗机构名称。必返，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必返，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。可省略。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必返。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。可省略。
        med_ins_self_fee: 医保个账支付金额，单位分。可省略。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。可省略。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。可省略。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。可省略。
        cash_add_detail: 运费等补充费用。可省略。
        cash_reduce_detail: 预交金等减免明细。可省略。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必返，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。可省略。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。可省略，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。可省略，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。可省略，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。可省略，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。可省略。
        med_ins_fail_reason: 仅医保支付失败时返回的原因。可省略，最多 2048 个字符。
    """

    mix_trade_no: str
    mix_pay_status: Literal[
        "MIX_PAY_CREATED", "MIX_PAY_SUCCESS", "MIX_PAY_REFUND", "MIX_PAY_FAIL"
    ]
    self_pay_status: Literal[
        "SELF_PAY_CREATED",
        "SELF_PAY_SUCCESS",
        "SELF_PAY_REFUND",
        "SELF_PAY_FAIL",
        "NO_SELF_PAY",
    ]
    med_ins_pay_status: Literal[
        "MED_INS_PAY_CREATED",
        "MED_INS_PAY_SUCCESS",
        "MED_INS_PAY_REFUND",
        "MED_INS_PAY_FAIL",
        "NO_MED_INS_PAY",
    ]
    paid_time: Optional[str] = None
    passthrough_response_content: Optional[str] = None
    appid: str
    mix_pay_type: Literal["CASH_ONLY", "INSURANCE_ONLY", "CASH_AND_INSURANCE"]
    order_type: Literal[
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
    openid: str
    pay_for_relatives: Optional[bool] = None
    out_trade_no: str
    serial_no: str
    pay_order_id: Optional[str] = None
    pay_auth_no: Optional[str] = None
    geo_location: Optional[str] = None
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: Optional[str] = None
    total_fee: int
    med_ins_gov_fee: Optional[int] = None
    med_ins_self_fee: Optional[int] = None
    med_ins_other_fee: Optional[int] = None
    med_ins_cash_fee: Optional[int] = None
    wechat_pay_cash_fee: Optional[int] = None
    cash_add_detail: Optional[list[MedicalCashAddInfo]] = None
    cash_reduce_detail: Optional[list[MedicalCashReduceInfo]] = None
    callback_url: str
    prepay_id: Optional[str] = None
    passthrough_request_content: Optional[str] = None
    extends: Optional[str] = None
    attach: Optional[str] = None
    channel_no: Optional[str] = None
    med_ins_test_env: Optional[bool] = None
    med_ins_fail_reason: Optional[str] = None


class PartnerMedicalOrder(Response):
    """PartnerMedicalOrder 响应字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。必返，最多 32 个字符。
        mix_pay_status: 整单状态。只收到自费支付成功通知不能确认整单成功。必返。
        self_pay_status: 微信自费部分的支付状态。必返。
        med_ins_pay_status: 医保部分的支付状态。必返。
        paid_time: 整单支付时间，RFC 3339。可省略。
        passthrough_response_content: 医保机构透传的响应数据。可省略，最多 2048 个字符。
        appid: 下单方的应用 ID。必返。
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必返。
        order_type: 医疗业务订单类型。必返。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。可省略。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必返，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必返，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。可省略，最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。可省略，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。可省略，最多 40 个字符。
        city_id: 接入时分配的城市 ID。必返，最多 8 个字符。
        med_inst_name: 医疗机构名称。必返，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必返，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。可省略。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必返。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。可省略。
        med_ins_self_fee: 医保个账支付金额，单位分。可省略。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。可省略。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。可省略。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。可省略。
        cash_add_detail: 运费等补充费用。可省略。
        cash_reduce_detail: 预交金等减免明细。可省略。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必返，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。可省略。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。可省略，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。可省略，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。可省略，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。可省略，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。可省略。
        med_ins_fail_reason: 仅医保支付失败时返回的原因。可省略，最多 2048 个字符。
        sub_mchid: 本笔医疗机构的商户号。必返。
        sub_appid: 医疗机构应用 ID。传 sub_openid 时用于调起。必返。
        openid: 用户在下单方 appid 下的标识。可省略，最多 128 个字符。
        sub_openid: 用户在医疗机构 sub_appid 下的标识。可省略，最多 128 个字符。
    """

    mix_trade_no: str
    mix_pay_status: Literal[
        "MIX_PAY_CREATED", "MIX_PAY_SUCCESS", "MIX_PAY_REFUND", "MIX_PAY_FAIL"
    ]
    self_pay_status: Literal[
        "SELF_PAY_CREATED",
        "SELF_PAY_SUCCESS",
        "SELF_PAY_REFUND",
        "SELF_PAY_FAIL",
        "NO_SELF_PAY",
    ]
    med_ins_pay_status: Literal[
        "MED_INS_PAY_CREATED",
        "MED_INS_PAY_SUCCESS",
        "MED_INS_PAY_REFUND",
        "MED_INS_PAY_FAIL",
        "NO_MED_INS_PAY",
    ]
    paid_time: Optional[str] = None
    passthrough_response_content: Optional[str] = None
    appid: str
    mix_pay_type: Literal["CASH_ONLY", "INSURANCE_ONLY", "CASH_AND_INSURANCE"]
    order_type: Literal[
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
    pay_for_relatives: Optional[bool] = None
    out_trade_no: str
    serial_no: str
    pay_order_id: Optional[str] = None
    pay_auth_no: Optional[str] = None
    geo_location: Optional[str] = None
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: Optional[str] = None
    total_fee: int
    med_ins_gov_fee: Optional[int] = None
    med_ins_self_fee: Optional[int] = None
    med_ins_other_fee: Optional[int] = None
    med_ins_cash_fee: Optional[int] = None
    wechat_pay_cash_fee: Optional[int] = None
    cash_add_detail: Optional[list[MedicalCashAddInfo]] = None
    cash_reduce_detail: Optional[list[MedicalCashReduceInfo]] = None
    callback_url: str
    prepay_id: Optional[str] = None
    passthrough_request_content: Optional[str] = None
    extends: Optional[str] = None
    attach: Optional[str] = None
    channel_no: Optional[str] = None
    med_ins_test_env: Optional[bool] = None
    med_ins_fail_reason: Optional[str] = None
    sub_mchid: str
    sub_appid: str
    openid: Optional[str] = None
    sub_openid: Optional[str] = None


for _model in (
    MedicalCashAddInfo,
    MedicalCashReduceInfo,
    MedicalOrder,
    PartnerMedicalOrder,
):
    _model.__module__ = f"{__package__}.responses"
