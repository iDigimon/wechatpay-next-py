"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class InvoiceIssueBuyer(TypedDict):
    """InvoiceIssueBuyer 请求字段.

    Attributes:
        type: 个人及其他选 INDIVIDUAL，单位选 ORGANIZATION。必填。
        name: 购买方名称。必填，最多 256 个字符。
        taxpayer_id: 购买方纳税人识别号，单位必填。最多 32 个字符。
        address: 购买方地址。选填，最多 128 个字符。
        telephone: 抬头中的购买方电话。选填，最多 32 个字符。
        bank_name: 购买方开户银行名称。选填，最多 128 个字符。
        bank_account: 购买方银行账号。选填，最多 32 个字符。
        phone: 接收发票的手机号，传明文，由 SDK 加密。选填。
        email: 接收发票的邮箱，传明文，由 SDK 加密。选填。
        amount: 微信支付订单金额，单位为分。选填。
        out_trade_no: 微信支付商户订单号。选填，最多 32 个字符。
        fapiao_bill_type: 用户选择的增值税普通发票或专用发票。选填。
        user_apply_message: 用户提交的开票留言。选填，最多 100 个字符。
    """

    type: Literal["INDIVIDUAL", "ORGANIZATION"]
    name: str
    taxpayer_id: NotRequired[str]
    address: NotRequired[str]
    telephone: NotRequired[str]
    bank_name: NotRequired[str]
    bank_account: NotRequired[str]
    phone: NotRequired[str]
    email: NotRequired[str]
    amount: NotRequired[int]
    out_trade_no: NotRequired[str]
    fapiao_bill_type: NotRequired[Literal["COMM_FAPIAO", "VAT_FAPIAO"]]
    user_apply_message: NotRequired[str]


class InvoiceIssueTransaction(TypedDict):
    """InvoiceIssueTransaction 请求字段.

    Attributes:
        pay_channel: 原交易的支付渠道。必填。
        transaction_id: 微信支付订单号。与 out_trade_no 必须且只能选一项，最多 64 个字符。
        out_trade_no: 支付商户订单号。与 transaction_id 必须且只能选一项，最多 64 个字符。
        amount: 原交易下单金额，单位为分。必填。
    """

    pay_channel: Literal["WECHAT_PAY"]
    transaction_id: NotRequired[str]
    out_trade_no: NotRequired[str]
    amount: int


class InvoiceIssueRealEstateLeasing(TypedDict):
    """InvoiceIssueRealEstateLeasing 请求字段.

    Attributes:
        province: 不动产所在省份或直辖市，同张发票须一致。必填，最多 20 个字符。
        city: 不动产所在市，港澳台可省略。选填，最多 20 个字符。
        address: 详细地址，须含街、路、村、乡、镇、道、巷或号。必填，最多 80 个字符。
        lease_period_start: 租赁期开始时间，RFC 3339。必填。
        lease_period_end: 租赁期结束时间，RFC 3339。必填。
        cross_city_flag: 营业执照注册地址与不动产不在同一地市时填 true。必填。
        certificate_no: 产权证书或不动产权证号，有证时传明文，由 SDK 加密。选填。
        plate_no: 仅税收分类编码 3040502020200000000 时必填，最多三个车牌号。
    """

    province: str
    city: NotRequired[str]
    address: str
    lease_period_start: str
    lease_period_end: str
    cross_city_flag: bool
    certificate_no: NotRequired[str]
    plate_no: NotRequired[list[str]]


class InvoiceIssueRefinedOil(TypedDict):
    """InvoiceIssueRefinedOil 请求字段.

    Attributes:
        station: 发生交易的成品油站点。必填，最多 100 个字符。
        trade_time: 加油操作时间，RFC 3339。必填。
        gun_number: 本次交易使用的油枪号码。必填，最多 10 个字符。
    """

    station: str
    trade_time: str
    gun_number: str


