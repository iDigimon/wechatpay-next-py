"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class MedicalIdentity(TypedDict):
    """MedicalIdentity 请求字段.

    Attributes:
        name: 证件姓名明文，发送前由 SDK 加密。必填，最多 512 个字符。
        id_digest: 规范化证件号码的 32 位小写 MD5 摘要，发送前由 SDK 加密。必填，最多 32 个字符。
        card_type: 证件类型，须与已授权的医保电子凭证一致。必填。
    """

    name: str
    id_digest: str
    card_type: Literal[
        "ID_CARD",
        "MAINLAND_TRAVEL_PERMIT_FOR_MO",
        "MAINLAND_TRAVEL_PERMIT_FOR_TW",
        "MAINLAND_TRAVEL_PERMIT_FOR_HK",
        "FOREIGN_PERMANENT_RESIDENT",
        "FOREIGNER_PASSPORT",
        "HOUSEHOLD_REGISTRATION",
        "RESIDENCE_PERMIT_FOR_HK_MO",
        "RESIDENCE_PERMIT_FOR_TW",
    ]


class MedicalCashAdd(TypedDict):
    """MedicalCashAdd 请求字段.

    Attributes:
        cash_add_fee: 补充费用，单位分。必填。
        cash_add_type: 补充费用类别。必填。
    """

    cash_add_fee: int
    cash_add_type: Literal["DEFAULT_ADD_TYPE", "FREIGHT", "OTHER_MEDICAL_EXPENSES"]