class InvoiceIssuePassenger(TypedDict):
    """InvoiceIssuePassenger 请求字段.

    Attributes:
        name: 出行人姓名。必填，最多 20 个字符。
        certificate_type: 出行人证件类型。必填。
        certificate_number: 出行人证件号码，传明文，由 SDK 加密。必填。
        departure_date: 出行时间，RFC 3339。必填。
        departure_place: 出发地详细地址。必填，最多 80 个字符。
        destination: 目的地详细地址。必填，最多 80 个字符。
        transportation_type: 交通工具类型。必填。
        transportation_classes: 乘船时必填舱位等级，其他交通工具不填。
    """

    name: str
    certificate_type: Literal[
        "IDENTITY_CARD",
        "PASSPORT",
        "HONG_KONG_PERMIT",
        "MACAO_PERMIT",
        "TAIWAN_PERMIT",
        "FOREIGNER_RESIDENCE_PERMIT",
        "HONG_KONG_RESIDENT_CARD",
        "MACAO_RESIDENT_CARD",
        "TAIWAN_RESIDENT_CARD",
        "MILITARY_OFFICER_CARD",
        "ARMED_POLICE_OFFICER_CARD",
        "SOLDIER_CARD",
        "HOMECOMING_CERT",
        "TAIWAN_COMPATRIOT_CERT",
    ]
    certificate_number: str
    departure_date: str
    departure_place: str
    destination: str
    transportation_type: Literal[
        "LONG_DISTANCE_BUS",
        "PUBLIC_TRANSPORTATION",
        "CAR",
        "SHIP",
        "OTHER_TRANSPORTATION",
    ]
    transportation_classes: NotRequired[
        Literal[
            "SHIP_FIRST_CLASS_CABIN",
            "SHIP_SECOND_CLASS_CABIN",
            "SHIP_THIRD_CLASS_CABIN",
        ]
    ]


class InvoiceIssueGeneralItem(TypedDict):
    """InvoiceIssueGeneralItem 请求字段.

    Attributes:
        tax_code: 货物、劳务或服务的税收分类编码。必填，最多 32 个字符。
        goods_name: 货物、劳务或服务名称。必填，最多 128 个字符。
        specification: 规格型号，折扣行不填。选填，最多 20 个字符。
        unit: 商品或服务单位，折扣行不填。选填，最多 32 个字符。
        quantity: 数量按 10⁻⁸ 计，100000000 表示 1。普通行省略时默认为 1，折扣行不填。选填。
        total_amount: 单行含税金额，单位为分，普通行填正数，折扣行填负数。必填。
        tax_rate: 税率按万分之一计，1300 表示 13%。必填。
        discount: 折扣行须紧跟被折扣行，名称、税率、税收分类编码和优惠政策标识均须一致。必填。
        preferential_policy_code: 优惠政策标识，取值 1 至 20。选填。
    """

    tax_code: str
    goods_name: str
    specification: NotRequired[str]
    unit: NotRequired[str]
    quantity: NotRequired[int]
    total_amount: int
    tax_rate: int
    discount: bool
    preferential_policy_code: NotRequired[int]


class InvoiceIssueRealEstateLeasingItem(TypedDict):
    """InvoiceIssueRealEstateLeasingItem 请求字段.

    Attributes:
        tax_code: 货物、劳务或服务的税收分类编码。必填，最多 32 个字符。
        goods_name: 货物、劳务或服务名称。必填，最多 128 个字符。
        specification: 规格型号，折扣行不填。选填，最多 20 个字符。
        quantity: 数量按 10⁻⁸ 计，100000000 表示 1。普通行省略时默认为 1，折扣行不填。选填。
        total_amount: 单行含税金额，单位为分，普通行填正数，折扣行填负数。必填。
        tax_rate: 税率按万分之一计，1300 表示 13%。必填。
        discount: 折扣行须紧跟被折扣行，名称、税率、税收分类编码和优惠政策标识均须一致。必填。
        preferential_policy_code: 优惠政策标识，取值 1 至 20。选填。
        unit: 非折扣行须传面积单位，车位租赁限 SQUARE_METER。选填。
        real_estate_leasing_information: 不动产租赁详情。选填。
    """

    tax_code: str
    goods_name: str
    specification: NotRequired[str]
    quantity: NotRequired[int]
    total_amount: int
    tax_rate: int
    discount: bool
    preferential_policy_code: NotRequired[int]
    unit: NotRequired[
        Literal[
            "METER",
            "SQUARE_METER",
            "SQUARE_KILOMETER",
            "HECTARE",
            "SQUARE_KILOMETER_ABBREVIATION",
            "SQUARE_METER_ABBREVIATION",
            "HECTARE_ABBREVIATION",
            "MU",
        ]
    ]
    real_estate_leasing_information: NotRequired[InvoiceIssueRealEstateLeasing]


class InvoiceIssueRefinedOilItem(TypedDict):
    """InvoiceIssueRefinedOilItem 请求字段.

    Attributes:
        tax_code: 成品油税收分类编码须以 10701010 开头，部分油品须单独开具。必填，最多 32 个字符。
        goods_name: 货物、劳务或服务名称。必填，最多 128 个字符。
        specification: 规格型号，折扣行不填。选填，最多 20 个字符。
        quantity: 非折扣行须传实际交易数量，按 10⁻⁸ 计，100000000 表示 1。选填。
        total_amount: 单行含税金额，单位为分，普通行填正数，折扣行填负数。必填。
        tax_rate: 税率按万分之一计，1300 表示 13%。必填。
        discount: 折扣行须紧跟被折扣行，名称、税率、税收分类编码和优惠政策标识均须一致。必填。
        preferential_policy_code: 优惠政策标识，取值 1 至 20。选填。
        unit: 非折扣行填吨或升，燃料油限吨。选填。
        refined_oil_information: 税务机关核定为成品油经销企业时必填。
    """

    tax_code: str
    goods_name: str
    specification: NotRequired[str]
    quantity: NotRequired[int]
    total_amount: int
    tax_rate: int
    discount: bool
    preferential_policy_code: NotRequired[int]
    unit: NotRequired[Literal["TON", "LITER"]]
    refined_oil_information: NotRequired[InvoiceIssueRefinedOil]


class InvoiceIssuePassengerTransportItem(TypedDict):
    """InvoiceIssuePassengerTransportItem 请求字段.

    Attributes:
        goods_name: 货物、劳务或服务名称。必填，最多 128 个字符。
        specification: 规格型号，折扣行不填。选填，最多 20 个字符。
        quantity: 数量按 10⁻⁸ 计，100000000 表示 1。普通行省略时默认为 1，折扣行不填。选填。
        total_amount: 单行含税金额，单位为分，普通行填正数，折扣行填负数。必填。
        tax_rate: 税率按万分之一计，1300 表示 13%。必填。
        discount: 折扣行须紧跟被折扣行，名称、税率、税收分类编码和优惠政策标识均须一致。必填。
        preferential_policy_code: 优惠政策标识，取值 1 至 20。选填。
        tax_code: 旅客运输税收分类编码须以 301 开头。必填，最多 19 个字符。
        unit: 商品或服务单位，折扣行不填。选填。
        passenger_information: 出行人身份及行程。选填。
    """

    goods_name: str
    specification: NotRequired[str]
    quantity: NotRequired[int]
    total_amount: int
    tax_rate: int
    discount: bool
    preferential_policy_code: NotRequired[int]
    tax_code: str
    unit: NotRequired[str]
    passenger_information: NotRequired[InvoiceIssuePassenger]


class InvoiceIssueGeneralInformation(TypedDict):
    """InvoiceIssueGeneralInformation 请求字段.

    Attributes:
        fapiao_id: 商户内唯一的发票单号。开具失败或已冲红后，重开须换号。必填。
        total_amount: 各行含税金额之和，单位为分，不得超过交易总额。必填。
        items: 发票明细，含折扣行。必填。
        export_business_policy_code: 出口政策代码，1 退税、2 免税、3 征税。选填。
        vat_refund_levy_code: 增值税即征即退代码，取值 1 至 12。选填。
        billing_person_id: 乐企系统登记的开票人 ID。必填，最多 64 个字符。
        billing_person: 乐企系统登记的脱敏姓名，保留末字，其余字以星号代替，空格后接身份证后四位。选填，最多 64 个字符。
        fapiao_bill_type: 本次开具的增值税普通发票或专用发票。必填。
        transaction_information: 同一用户的原交易，最多 10 笔。必填。
        remark: 发票备注。选填，最多 255 个字符。
        subtract_tax_levy_code: 本行业适用的减按征税类型。选填。
    """

    fapiao_id: str
    total_amount: int
    items: list[InvoiceIssueGeneralItem]
    export_business_policy_code: NotRequired[int]
    vat_refund_levy_code: NotRequired[int]
    billing_person_id: str
    billing_person: NotRequired[str]
    fapiao_bill_type: Literal["COMM_FAPIAO", "VAT_FAPIAO"]
    transaction_information: list[InvoiceIssueTransaction]
    remark: NotRequired[str]
    subtract_tax_levy_code: NotRequired[
        Literal[
            "SELL_USED_FIXED_ASSETS",
            "OLD_GOODS_SELL",
            "PRIOR_3_PERCENT_INVOICE_CORRECTION",
            "WAIVE_1_PERCENT_REDUCED_RATE",
        ]
    ]