class MedicalCashReduce(TypedDict):
    """MedicalCashReduce 请求字段.

    Attributes:
        cash_reduce_fee: 减免金额，单位分。必填。
        cash_reduce_type: 减免类别。必填。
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


class MedicalOrderCreateParams(TypedDict):
    """MedicalOrderCreateParams 请求字段.

    Attributes:
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必填。
        order_type: 医疗业务订单类型。必填。
        openid: 用户在下单方 appid 下的标识。必填，最多 128 个字符。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。选填。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必填，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。选填，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。最多 40 个字符。
        city_id: 接入时分配的城市 ID。必填，最多 8 个字符。
        med_inst_name: 医疗机构名称。必填，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必填，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。选填。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必填。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。选填。
        med_ins_self_fee: 医保个账支付金额，单位分。选填。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。选填。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。选填。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。选填。
        cash_add_detail: 运费等补充费用。选填。
        cash_reduce_detail: 预交金等减免明细。选填。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必填，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。选填。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。选填，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。选填，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。选填，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。选填，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。选填。
        payer: 实际支付人的实名信息。必填。
        relative: 仅代亲属支付时填写就医人资料。选填。
    """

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
    pay_for_relatives: NotRequired[bool]
    out_trade_no: str
    serial_no: str
    pay_order_id: NotRequired[str]
    pay_auth_no: NotRequired[str]
    geo_location: NotRequired[str]
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: NotRequired[str]
    total_fee: int
    med_ins_gov_fee: NotRequired[int]
    med_ins_self_fee: NotRequired[int]
    med_ins_other_fee: NotRequired[int]
    med_ins_cash_fee: NotRequired[int]
    wechat_pay_cash_fee: NotRequired[int]
    cash_add_detail: NotRequired[list[MedicalCashAdd]]
    cash_reduce_detail: NotRequired[list[MedicalCashReduce]]
    callback_url: str
    prepay_id: NotRequired[str]
    passthrough_request_content: NotRequired[str]
    extends: NotRequired[str]
    attach: NotRequired[str]
    channel_no: NotRequired[str]
    med_ins_test_env: NotRequired[bool]
    payer: MedicalIdentity
    relative: NotRequired[MedicalIdentity]


class PartnerMedicalOrderCreateParams(TypedDict):
    """PartnerMedicalOrderCreateParams 请求字段.

    Attributes:
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必填。
        order_type: 医疗业务订单类型。必填。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。选填。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必填，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。选填，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。最多 40 个字符。
        city_id: 接入时分配的城市 ID。必填，最多 8 个字符。
        med_inst_name: 医疗机构名称。必填，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必填，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。选填。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必填。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。选填。
        med_ins_self_fee: 医保个账支付金额，单位分。选填。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。选填。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。选填。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。选填。
        cash_add_detail: 运费等补充费用。选填。
        cash_reduce_detail: 预交金等减免明细。选填。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必填，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。选填。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。选填，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。选填，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。选填，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。选填，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。选填。
        payer: 实际支付人的实名信息。必填。
        relative: 仅代亲属支付时填写就医人资料。选填。
        sub_mchid: 本笔医疗机构的商户号。必填。
        sub_appid: 医疗机构应用 ID。传 sub_openid 时用于调起。必填。
        openid: 用户在下单方 appid 下的标识。与 sub_openid 必须且只能选一项，最多 128 个字符。
        sub_openid: 用户在医疗机构 sub_appid 下的标识。与 openid 必须且只能选一项，最多 128 个字符。
    """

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
    pay_for_relatives: NotRequired[bool]
    out_trade_no: str
    serial_no: str
    pay_order_id: NotRequired[str]
    pay_auth_no: NotRequired[str]
    geo_location: NotRequired[str]
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: NotRequired[str]
    total_fee: int
    med_ins_gov_fee: NotRequired[int]
    med_ins_self_fee: NotRequired[int]
    med_ins_other_fee: NotRequired[int]
    med_ins_cash_fee: NotRequired[int]
    wechat_pay_cash_fee: NotRequired[int]
    cash_add_detail: NotRequired[list[MedicalCashAdd]]
    cash_reduce_detail: NotRequired[list[MedicalCashReduce]]
    callback_url: str
    prepay_id: NotRequired[str]
    passthrough_request_content: NotRequired[str]
    extends: NotRequired[str]
    attach: NotRequired[str]
    channel_no: NotRequired[str]
    med_ins_test_env: NotRequired[bool]
    payer: MedicalIdentity
    relative: NotRequired[MedicalIdentity]
    sub_mchid: str
    sub_appid: str
    openid: NotRequired[str]
    sub_openid: NotRequired[str]


class MedicalOrderGetParams(TypedDict):
    """MedicalOrderGetParams 请求字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。与 out_trade_no 必须且只能选一项，最多 32 个字符。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。与 mix_trade_no 必须且只能选一项，最多 64 个字符。
    """

    mix_trade_no: NotRequired[str]
    out_trade_no: NotRequired[str]


class PartnerMedicalOrderGetParams(TypedDict):
    """PartnerMedicalOrderGetParams 请求字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。与 out_trade_no 必须且只能选一项，最多 32 个字符。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。与 mix_trade_no 必须且只能选一项，最多 64 个字符。
        sub_mchid: 本笔医疗机构的商户号。必填。
    """

    mix_trade_no: NotRequired[str]
    out_trade_no: NotRequired[str]
    sub_mchid: str


class MedicalRefundNotifyParams(TypedDict):
    """MedicalRefundNotifyParams 请求字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。必填，最多 32 个字符。
        med_refund_total_fee: 医保退款总额，等于统筹、个账、其他三项之和，单位分。必填。
        med_refund_gov_fee: 原单医保统筹退款金额，单位分。必填。
        med_refund_self_fee: 原单医保个账退款金额，单位分。必填。
        med_refund_other_fee: 原单医保其他退款金额，单位分。必填。
        refund_time: 医保侧退款成功时间，RFC 3339。必填。
        out_refund_no: 有自费退款时使用相同退款单号，否则沿用医疗机构退款单号。必填，最多 64 个字符。
    """

    mix_trade_no: str
    med_refund_total_fee: int
    med_refund_gov_fee: int
    med_refund_self_fee: int
    med_refund_other_fee: int
    refund_time: str
    out_refund_no: str


class PartnerMedicalRefundNotifyParams(TypedDict):
    """PartnerMedicalRefundNotifyParams 请求字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。必填，最多 32 个字符。
        med_refund_total_fee: 医保退款总额，等于统筹、个账、其他三项之和，单位分。必填。
        med_refund_gov_fee: 原单医保统筹退款金额，单位分。必填。
        med_refund_self_fee: 原单医保个账退款金额，单位分。必填。
        med_refund_other_fee: 原单医保其他退款金额，单位分。必填。
        refund_time: 医保侧退款成功时间，RFC 3339。必填。
        out_refund_no: 有自费退款时使用相同退款单号，否则沿用医疗机构退款单号。必填，最多 64 个字符。
        sub_mchid: 本笔医疗机构的商户号。必填。
    """

    mix_trade_no: str
    med_refund_total_fee: int
    med_refund_gov_fee: int
    med_refund_self_fee: int
    med_refund_other_fee: int
    refund_time: str
    out_refund_no: str
    sub_mchid: str


class MedicalOrderGetByMixTradeNoParams(TypedDict):
    """MedicalOrderGetByMixTradeNoParams 请求字段.

    Attributes:
        mix_trade_no: 微信医保自费混合订单号。必填，最多 32 个字符。
    """

    mix_trade_no: str


class MedicalOrderGetByOutTradeNoParams(TypedDict):
    """MedicalOrderGetByOutTradeNoParams 请求字段.

    Attributes:
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
    """

    out_trade_no: str


class PartnerMedicalOrderCreateByOpenidParams(TypedDict):
    """PartnerMedicalOrderCreateByOpenidParams 请求字段.

    Attributes:
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必填。
        order_type: 医疗业务订单类型。必填。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。选填。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必填，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。选填，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。最多 40 个字符。
        city_id: 接入时分配的城市 ID。必填，最多 8 个字符。
        med_inst_name: 医疗机构名称。必填，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必填，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。选填。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必填。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。选填。
        med_ins_self_fee: 医保个账支付金额，单位分。选填。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。选填。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。选填。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。选填。
        cash_add_detail: 运费等补充费用。选填。
        cash_reduce_detail: 预交金等减免明细。选填。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必填，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。选填。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。选填，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。选填，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。选填，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。选填，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。选填。
        payer: 实际支付人的实名信息。必填。
        relative: 仅代亲属支付时填写就医人资料。选填。
        sub_mchid: 本笔医疗机构的商户号。必填。
        sub_appid: 医疗机构应用 ID。传 sub_openid 时用于调起。必填。
        openid: 用户在下单方 appid 下的标识。必填，最多 128 个字符。
    """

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
    pay_for_relatives: NotRequired[bool]
    out_trade_no: str
    serial_no: str
    pay_order_id: NotRequired[str]
    pay_auth_no: NotRequired[str]
    geo_location: NotRequired[str]
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: NotRequired[str]
    total_fee: int
    med_ins_gov_fee: NotRequired[int]
    med_ins_self_fee: NotRequired[int]
    med_ins_other_fee: NotRequired[int]
    med_ins_cash_fee: NotRequired[int]
    wechat_pay_cash_fee: NotRequired[int]
    cash_add_detail: NotRequired[list[MedicalCashAdd]]
    cash_reduce_detail: NotRequired[list[MedicalCashReduce]]
    callback_url: str
    prepay_id: NotRequired[str]
    passthrough_request_content: NotRequired[str]
    extends: NotRequired[str]
    attach: NotRequired[str]
    channel_no: NotRequired[str]
    med_ins_test_env: NotRequired[bool]
    payer: MedicalIdentity
    relative: NotRequired[MedicalIdentity]
    sub_mchid: str
    sub_appid: str
    openid: str


class PartnerMedicalOrderCreateBySubOpenidParams(TypedDict):
    """PartnerMedicalOrderCreateBySubOpenidParams 请求字段.

    Attributes:
        mix_pay_type: 按是否向微信支付、医保局实际下单选择纯自费、纯医保或混合。必填。
        order_type: 医疗业务订单类型。必填。
        pay_for_relatives: 代亲属支付时传 true，并提供亲属身份。选填。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
        serial_no: 医疗机构订单号，须与费用明细上传的 medOrgOrd 一致。必填，最多 40 个字符。
        pay_order_id: 医保局支付单 ID，含医保时必填。最多 64 个字符。
        pay_auth_no: 同一笔医保授权的支付授权码。选填，最多 40 个字符。
        geo_location: 经度,纬度。含医保时必填。最多 40 个字符。
        city_id: 接入时分配的城市 ID。必填，最多 8 个字符。
        med_inst_name: 医疗机构名称。必填，最多 128 个字符。
        med_inst_no: 医保局分配的医疗机构编码。必填，最多 32 个字符。
        med_ins_order_create_time: 医保局下单时间，RFC 3339。选填。
        total_fee: 总费用，单位分。包括现金减免，不重复计入结算后自费项。必填。
        med_ins_gov_fee: 医保统筹支付金额，单位分。含医保时为零也需填写。选填。
        med_ins_self_fee: 医保个账支付金额，单位分。选填。
        med_ins_other_fee: 统筹、个账之外的医保支付金额，单位分。选填。
        med_ins_cash_fee: 医保结算后应自费的金额，未加收或减免，单位分。选填。
        wechat_pay_cash_fee: 实际由微信支付的自费金额，单位分。纯医保时省略。选填。
        cash_add_detail: 运费等补充费用。选填。
        cash_reduce_detail: 预交金等减免明细。选填。
        callback_url: 混合收款成功的 HTTPS 回调地址，不允许查询参数。必填，最多 256 个字符。
        prepay_id: 含自费时用同笔微信预支付会话标识，有效期两小时。选填。
        passthrough_request_content: 地方医保业务数据，不重复放入顶层医保授权字段。选填，最多 2048 个字符。
        extends: 与微信医保约定的扩展字段。选填，最多 512 个字符。
        attach: 查询与混合收款通知原样返回的附加数据。选填，最多 128 个字符。
        channel_no: 分配给医疗机构的渠道号。选填，最多 32 个字符。
        med_ins_test_env: 仅切换医保局测试环境，不改变自费支付环境。选填。
        payer: 实际支付人的实名信息。必填。
        relative: 仅代亲属支付时填写就医人资料。选填。
        sub_mchid: 本笔医疗机构的商户号。必填。
        sub_appid: 医疗机构应用 ID。传 sub_openid 时用于调起。必填。
        sub_openid: 用户在医疗机构 sub_appid 下的标识。必填，最多 128 个字符。
    """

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
    pay_for_relatives: NotRequired[bool]
    out_trade_no: str
    serial_no: str
    pay_order_id: NotRequired[str]
    pay_auth_no: NotRequired[str]
    geo_location: NotRequired[str]
    city_id: str
    med_inst_name: str
    med_inst_no: str
    med_ins_order_create_time: NotRequired[str]
    total_fee: int
    med_ins_gov_fee: NotRequired[int]
    med_ins_self_fee: NotRequired[int]
    med_ins_other_fee: NotRequired[int]
    med_ins_cash_fee: NotRequired[int]
    wechat_pay_cash_fee: NotRequired[int]
    cash_add_detail: NotRequired[list[MedicalCashAdd]]
    cash_reduce_detail: NotRequired[list[MedicalCashReduce]]
    callback_url: str
    prepay_id: NotRequired[str]
    passthrough_request_content: NotRequired[str]
    extends: NotRequired[str]
    attach: NotRequired[str]
    channel_no: NotRequired[str]
    med_ins_test_env: NotRequired[bool]
    payer: MedicalIdentity
    relative: NotRequired[MedicalIdentity]
    sub_mchid: str
    sub_appid: str
    sub_openid: str


class PartnerMedicalOrderGetByMixTradeNoParams(TypedDict):
    """PartnerMedicalOrderGetByMixTradeNoParams 请求字段.

    Attributes:
        sub_mchid: 本笔医疗机构的商户号。必填。
        mix_trade_no: 微信医保自费混合订单号。必填，最多 32 个字符。
    """

    sub_mchid: str
    mix_trade_no: str


class PartnerMedicalOrderGetByOutTradeNoParams(TypedDict):
    """PartnerMedicalOrderGetByOutTradeNoParams 请求字段.

    Attributes:
        sub_mchid: 本笔医疗机构的商户号。必填。
        out_trade_no: 下单方订单号。含自费时与基础支付下单一致，纯医保时沿用医院单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    out_trade_no: str


for _model in (
    MedicalIdentity,
    MedicalCashAdd,
    MedicalCashReduce,
    MedicalOrderCreateParams,
    PartnerMedicalOrderCreateParams,
    MedicalOrderGetParams,
    PartnerMedicalOrderGetParams,
    MedicalRefundNotifyParams,
    PartnerMedicalRefundNotifyParams,
    MedicalOrderGetByMixTradeNoParams,
    MedicalOrderGetByOutTradeNoParams,
    PartnerMedicalOrderCreateByOpenidParams,
    PartnerMedicalOrderCreateBySubOpenidParams,
    PartnerMedicalOrderGetByMixTradeNoParams,
    PartnerMedicalOrderGetByOutTradeNoParams,
):
    _model.__module__ = f"{__package__}.requests"