class InvoiceIssueGeneralParams(TypedDict):
    """InvoiceIssueGeneralParams 请求字段.

    Attributes:
        sub_mchid: 实际开票的子商户号。必填。
        fapiao_apply_id: 发票申请单号，微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        buyer_information: 用户提交或商户自行收集的发票抬头。必填。
        fapiao_information: 本次申请的数电发票信息。必填。
    """

    sub_mchid: str
    fapiao_apply_id: str
    buyer_information: InvoiceIssueBuyer
    fapiao_information: InvoiceIssueGeneralInformation


class InvoiceIssueRealEstateLeasingInformation(TypedDict):
    """InvoiceIssueRealEstateLeasingInformation 请求字段.

    Attributes:
        fapiao_id: 商户内唯一的发票单号。开具失败或已冲红后，重开须换号。必填。
        total_amount: 各行含税金额之和，单位为分，不得超过交易总额。必填。
        export_business_policy_code: 出口政策代码，1 退税、2 免税、3 征税。选填。
        vat_refund_levy_code: 增值税即征即退代码，取值 1 至 12。选填。
        billing_person_id: 乐企系统登记的开票人 ID。必填，最多 64 个字符。
        billing_person: 乐企系统登记的脱敏姓名，保留末字，其余字以星号代替，空格后接身份证后四位。选填，最多 64 个字符。
        fapiao_bill_type: 本次开具的增值税普通发票或专用发票。必填。
        transaction_information: 同一用户的原交易，最多 10 笔。必填。
        remark: 发票备注。选填，最多 255 个字符。
        items: 发票明细，含折扣行。必填。
        subtract_tax_levy_code: 本行业适用的减按征税类型。选填。
    """

    fapiao_id: str
    total_amount: int
    export_business_policy_code: NotRequired[int]
    vat_refund_levy_code: NotRequired[int]
    billing_person_id: str
    billing_person: NotRequired[str]
    fapiao_bill_type: Literal["COMM_FAPIAO", "VAT_FAPIAO"]
    transaction_information: list[InvoiceIssueTransaction]
    remark: NotRequired[str]
    items: list[InvoiceIssueRealEstateLeasingItem]
    subtract_tax_levy_code: NotRequired[
        Literal[
            "PERSONAL_HOUSE_RENTAL",
            "HOUSE_RENTAL",
            "PRIOR_3_PERCENT_INVOICE_CORRECTION",
            "WAIVE_1_PERCENT_REDUCED_RATE",
        ]
    ]


class InvoiceIssueRealEstateLeasingParams(TypedDict):
    """InvoiceIssueRealEstateLeasingParams 请求字段.

    Attributes:
        sub_mchid: 实际开票的子商户号。必填。
        fapiao_apply_id: 发票申请单号，微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        buyer_information: 用户提交或商户自行收集的发票抬头。必填。
        fapiao_information: 本次申请的数电发票信息。必填。
    """

    sub_mchid: str
    fapiao_apply_id: str
    buyer_information: InvoiceIssueBuyer
    fapiao_information: InvoiceIssueRealEstateLeasingInformation


class InvoiceIssueRefinedOilInformation(TypedDict):
    """InvoiceIssueRefinedOilInformation 请求字段.

    Attributes:
        fapiao_id: 商户内唯一的发票单号。开具失败或已冲红后，重开须换号。必填。
        total_amount: 各行含税金额之和，单位为分，不得超过交易总额。必填。
        export_business_policy_code: 出口政策代码，1 退税、2 免税、3 征税。选填。
        vat_refund_levy_code: 增值税即征即退代码，取值 1 至 12。选填。
        billing_person_id: 乐企系统登记的开票人 ID。必填，最多 64 个字符。
        billing_person: 乐企系统登记的脱敏姓名，保留末字，其余字以星号代替，空格后接身份证后四位。选填，最多 64 个字符。
        fapiao_bill_type: 本次开具的增值税普通发票或专用发票。必填。
        transaction_information: 同一用户的原交易，最多 10 笔。必填。
        remark: 发票备注。选填，最多 255 个字符。
        items: 发票明细，含折扣行。必填。
        subtract_tax_levy_code: 本行业适用的减按征税类型。选填。
    """

    fapiao_id: str
    total_amount: int
    export_business_policy_code: NotRequired[int]
    vat_refund_levy_code: NotRequired[int]
    billing_person_id: str
    billing_person: NotRequired[str]
    fapiao_bill_type: Literal["COMM_FAPIAO", "VAT_FAPIAO"]
    transaction_information: list[InvoiceIssueTransaction]
    remark: NotRequired[str]
    items: list[InvoiceIssueRefinedOilItem]
    subtract_tax_levy_code: NotRequired[
        Literal["PRIOR_3_PERCENT_INVOICE_CORRECTION", "WAIVE_1_PERCENT_REDUCED_RATE"]
    ]


class InvoiceIssueRefinedOilParams(TypedDict):
    """InvoiceIssueRefinedOilParams 请求字段.

    Attributes:
        sub_mchid: 实际开票的子商户号。必填。
        fapiao_apply_id: 发票申请单号，微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        buyer_information: 用户提交或商户自行收集的发票抬头。必填。
        fapiao_information: 本次申请的数电发票信息。必填。
    """

    sub_mchid: str
    fapiao_apply_id: str
    buyer_information: InvoiceIssueBuyer
    fapiao_information: InvoiceIssueRefinedOilInformation


class InvoiceIssuePassengerTransportInformation(TypedDict):
    """InvoiceIssuePassengerTransportInformation 请求字段.

    Attributes:
        fapiao_id: 商户内唯一的发票单号。开具失败或已冲红后，重开须换号。必填。
        total_amount: 各行含税金额之和，单位为分，不得超过交易总额。必填。
        export_business_policy_code: 出口政策代码，1 退税、2 免税、3 征税。选填。
        vat_refund_levy_code: 增值税即征即退代码，取值 1 至 12。选填。
        billing_person_id: 乐企系统登记的开票人 ID。必填，最多 64 个字符。
        billing_person: 乐企系统登记的脱敏姓名，保留末字，其余字以星号代替，空格后接身份证后四位。选填，最多 64 个字符。
        fapiao_bill_type: 本次开具的增值税普通发票或专用发票。必填。
        transaction_information: 同一用户的原交易，最多 10 笔。必填。
        remark: 发票备注。选填，最多 255 个字符。
        items: 发票明细，含折扣行。必填。
        subtract_tax_levy_code: 本行业适用的减按征税类型。选填。
    """

    fapiao_id: str
    total_amount: int
    export_business_policy_code: NotRequired[int]
    vat_refund_levy_code: NotRequired[int]
    billing_person_id: str
    billing_person: NotRequired[str]
    fapiao_bill_type: Literal["COMM_FAPIAO", "VAT_FAPIAO"]
    transaction_information: list[InvoiceIssueTransaction]
    remark: NotRequired[str]
    items: list[InvoiceIssuePassengerTransportItem]
    subtract_tax_levy_code: NotRequired[
        Literal["PRIOR_3_PERCENT_INVOICE_CORRECTION", "WAIVE_1_PERCENT_REDUCED_RATE"]
    ]


class InvoiceIssuePassengerTransportParams(TypedDict):
    """InvoiceIssuePassengerTransportParams 请求字段.

    Attributes:
        sub_mchid: 实际开票的子商户号。必填。
        fapiao_apply_id: 发票申请单号，微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        buyer_information: 用户提交或商户自行收集的发票抬头。必填。
        fapiao_information: 本次申请的数电发票信息。必填。
    """

    sub_mchid: str
    fapiao_apply_id: str
    buyer_information: InvoiceIssueBuyer
    fapiao_information: InvoiceIssuePassengerTransportInformation


class InvoiceInviteUrlParams(TypedDict):
    """InvoiceInviteUrlParams 请求字段.

    Attributes:
        operation_type: 本次申请执行的操作类型。必填。
        fapiao_mode: 邀请商户开通的电子发票模式列表。必填。
        fapiao_ability_type_list: 数电发票能力。可指定多个不同的能力。必填。
        invite_channel: 服务商标记邀请来源的渠道信息。选填，最多 128 个字符。
        operate_user: 操作人员明文。SDK 加密后编码到查询串。选填。
        invite_code: 商户开票邀请的识别码。必填，最多 64 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。选填。
        taxpayer_id: 纳税人识别号。选填，最多 20 个字符。
    """

    operation_type: Literal["AUTH_BINDING"]
    fapiao_mode: list[Literal["TENCENT_DIGITAL_TAX"]]
    fapiao_ability_type_list: list[
        Literal[
            "BASE_ABILITY",
            "REAL_ESTATE_ABILITY",
            "PASSENGER_TRANSPORT_ABILITY",
            "REFINED_OIL_ABILITY",
        ]
    ]
    invite_channel: NotRequired[str]
    operate_user: NotRequired[str]
    invite_code: str
    sub_mchid: NotRequired[str]
    taxpayer_id: NotRequired[str]


class InvoiceInvitedListParams(TypedDict):
    """InvoiceInvitedListParams 请求字段.

    Attributes:
        query_time_start: 筛选邀请记录的起始时间。必填。
        query_time_end: RFC3339 时间。查询跨度最多 7 天。必填。
        offset: 分页起始偏移量，从 0 开始。必填。
        limit: 每页最多返回的记录数。必填。
        invite_code: 商户开票邀请的识别码。选填，最多 64 个字符。
        mch_invite_status: 商户接受邀请后的开通结果。必填。
    """

    query_time_start: str
    query_time_end: str
    offset: int
    limit: int
    invite_code: NotRequired[str]
    mch_invite_status: Literal["MCH_INVITE_SUCC", "MCH_INVITE_FAILED"]


class InvoiceMerchantStatusParams(TypedDict):
    """InvoiceMerchantStatusParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
    """

    sub_mchid: str


class InvoiceCustomCell(TypedDict):
    """InvoiceCustomCell 请求字段.

    Attributes:
        words: 发票卡包自定义入口显示的文字。必填，最多 5 个字符。
        description: 发票卡券详情页自定义入口右侧的说明。必填，最多 6 个字符。
        jump_url: 点击后打开的网页地址。选填，最多 1024 个字符。
        miniprogram_user_name: 目标小程序的原始账号标识。选填，最多 32 个字符。
        miniprogram_path: 小程序内的目标页面路径。选填，最多 1024 个字符。
    """

    words: str
    description: str
    jump_url: NotRequired[str]
    miniprogram_user_name: NotRequired[str]
    miniprogram_path: NotRequired[str]


class InvoiceTemplateInformation(TypedDict):
    """InvoiceTemplateInformation 请求字段.

    Attributes:
        payee_name: 发票卡包中展示的收款方名称。选填，最多 32 个字符。
        logo_url: 卡包票面标志图片地址。选填，最多 1024 个字符。
        custom_cell: 发票卡包中的自定义入口。选填。
    """

    payee_name: NotRequired[str]
    logo_url: NotRequired[str]
    custom_cell: NotRequired[InvoiceCustomCell]


class InvoiceTemplateCreateParams(TypedDict):
    """InvoiceTemplateCreateParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        card_appid: 发票卡包关联应用的 AppID。必填。
        card_template_information: 发票卡包模板的展示与入口设置。必填。
    """

    sub_mchid: str
    card_appid: str
    card_template_information: InvoiceTemplateInformation


class InvoiceConfigureParams(TypedDict):
    """InvoiceConfigureParams 请求字段.

    Attributes:
        callback_url: 平台推送业务结果通知的回调地址。选填，最多 256 个字符。
        sub_mch_code: 开发配置接口使用的子商户号。必填。
        show_fapiao_cell: 是否向用户展示开票入口。选填。
        support_vat_fapiao: 是否支持开具增值税专用发票。选填。
    """

    callback_url: NotRequired[str]
    sub_mch_code: str
    show_fapiao_cell: NotRequired[bool]
    support_vat_fapiao: NotRequired[bool]


class InvoiceTitleUrlParams(TypedDict):
    """InvoiceTitleUrlParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        fapiao_apply_id: 子商户下唯一。仅允许半角字母、数字和 - _ | *。必填。
        source: 用户填写抬头的入口类型，如网页或小程序。必填。
        appid: 用户申请开票时所在应用的 AppID。必填。
        openid: 填写抬头的用户在商户应用下的 OpenID。必填，最多 32 个字符。
        total_amount: 总金额上限，单位为分。必填。
        seller_name: 开具发票的销售方名称。选填，最多 32 个字符。
        show_phone_cell: 是否展示手机号码输入项。选填。
        must_input_phone: 是否要求用户填写手机号码。选填。
        show_email_cell: 是否展示电子邮箱输入项。选填。
        must_input_email: 是否要求用户填写电子邮箱。选填。
    """

    sub_mchid: str
    fapiao_apply_id: str
    source: Literal["WEB", "MINIPROGRAM"]
    appid: str
    openid: str
    total_amount: int
    seller_name: NotRequired[str]
    show_phone_cell: NotRequired[bool]
    must_input_phone: NotRequired[bool]
    show_email_cell: NotRequired[bool]
    must_input_email: NotRequired[bool]


class InvoiceTitleGetParams(TypedDict):
    """InvoiceTitleGetParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        scene: 开票业务是否关联微信支付交易。必填。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
    """

    sub_mchid: str
    scene: Literal["WITH_WECHATPAY", "WITHOUT_WECHATPAY"]
    fapiao_apply_id: str


class InvoiceReverseItem(TypedDict):
    """InvoiceReverseItem 请求字段.

    Attributes:
        fapiao_id: 商户发票单号，唯一标识一张发票。必填，最多 32 个字符。
        fapiao_number: 发票票面号码，与发票代码分别记录。必填，最多 20 个字符。
    """

    fapiao_id: str
    fapiao_number: str


class InvoiceReverseParams(TypedDict):
    """InvoiceReverseParams 请求字段.

    Attributes:
        fapiao_apply_id: 发票申请单号。微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        reverse_reason: 数电发票使用 ISSUE_ERROR、SALES_RETURN、SERVICE_SUSPENTION 或 SALES_DISCOUNT。非数电填写原因。必填，最多 200 个字符。
        fapiao_information: 需要冲红的发票。保留原申请单号、发票单号和发票号码。选填。
    """

    fapiao_apply_id: str
    sub_mchid: str
    reverse_reason: str
    fapiao_information: NotRequired[list[InvoiceReverseItem]]


class InvoiceApplicationGetParams(TypedDict):
    """InvoiceApplicationGetParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        fapiao_id: 商户发票单号，唯一标识一张发票。选填，最多 32 个字符。
    """

    sub_mchid: str
    fapiao_apply_id: str
    fapiao_id: NotRequired[str]


class InvoiceFilesGetParams(TypedDict):
    """InvoiceFilesGetParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        fapiao_apply_id: 发票申请单号。微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        fapiao_id: 商户发票单号，唯一标识一张发票。选填，最多 32 个字符。
    """

    sub_mchid: str
    fapiao_apply_id: str
    fapiao_id: NotRequired[str]


class InvoiceFileUploadParams(TypedDict):
    """InvoiceFileUploadParams 请求字段.

    Attributes:
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        filename: 上传的发票文件名，含扩展名。必填，最多 256 个字符。
        file: PDF 原始字节，不超过 2 MiB。SDK 计算 SM3。必填。
    """

    sub_mchid: str
    filename: str
    file: bytes


class InvoiceInsertSeller(TypedDict):
    """InvoiceInsertSeller 请求字段.

    Attributes:
        name: 销售方开票名称。必填，最多 256 个字符。
        taxpayer_id: 纳税人识别号。必填，最多 32 个字符。
        address: 登记地址或营业地址。选填，最多 128 个字符。
        telephone: 发票抬头或购销方的联系电话。选填，最多 32 个字符。
        bank_name: 银行或开户支行名称。选填，最多 128 个字符。
        bank_account: 票面开户行的银行账号。选填，最多 32 个字符。
    """

    name: str
    taxpayer_id: str
    address: NotRequired[str]
    telephone: NotRequired[str]
    bank_name: NotRequired[str]
    bank_account: NotRequired[str]


class InvoiceInsertExtra(TypedDict):
    """InvoiceInsertExtra 请求字段.

    Attributes:
        drawer: 开票人姓名。必填，最多 20 个字符。
    """

    drawer: str


class InvoiceInsertItem(TypedDict):
    """InvoiceInsertItem 请求字段.

    Attributes:
        tax_code: 商品或服务的税收分类编码。必填，最多 32 个字符。
        goods_name: 商品或服务名称。必填，最多 128 个字符。
        specification: 发票明细中的商品规格型号。选填，最多 20 个字符。
        unit: 发票明细的计量单位。选填，最多 32 个字符。
        quantity: 数量，单位为 10⁻⁸。必填。
        unit_price: 单价，单位为 10⁻⁶ 分。必填。
        amount: 不含税金额，单位为分。必填。
        tax_amount: 税额，单位为分。必填。
        total_amount: 含税金额，单位为分，折扣行为负数。必填。
        tax_rate: 税率，单位为万分之一。必填。
        tax_prefer_mark: 该明细行适用的税收优惠政策标记。选填。
        discount: 该明细行是否属于折扣行。必填。
    """

    tax_code: str
    goods_name: str
    specification: NotRequired[str]
    unit: NotRequired[str]
    quantity: int
    unit_price: int
    amount: int
    tax_amount: int
    total_amount: int
    tax_rate: int
    tax_prefer_mark: NotRequired[
        Literal[
            "NO_FAVORABLE",
            "OUTSIDE_VAT",
            "VAT_EXEMPT",
            "NORMAL_ZERO_RATED",
            "EXPORT_ZERO_RATED",
        ]
    ]
    discount: bool


class InvoiceInsertCard(TypedDict):
    """InvoiceInsertCard 请求字段.

    Attributes:
        fapiao_media_id: 上传发票文件后获得的媒体标识。必填，最多 128 个字符。
        fapiao_number: 发票票面号码，与发票代码分别记录。必填，最多 20 个字符。
        fapiao_code: 发票票面代码。选填，最多 12 个字符。
        fapiao_time: 发票开具时间。必填。
        check_code: 用于查验发票的校验码。选填，最多 20 个字符。
        password: 票面密码区内容，勿记录到日志。选填，最多 1024 个字符。
        total_amount: 价税合计，单位为分。必填。
        tax_amount: 税额，单位为分。必填。
        amount: 不含税金额，单位为分。必填。
        seller_information: 发票销售方的开票资料。必填。
        extra_information: 开票人等票面补充信息。必填。
        items: 发票上的商品、服务及折扣明细行。选填。
        remark: 发票票面备注。选填，最多 200 个字符。
    """

    fapiao_media_id: str
    fapiao_number: str
    fapiao_code: NotRequired[str]
    fapiao_time: str
    check_code: NotRequired[str]
    password: NotRequired[str]
    total_amount: int
    tax_amount: int
    amount: int
    seller_information: InvoiceInsertSeller
    extra_information: InvoiceInsertExtra
    items: NotRequired[list[InvoiceInsertItem]]
    remark: NotRequired[str]


class InvoiceInsertParams(TypedDict):
    """InvoiceInsertParams 请求字段.

    Attributes:
        fapiao_apply_id: 发票申请单号。微信支付账单开票时使用微信支付交易单号。必填，最多 32 个字符。
        sub_mchid: 特约商户号，核对交易时应与下单时的子商户号一致。必填。
        scene: 开票业务是否关联微信支付交易。必填。
        buyer_information: 购买方的开票资料。必填。
        fapiao_card_information: 一次插入一至五张。非数电发票须同时提供代码、校验码和密码。必填。
    """

    fapiao_apply_id: str
    sub_mchid: str
    scene: Literal["WITH_WECHATPAY", "WITHOUT_WECHATPAY"]
    buyer_information: InvoiceIssueBuyer
    fapiao_card_information: list[InvoiceInsertCard]


for _model in (
    InvoiceIssueBuyer,
    InvoiceIssueTransaction,
    InvoiceIssueRealEstateLeasing,
    InvoiceIssueRefinedOil,
    InvoiceIssuePassenger,
    InvoiceIssueGeneralItem,
    InvoiceIssueRealEstateLeasingItem,
    InvoiceIssueRefinedOilItem,
    InvoiceIssuePassengerTransportItem,
    InvoiceIssueGeneralInformation,
    InvoiceIssueGeneralParams,
    InvoiceIssueRealEstateLeasingInformation,
    InvoiceIssueRealEstateLeasingParams,
    InvoiceIssueRefinedOilInformation,
    InvoiceIssueRefinedOilParams,
    InvoiceIssuePassengerTransportInformation,
    InvoiceIssuePassengerTransportParams,
    InvoiceInviteUrlParams,
    InvoiceInvitedListParams,
    InvoiceMerchantStatusParams,
    InvoiceCustomCell,
    InvoiceTemplateInformation,
    InvoiceTemplateCreateParams,
    InvoiceConfigureParams,
    InvoiceTitleUrlParams,
    InvoiceTitleGetParams,
    InvoiceReverseItem,
    InvoiceReverseParams,
    InvoiceApplicationGetParams,
    InvoiceFilesGetParams,
    InvoiceFileUploadParams,
    InvoiceInsertSeller,
    InvoiceInsertExtra,
    InvoiceInsertItem,
    InvoiceInsertCard,
    InvoiceInsertParams,
):
    _model.__module__ = f"{__package__}.requests"
