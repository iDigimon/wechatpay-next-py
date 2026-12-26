"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal

from typing_extensions import NotRequired, TypedDict


class BrandApplicationAdmin(TypedDict):
    """BrandApplicationAdmin 请求字段.

    Attributes:
        admin_name: 品牌管理员姓名，2 至 50 个字符。请传明文，SDK 自动加密。必填，最多 50 个字符。
        id_doc_type: 管理员证件类型，暂不支持护照及外国人居住证。必填。
        id_card_number: 与管理员证件类型匹配的号码明文，SDK 自动加密。必填，最多 18 个字符。
    """

    admin_name: str
    id_doc_type: Literal[
        "IDENTIFICATION_TYPE_MAINLAND_ID_CARD",
        "IDENTIFICATION_TYPE_HONGKONG",
        "IDENTIFICATION_TYPE_MACAO",
        "IDENTIFICATION_TYPE_TAIWAN",
        "IDENTIFICATION_TYPE_HONGKONG_MACAO_RESIDENT",
        "IDENTIFICATION_TYPE_TAIWAN_RESIDENT",
    ]
    id_card_number: str


class BrandApplicationSubject(TypedDict):
    """BrandApplicationSubject 请求字段.

    Attributes:
        subject_type: 仅支持企业或个体工商户。必填。
        subject_name: 营业执照上的主体全称。必填，最多 50 个字符。
        unified_social_credit_code: 18 位大写英文字母和数字。必填，最多 18 个字符。
    """

    subject_type: Literal["SUBJECT_TYPE_ENTERPRISE", "SUBJECT_TYPE_INDIVIDUAL"]
    subject_name: str
    unified_social_credit_code: str


class BrandApplicationBasics(TypedDict):
    """BrandApplicationBasics 请求字段.

    Attributes:
        brand_name: 品牌名称，最多 30 个字符。必填。
        brand_logo: 上传品牌图片得到的 MediaID。正方形 PNG 或 JPG，边长 200 至 300 像素，最大 2 MiB。必填。
    """

    brand_name: str
    brand_logo: str


class BrandApplicationCertificate(TypedDict):
    """BrandApplicationCertificate 请求字段.

    Attributes:
        certificate: 存量服务商可传单张商标注册证 MediaID。与 certificate_list 必须且只能选一项。
        name: 商标注册名称。必填，最多 50 个字符。
        number: 商标注册号，数字或英文字母。必填，最多 50 个字符。
        valid_begin_time: 存量服务商可传起始日期，格式 YYYY-MM-DD。选填，最多 10 个字符。
        valid_end_time: 商标有效期截止日期，须晚于申请日。必填，最多 10 个字符。
        international_class: 商标国际分类，1 至 45 的数字字符串。必填，最多 5 个字符。
        holder: 注册人，与申请主体不同须上传授权书。必填，最多 128 个字符。
        license: 存量服务商可传单张授权书 MediaID，不可与 license_list 同传。选填。
        authorization_begin_time: 存量服务商可传授权起始日期，格式 YYYY-MM-DD。选填，最多 10 个字符。
        authorization_end_time: 授权截止日期，须晚于申请日且不晚于商标有效期截止日期。选填，最多 10 个字符。
        certificate_list: 1 至 5 张商标注册证 MediaID，新接入请使用此字段。与 certificate 必须且只能选一项。
        license_list: 1 至 5 张授权书 MediaID，须同时提供授权截止日期。选填。
    """

    certificate: NotRequired[str]
    name: str
    number: str
    valid_begin_time: NotRequired[str]
    valid_end_time: str
    international_class: str
    holder: str
    license: NotRequired[str]
    authorization_begin_time: NotRequired[str]
    authorization_end_time: NotRequired[str]
    certificate_list: NotRequired[list[str]]
    license_list: NotRequired[list[str]]


class BrandApplicationTrademark(TypedDict):
    """BrandApplicationTrademark 请求字段.

    Attributes:
        trademark_exists: 有商标时须提供注册证，无商标时禁止提交注册证。必填。
        trademark_registration_certificate: 商标注册证及相关证明。选填。
        logo_trademark_registration_certificate: 仅在有商标且标识已注册时提供。选填。
        no_trademark_addition_prove: 旧版单张证明，自 2026 年 11 月 1 日起无需传递，平台不保存。选填。
        no_trademark_addition_prove_list: 旧版多张证明，自 2026 年 11 月 1 日起无需传递，平台不保存。选填。
    """

    trademark_exists: Literal["TRADEMARK_EXISTS", "TRADEMARK_NONE"]
    trademark_registration_certificate: NotRequired[BrandApplicationCertificate]
    logo_trademark_registration_certificate: NotRequired[BrandApplicationCertificate]
    no_trademark_addition_prove: NotRequired[str]
    no_trademark_addition_prove_list: NotRequired[list[str]]


class BrandApplicationCreateParams(TypedDict):
    """BrandApplicationCreateParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
        admin_info: 未复用有收单关系的子商户时必填。
        subject_info: 未复用有收单关系的子商户时必填。
        brand_basic_info: 申请入驻的品牌基本信息。必填。
        trademark: 品牌商标及注册信息。必填。
        sub_mchid: 有收单关系的企业或个体工商户，复用其超管及主体资料。若另填资料须与该商户一致。选填。
    """

    business_code: str
    admin_info: NotRequired[BrandApplicationAdmin]
    subject_info: NotRequired[BrandApplicationSubject]
    brand_basic_info: BrandApplicationBasics
    trademark: BrandApplicationTrademark
    sub_mchid: NotRequired[str]


class BrandApplicationGetParams(TypedDict):
    """BrandApplicationGetParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。与 applyment_id 必须且只能选一项，最多 128 个字符。
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。与 business_code 必须且只能选一项，最多 16 个字符。
    """

    business_code: NotRequired[str]
    applyment_id: NotRequired[str]


class BrandApplicationCancelParams(TypedDict):
    """BrandApplicationCancelParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。与 applyment_id 必须且只能选一项，最多 128 个字符。
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。与 business_code 必须且只能选一项，最多 16 个字符。
    """

    business_code: NotRequired[str]
    applyment_id: NotRequired[str]


class BrandCardMiniProgram(TypedDict):
    """BrandCardMiniProgram 请求字段.

    Attributes:
        appid: 目标小程序的 AppID。必填，最多 50 个字符。
        default_jump_path: 名片头部点击路径，默认跳至小程序首页。选填，最多 512 个字符。
        button_text: 头部小程序按钮文案。选填，最多 10 个字符。
    """

    appid: str
    default_jump_path: NotRequired[str]
    button_text: NotRequired[str]


class BrandCardCustomerService(TypedDict):
    """BrandCardCustomerService 请求字段.

    Attributes:
        customer_service_type: 根据客服类型选择电话、客服链接或已认证的小程序。必填。
        customer_service_phone: 电话客服必填。最多 20 个字符。
        customer_service_path: 企业微信客服或自建客服必填。最多 1024 个字符。
        appid: 微信小程序客服和自建小程序客服需提供小程序 AppID。选填，最多 50 个字符。
    """

    customer_service_type: Literal[
        "MINI_PROGRAM", "WECOM", "CUSTOMIZE_WEB", "CUSTOMIZE_MP", "SERVICE_PHONE"
    ]
    customer_service_phone: NotRequired[str]
    customer_service_path: NotRequired[str]
    appid: NotRequired[str]


class BrandCardService(TypedDict):
    """BrandCardService 请求字段.

    Attributes:
        service_classify_name: 最多三类，每类最多五项。必填，最多 6 个字符。
        service_name: 商家名片中展示的服务名称。必填，最多 8 个字符。
        service_jump_type: 跳转小程序或 HTTPS 网页。必填。
        service_jump_path: 小程序内路径或 HTTPS 地址。必填，最多 1024 个字符。
        appid: 跳转小程序所需的已认证 AppID。选填，最多 50 个字符。
    """

    service_classify_name: str
    service_name: str
    service_jump_type: Literal["JUMP_MINI_PROGRAM", "JUMP_WEB_PAGE"]
    service_jump_path: str
    appid: NotRequired[str]


class BrandCardCreateParams(TypedDict):
    """BrandCardCreateParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        brand_mini_program_info: 商家名片关联的品牌小程序。选填。
        brand_customer_service: 商家名片中的客服联系方式。必填。
        service_list: 全量覆盖，服务列表留空或按展示顺序提供 2 至 15 项服务。选填。
    """

    business_code: str
    brand_id: str
    brand_mini_program_info: NotRequired[BrandCardMiniProgram]
    brand_customer_service: BrandCardCustomerService
    service_list: NotRequired[list[BrandCardService]]


class BrandCardLookupParams(TypedDict):
    """BrandCardLookupParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。与 applyment_id 必须且只能选一项，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。与 business_code 必须且只能选一项，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
    """

    business_code: NotRequired[str]
    applyment_id: NotRequired[str]
    brand_id: str


class BrandCardPublishParams(TypedDict):
    """BrandCardPublishParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。与 applyment_id 必须且只能选一项，最多 128 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。与 business_code 必须且只能选一项，最多 25 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        publish_type: 审核通过后立即发布或按预约时间发布。必填。
        scheduled_publish_time: 定时发布必填，须在当前时间 1 小时后、90 天内，采用 RFC 3339。
    """

    business_code: NotRequired[str]
    applyment_id: NotRequired[str]
    brand_id: str
    publish_type: Literal["IMMEDIATE_PUBLISH", "SCHEDULED_PUBLISH"]
    scheduled_publish_time: NotRequired[str]


class BrandCardLinkCreateParams(TypedDict):
    """BrandCardLinkCreateParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        payment_scene: 小程序和 APP 需填写 appid，支付分需填写服务 ID，付款码需填写商户号。必填。
        appid: 小程序或 APP 的下单 AppID。选填，最多 50 个字符。
        card_link_mchid: 付款码或共用收银小程序必填的普通商户号或特约商户号。
        service_id: 支付分服务 ID，32 位数字。选填，最多 32 个字符。
    """

    business_code: str
    brand_id: str
    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid: NotRequired[str]
    card_link_mchid: NotRequired[str]
    service_id: NotRequired[str]


class BrandCardLinkUnbindParams(TypedDict):
    """BrandCardLinkUnbindParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        payment_scene: 小程序和 APP 需填写 appid，支付分需填写服务 ID，付款码需填写商户号。必填。
        appid: 小程序或 APP 的下单 AppID。选填，最多 50 个字符。
        card_link_mchid: 付款码或共用收银小程序必填的普通商户号或特约商户号。
        service_id: 支付分服务 ID，32 位数字。选填，最多 32 个字符。
    """

    brand_id: str
    payment_scene: Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    appid: NotRequired[str]
    card_link_mchid: NotRequired[str]
    service_id: NotRequired[str]


class BrandCardLinkGetParams(TypedDict):
    """BrandCardLinkGetParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
    """

    business_code: str
    brand_id: str


class BrandCardLinkListParams(TypedDict):
    """BrandCardLinkListParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        payment_scene: 省略则查询全部交易场景。选填。
        page_index: 页码，从 1 开始。选填。
        page_size: 每页最多 50 条，默认 20。选填。
    """

    brand_id: str
    payment_scene: NotRequired[
        Literal["MINI_PROGRAM", "APP", "PAYMENT_SCORE", "PAYMENT_CODE"]
    ]
    page_index: NotRequired[int]
    page_size: NotRequired[int]


class BrandStoreBasics(TypedDict):
    """BrandStoreBasics 请求字段.

    Attributes:
        store_reference_id: 商家内部唯一的门店编号，修改此字段免审。选填，最多 32 个字符。
        branch_name: 纯分店名称，不含品牌、括号或破折号。选填，最多 50 个字符。
    """

    store_reference_id: NotRequired[str]
    branch_name: NotRequired[str]


class BrandStoreAddress(TypedDict):
    """BrandStoreAddress 请求字段.

    Attributes:
        address_code: 门店省市区编码，仅限数字。必填，最多 20 个字符。
        address_detail: 详细至门牌号，不重复省市区。必填，最多 200 个字符。
        address_complements: 周围地标等辅助描述。选填，最多 50 个字符。
        longitude: 经度字符串，范围 -180 至 180。选填，最多 32 个字符。
        latitude: 纬度字符串，范围 -90 至 90。选填，最多 32 个字符。
    """

    address_code: str
    address_detail: str
    address_complements: NotRequired[str]
    longitude: NotRequired[str]
    latitude: NotRequired[str]


class BrandStoreBusiness(TypedDict):
    """BrandStoreBusiness 请求字段.

    Attributes:
        service_phone: 最多两个号码，用英文竖线分隔。选填，最多 32 个字符。
        business_hours: 最多七段，按周一至周五 09:00-20:00 格式，用英文竖线分隔。跨日结束时间前加次日。选填，最多 256 个字符。
    """

    service_phone: NotRequired[str]
    business_hours: NotRequired[str]


class BrandStoreCreateParams(TypedDict):
    """BrandStoreCreateParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填。
        store_basics: 门店名称等基本信息。选填。
        store_address: 门店地址和经纬度。必填。
        store_business: 门店营业时间及服务信息。选填。
    """

    brand_id: str
    store_basics: NotRequired[BrandStoreBasics]
    store_address: BrandStoreAddress
    store_business: NotRequired[BrandStoreBusiness]


class BrandStoreUpdateParams(TypedDict):
    """BrandStoreUpdateParams 请求字段.

    Attributes:
        store_id: 微信支付分配的品牌门店 ID。必填。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填。
        store_basics: 门店名称等基本信息。选填。
        store_address: 修改地址需同时提交省市区编码和详细地址。选填。
        store_business: 门店营业时间及服务信息。选填。
    """

    store_id: str
    brand_id: str
    store_basics: NotRequired[BrandStoreBasics]
    store_address: NotRequired[BrandStoreAddress]
    store_business: NotRequired[BrandStoreBusiness]


class BrandStoreParams(TypedDict):
    """BrandStoreParams 请求字段.

    Attributes:
        store_id: 微信支付分配的品牌门店 ID。必填。
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填。
    """

    store_id: str
    brand_id: str


class BrandStoreListParams(TypedDict):
    """BrandStoreListParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填。
        store_state: 不填则查询全部门店。选填。
        offset: 查询起始条目，从 0 开始。选填。
        limit: 每页 1 至 200 条，默认 20。选填。
    """

    brand_id: str
    store_state: NotRequired[Literal["OPEN", "CREATING", "CLOSED"]]
    offset: NotRequired[int]
    limit: NotRequired[int]


class BrandSharingAllocation(TypedDict):
    """BrandSharingAllocation 请求字段.

    Attributes:
        type: 接收方身份，须与账号类型一致。必填。
        account: 商户号、服务商 AppID 下的 OpenID 或品牌主 AppID 下的 OpenID。必填，最多 64 个字符。
        amount: 分给该接收方的金额，单位为分。分账总额不得超过原订单可分金额及分账比例上限。必填。
        description: 分给该接收方的款项用途说明。必填，最多 80 个字符。
        name: 传明文，SDK 使用平台公钥加密。商户号接收方必填全称，个人姓名可选。最多 10240 个字符。
    """

    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    account: str
    amount: int
    description: str
    name: NotRequired[str]


class BrandSharingCreateParams(TypedDict):
    """BrandSharingCreateParams 请求字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必填。
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        transaction_id: 微信支付订单号，最多 32 个字符。必填。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必填。
        sub_appid: 品牌主的应用 ID。PERSONAL_SUB_OPENID 必填。
        receivers: 分账接收方列表，最多 50 名。逐项核对账号、金额和处理结果。必填。
        finish: 为 true 时解冻剩余资金，之后不能再次分账。必填。
    """

    brand_mchid: str
    sub_mchid: str
    transaction_id: str
    out_order_no: str
    sub_appid: NotRequired[str]
    receivers: list[BrandSharingAllocation]
    finish: bool


class BrandSharingGetParams(TypedDict):
    """BrandSharingGetParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        transaction_id: 微信支付订单号，最多 32 个字符。必填。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必填。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str


class BrandSharingUnfreezeParams(TypedDict):
    """BrandSharingUnfreezeParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        transaction_id: 微信支付订单号，最多 32 个字符。必填。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必填。
        description: 解冻订单剩余待分资金的原因。必填，最多 80 个字符。
    """

    sub_mchid: str
    transaction_id: str
    out_order_no: str
    description: str


class BrandSharingRatioParams(TypedDict):
    """BrandSharingRatioParams 请求字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必填。
    """

    brand_mchid: str


class BrandSharingRemainingParams(TypedDict):
    """BrandSharingRemainingParams 请求字段.

    Attributes:
        transaction_id: 微信支付订单号，最多 32 个字符。必填。
    """

    transaction_id: str


class BrandSharingReturnCreateParams(TypedDict):
    """BrandSharingReturnCreateParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        order_id: 微信分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。与 order_id 必须且只能选一项。
        return_mchid: 已成功分得资金且开通回退的商户号接收方。必填。
        amount: 金额为正整数，单位分。回退不得超过该接收方已分得的可回退金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
    """

    sub_mchid: str
    out_return_no: str
    order_id: NotRequired[str]
    out_order_no: NotRequired[str]
    return_mchid: str
    amount: int
    description: str


class BrandSharingReturnGetParams(TypedDict):
    """BrandSharingReturnGetParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        order_id: 微信分账单号。与 out_order_no 必须且只能选一项，最多 64 个字符。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。与 order_id 必须且只能选一项。
    """

    sub_mchid: str
    out_return_no: str
    order_id: NotRequired[str]
    out_order_no: NotRequired[str]


class BrandSharingReceiverDeleteParams(TypedDict):
    """BrandSharingReceiverDeleteParams 请求字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必填。
        sub_appid: 品牌主的应用 ID。PERSONAL_SUB_OPENID 必填。
        type: 接收方身份，须与账号类型一致。必填。
        account: 商户号、服务商 AppID 下的 OpenID 或品牌主 AppID 下的 OpenID。必填，最多 64 个字符。
    """

    brand_mchid: str
    sub_appid: NotRequired[str]
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    account: str


class BrandSharingReceiverAddParams(TypedDict):
    """BrandSharingReceiverAddParams 请求字段.

    Attributes:
        brand_mchid: 品牌主商户号。与品牌 ID、服务商商户号分别核对。必填。
        sub_appid: 品牌主的应用 ID。PERSONAL_SUB_OPENID 必填。
        type: 接收方身份，须与账号类型一致。必填。
        account: 商户号、服务商 AppID 下的 OpenID 或品牌主 AppID 下的 OpenID。必填，最多 64 个字符。
        name: 传明文，SDK 使用平台公钥加密。商户号接收方必填全称，个人姓名可选。最多 256 个字符。
        relation_type: 接收方与品牌主的关系。必填。
    """

    brand_mchid: str
    sub_appid: NotRequired[str]
    type: Literal["MERCHANT_ID", "PERSONAL_OPENID", "PERSONAL_SUB_OPENID"]
    account: str
    name: NotRequired[str]
    relation_type: Literal[
        "SUPPLIER", "DISTRIBUTOR", "SERVICE_PROVIDER", "PLATFORM", "STAFF", "OTHERS"
    ]


class BrandMemberValidity(TypedDict):
    """BrandMemberValidity 请求字段.

    Attributes:
        type: 固定起止时间、领取后自然天数或永久有效。必填。
        available_begin_time: 绝对有效期的开始时间，使用 RFC 3339。选填。
        available_end_time: 绝对有效期的结束时间，使用 RFC 3339。选填。
        available_day_after_receive: 相对有效期的自然天数，1 至 10958。选填。
    """

    type: Literal["FIX_TIME_RANGE", "FIX_TERM", "PERMANENT"]
    available_begin_time: NotRequired[str]
    available_end_time: NotRequired[str]
    available_day_after_receive: NotRequired[int]


class BrandMemberJump(TypedDict):
    """BrandMemberJump 请求字段.

    Attributes:
        jump_appid: 已与品牌绑定的小程序 AppID。必填。
        jump_path: 小程序页面路径。必填，最多 128 个字符。
    """

    jump_appid: str
    jump_path: str


class BrandMemberPurchaseJump(TypedDict):
    """BrandMemberPurchaseJump 请求字段.

    Attributes:
        price: 付费会员价格，单位为分。必填。
        jump_appid: 已与品牌绑定的小程序 AppID。必填。
        jump_path: 小程序页面路径。必填，最多 128 个字符。
    """

    price: int
    jump_appid: str
    jump_path: str


class BrandMemberCustomField(TypedDict):
    """BrandMemberCustomField 请求字段.

    Attributes:
        type: 会员信息自定义项的选择方式，区分单选和多选。必填。
        name: 会员资料自定义字段名称。必填，最多 32 个字符。
        values: 可选值 1 至 10 项，每项最多 8 个字符。必填。
    """

    type: Literal["CHECK_BOX", "RADIO"]
    name: str
    values: list[str]


class BrandMemberForm(TypedDict):
    """BrandMemberForm 请求字段.

    Attributes:
        common_field_list: 平台通用开卡字段，不得重复。选填。
        custom_field_list: 商家自定义开卡项，最多一项。选填。
    """

    common_field_list: NotRequired[
        list[
            Literal[
                "USER_FORM_FLAG_SEX",
                "USER_FORM_FLAG_NAME",
                "USER_FORM_FLAG_BIRTHDAY",
                "USER_FORM_FLAG_ADDRESS",
                "USER_FORM_FLAG_EMAIL",
                "USER_FORM_FLAG_CITY",
            ]
        ]
    ]
    custom_field_list: NotRequired[list[BrandMemberCustomField]]


class BrandMemberCardCreateParams(TypedDict):
    """BrandMemberCardCreateParams 请求字段.

    Attributes:
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必填，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        appid: 与品牌绑定、用于获取会员 OpenID 的应用。必填。
        card_type: 当前仅支持创建普通会员卡 NORMAL。必填。
        card_title: 卡名称，最多 10 个字符。必填。
        code_mode: 系统分配或商家分配会员卡号。选填。
        code_type: 会员码展示方式，跳转小程序需提供跳转信息。选填。
        member_information: 点击卡面时跳转的会员中心。必填。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。选填，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。选填，最多 256 个字符。
        code_jump_information: 从会员码跳转到小程序。选填。
        benefits: 用户主动入会时必需的会员权益说明。选填，最多 32 个字符。
        notify_url: 由商家接收开卡等事件的 HTTPS 回调地址。选填，最多 256 个字符。
        need_pinned: 是否置顶展示。选填。
        need_display_level: 是否在卡面展示等级。选填。
        init_level: 展示等级时的会员初始等级。选填，最多 10 个字符。
        service_phone: 卡详情页展示的服务电话。选填，最多 32 个字符。
        legal_agreement: 主动入会时展示的纯文本协议，最多 20480 个字符。选填。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。选填。
        points_information: 启用积分功能时的小程序跳转信息。选填。
        user_information: 用户开卡时可填写的表单项。选填。
        support_user_active_join: 默认允许主动入会，需同时提供会员权益、通知地址和协议。仅用于导入时可显式设为 false。选填。
        purchase_membership: 是否为付费会员的独立标记。选填。
    """

    out_request_no: str
    brand_id: str
    appid: str
    card_type: Literal["NORMAL"]
    card_title: str
    code_mode: NotRequired[Literal["SYSTEM_ALLOCATE", "MERCHANT_ALLOCATE"]]
    code_type: NotRequired[
        Literal[
            "NONE_CODE",
            "BAR_CODE",
            "QR_CODE",
            "BAR_CODE_AND_QR_CODE",
            "JUMP_MINI_PROGRAM",
        ]
    ]
    member_information: BrandMemberJump
    card_color: NotRequired[str]
    card_picture_url: NotRequired[str]
    code_jump_information: NotRequired[BrandMemberJump]
    benefits: NotRequired[str]
    notify_url: NotRequired[str]
    need_pinned: NotRequired[bool]
    need_display_level: NotRequired[bool]
    init_level: NotRequired[str]
    service_phone: NotRequired[str]
    legal_agreement: NotRequired[str]
    valid_date_information: NotRequired[BrandMemberValidity]
    points_information: NotRequired[BrandMemberJump]
    user_information: NotRequired[BrandMemberForm]
    support_user_active_join: NotRequired[bool]
    purchase_membership: NotRequired[bool]


class BrandMemberCardParams(TypedDict):
    """BrandMemberCardParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
    """

    brand_id: str
    card_id: str


class BrandMemberCardListParams(TypedDict):
    """BrandMemberCardListParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        state: 按会员卡是否有效筛选。选填。
        offset: 记录偏移量，从 0 开始。必填。
        limit: 每页 1 至 20 条。必填。
    """

    brand_id: str
    state: NotRequired[Literal["CARD_EFFECTIVE", "CARD_INVALID"]]
    offset: int
    limit: int


class BrandMemberCardUpdateParams(TypedDict):
    """BrandMemberCardUpdateParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        card_title: 卡名称，最多 10 个字符。选填。
        member_information: 点击卡面时跳转的会员中心。选填。
        balance_information: 储值卡的小程序跳转信息。选填。
        purchase_information: 付费卡价格和小程序跳转信息。选填。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。选填，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。选填，最多 256 个字符。
        code_jump_information: 从会员码跳转到小程序。选填。
        benefits: 用户主动入会时必需的会员权益说明。选填，最多 32 个字符。
        notify_url: 由商家接收开卡等事件的 HTTPS 回调地址。选填，最多 256 个字符。
        need_pinned: 是否置顶展示。选填。
        need_display_level: 是否在卡面展示等级。选填。
        init_level: 展示等级时的会员初始等级。选填，最多 10 个字符。
        service_phone: 卡详情页展示的服务电话。选填，最多 32 个字符。
        legal_agreement: 主动入会时展示的纯文本协议，最多 20480 个字符。选填。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。选填。
        points_information: 启用积分功能时的小程序跳转信息。选填。
        user_information: 调整开卡时可填写的表单项。选填。
        support_user_active_join: 省略保留原设置，开启时须已配置或本次补齐权益、回调地址和协议。选填。
        purchase_membership: 是否为付费会员的独立标记。选填。
    """

    brand_id: str
    card_id: str
    card_title: NotRequired[str]
    member_information: NotRequired[BrandMemberJump]
    balance_information: NotRequired[BrandMemberJump]
    purchase_information: NotRequired[BrandMemberPurchaseJump]
    card_color: NotRequired[str]
    card_picture_url: NotRequired[str]
    code_jump_information: NotRequired[BrandMemberJump]
    benefits: NotRequired[str]
    notify_url: NotRequired[str]
    need_pinned: NotRequired[bool]
    need_display_level: NotRequired[bool]
    init_level: NotRequired[str]
    service_phone: NotRequired[str]
    legal_agreement: NotRequired[str]
    valid_date_information: NotRequired[BrandMemberValidity]
    points_information: NotRequired[BrandMemberJump]
    user_information: NotRequired[BrandMemberForm]
    support_user_active_join: NotRequired[bool]
    purchase_membership: NotRequired[bool]


class BrandMemberPersonalField(TypedDict):
    """BrandMemberPersonalField 请求字段.

    Attributes:
        name: 会员个人资料字段标识，如姓名或生日。必填。
        value: 用户填入的明文，SDK 负责加解密。必填，最多 512 个字符，由 SDK 按接口要求加密。
    """

    name: Literal[
        "USER_FORM_FLAG_SEX",
        "USER_FORM_FLAG_NAME",
        "USER_FORM_FLAG_BIRTHDAY",
        "USER_FORM_FLAG_ADDRESS",
        "USER_FORM_FLAG_EMAIL",
        "USER_FORM_FLAG_CITY",
    ]
    value: str


class BrandMemberChoice(TypedDict):
    """BrandMemberChoice 请求字段.

    Attributes:
        name: 会员所选选项对应的自定义字段名称。必填，最多 32 个字符。
        user_chosen_values: 用户选择的值，每项明文最多 8 个字符，SDK 逐项加解密。必填，每项最多 8 个字符，由 SDK 按接口要求加密。
    """

    name: str
    user_chosen_values: list[str]


class BrandMemberPersonalInfo(TypedDict):
    """BrandMemberPersonalInfo 请求字段.

    Attributes:
        common_field_list: 平台通用开卡字段，不得重复。选填。
        custom_field_list: 商家自定义开卡项，最多一项。选填。
    """

    common_field_list: NotRequired[list[BrandMemberPersonalField]]
    custom_field_list: NotRequired[list[BrandMemberChoice]]


class BrandMemberUserCardParams(TypedDict):
    """BrandMemberUserCardParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str


class BrandMemberUserCardListParams(TypedDict):
    """BrandMemberUserCardListParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_state: 待激活、生效、过期或作废。选填。
        offset: 记录偏移量，从 0 开始。必填。
        limit: 每页 1 至 20 条。必填。
    """

    brand_id: str
    openid: str
    user_card_state: NotRequired[
        Literal["UNACTIVATED", "EFFECTIVE", "EXPIRED", "INVALID"]
    ]
    offset: int
    limit: int


class BrandMemberUserCardUpdateParams(TypedDict):
    """BrandMemberUserCardUpdateParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。选填，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。选填，最多 256 个字符。
        phone_number: 会员手机号，SDK 负责请求加密和响应验签后的解密。选填，最多 512 个字符。
        level: 用户的当前会员等级。选填，最多 10 个字符。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。选填。
        user_information: 会员资料。选填。
        attach: 商家自定义数据包，最多 256 个字符。选填。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    card_color: NotRequired[str]
    card_picture_url: NotRequired[str]
    phone_number: NotRequired[str]
    level: NotRequired[str]
    valid_date_information: NotRequired[BrandMemberValidity]
    user_information: NotRequired[BrandMemberPersonalInfo]
    attach: NotRequired[str]


class BrandMemberUserCardInvalidateParams(TypedDict):
    """BrandMemberUserCardInvalidateParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        invalid_reason: 用户卡作废原因。选填，最多 32 个字符。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    invalid_reason: NotRequired[str]


class BrandMemberUserCardImportParams(TypedDict):
    """BrandMemberUserCardImportParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 导入时必须由商家提供唯一卡号，系统分配模式也须填写。必填，最多 32 个字符。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。选填，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。选填，最多 256 个字符。
        phone_number: 会员手机号，SDK 负责请求加密和响应验签后的解密。选填，最多 512 个字符。
        level: 用户的当前会员等级。选填，最多 10 个字符。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。选填。
        user_information: 会员资料。选填。
        pickup_time: 相对有效期导入时必填，领取时间须早于当前时间。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    card_color: NotRequired[str]
    card_picture_url: NotRequired[str]
    phone_number: NotRequired[str]
    level: NotRequired[str]
    valid_date_information: NotRequired[BrandMemberValidity]
    user_information: NotRequired[BrandMemberPersonalInfo]
    pickup_time: NotRequired[str]


class BrandMemberUserCardConfirmParams(TypedDict):
    """BrandMemberUserCardConfirmParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        card_color: 以 # 开头的六位十六进制 RGB 颜色。选填，最多 7 个字符。
        card_picture_url: 图片上传接口返回的会员卡背景图 URL。选填，最多 256 个字符。
        phone_number: 会员手机号，SDK 负责请求加密和响应验签后的解密。选填，最多 512 个字符。
        level: 用户的当前会员等级。选填，最多 10 个字符。
        valid_date_information: 会员卡有效期。设置时须使用与模板一致的有效期类型。选填。
        user_information: 会员资料。选填。
        attach: 商家自定义数据包，最多 256 个字符。选填。
        user_card_confirm_state: 开卡成功、失败或已经通过其他渠道入会。必填。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    card_color: NotRequired[str]
    card_picture_url: NotRequired[str]
    phone_number: NotRequired[str]
    level: NotRequired[str]
    valid_date_information: NotRequired[BrandMemberValidity]
    user_information: NotRequired[BrandMemberPersonalInfo]
    attach: NotRequired[str]
    user_card_confirm_state: Literal[
        "CREATE_CARD_SUCCESS", "CREATE_CARD_FAIL", "CREATE_CARD_ALREADY_EXISTS"
    ]


class BrandMemberPreAuthTokenParams(TypedDict):
    """BrandMemberPreAuthTokenParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
    """

    brand_id: str
    card_id: str
    openid: str


class BrandMemberFeedCreateParams(TypedDict):
    """BrandMemberFeedCreateParams 请求字段.

    Attributes:
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必填，最多 64 个字符。
        cell: 会员动态内容，例如 15_1200_1。必填，最多 128 个字符。
    """

    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    out_request_no: str
    cell: str


class BrandMemberExchangeConfirmParams(TypedDict):
    """BrandMemberExchangeConfirmParams 请求字段.

    Attributes:
        record_id: 验签解密后取得的积分兑券记录 ID。必填，最多 64 个字符。
        exchange_coupon_template_id: 积分兑券模板 ID。必填，最多 32 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 16 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        result: 商家兑券决策，拒绝时必须给出原因。必填。
        reject_reason: 商家拒绝兑券的原因。选填，最多 32 个字符。
    """

    record_id: str
    exchange_coupon_template_id: str
    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    result: Literal["POINT_EXCHANGE_COUPON_ALLOW", "POINT_EXCHANGE_COUPON_REJECT"]
    reject_reason: NotRequired[str]


class BrandMemberPointsSyncParams(TypedDict):
    """BrandMemberPointsSyncParams 请求字段.

    Attributes:
        out_request_no: 先持久化唯一请求单号。限英文字母、数字、连字符和下划线。必填，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 16 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        openid: 用户在会员卡模板绑定的 AppID 下的 OpenID。必填，最多 128 个字符。
        user_card_code: 同一模板下唯一的会员卡号，允许英文、数字和半角标点。必填，最多 32 个字符。
        point_balance: 会员当前积分余额。必填。
    """

    out_request_no: str
    brand_id: str
    card_id: str
    openid: str
    user_card_code: str
    point_balance: int


class BrandMemberSingleCouponRule(TypedDict):
    """BrandMemberSingleCouponRule 请求字段.

    Attributes:
        product_coupon_id: 商品券 ID。选填，最多 40 个字符。
        stock_id: 券批次 ID。必填，最多 64 个字符。
    """

    product_coupon_id: NotRequired[str]
    stock_id: str


class BrandMemberMultiCouponRule(TypedDict):
    """BrandMemberMultiCouponRule 请求字段.

    Attributes:
        product_coupon_id: 商品券 ID。选填，最多 40 个字符。
        stock_bundle_id: 多次优惠商品券的批次组 ID。选填，最多 40 个字符。
        stock_id: 券批次 ID。选填，最多 64 个字符。
    """

    product_coupon_id: NotRequired[str]
    stock_bundle_id: NotRequired[str]
    stock_id: NotRequired[str]


class BrandMemberGiftStock(TypedDict):
    """BrandMemberGiftStock 请求字段.

    Attributes:
        product_coupon_id: 商品券 ID。必填，最多 40 个字符。
        stock_id: 券批次 ID。必填，最多 64 个字符。
    """

    product_coupon_id: str
    stock_id: str


class BrandMemberGiftRule(TypedDict):
    """BrandMemberGiftRule 请求字段.

    Attributes:
        stock_list: 按轮次填写 2 至 15 个不重复的批次。必填。
        image: 活动图片上传后获得的地址。必填，最多 256 个字符。
        promotion_name: 优惠名称，最多 11 个字符。必填。
        remark: 使用说明，最多 1000 个字符。选填。
    """

    stock_list: list[BrandMemberGiftStock]
    image: str
    promotion_name: str
    remark: NotRequired[str]


class BrandMemberDiscountActivityCreateParams(TypedDict):
    """BrandMemberDiscountActivityCreateParams 请求字段.

    Attributes:
        out_request_no: 同一品牌内唯一，同号同参返回已创建的活动。必填，最多 128 个字符。
        brand_id: 已授权当前普通服务商代运营的品牌 ID。必填，最多 32 个字符。
        card_id: 所属品牌的会员卡模板 ID。必填，最多 32 个字符。
        name: 活动名称，最多 27 个字符。必填。
        begin_time: 活动开始时间，创建新活动时须晚于当前时间。必填。
        end_time: 活动结束时间，活动至少持续 7 天。必填。
        quota: 活动库存 1 至 10 亿，须核对关联券批次的剩余库存。必填。
        activity_type: 按单券、多次优惠或会员有礼三种玩法选择相应规则。必填。
        scene: 会员有礼仅支持商家私域场景。必填。
        gift_coupon_type: 商家券或商品券。必填。
        activity_gift_rule: 会员有礼活动允许领券的用户范围。选填。
        single_coupon_rule: 单券规则。商品券须同时指定商品券 ID 和批次 ID。选填。
        multi_coupon_rule: 商家券指定批次，商品券指定商品券 ID 和批次组。选填。
        member_gift_rule: 会员有礼的商品券批次和活动展示配置。选填。
    """

    out_request_no: str
    brand_id: str
    card_id: str
    name: str
    begin_time: str
    end_time: str
    quota: int
    activity_type: Literal["SINGLE_COUPON", "MULTI_COUPON", "MEMBER_GIFT"]
    scene: Literal["UNLIMITED", "MERCHANT_OWNED"]
    gift_coupon_type: Literal["BUSI_FAVOR", "PRODUCT_COUPON"]
    activity_gift_rule: NotRequired[
        Literal["MEMBER_ONLY", "NEW_MEMBER_JOIN", "ALL_USERS"]
    ]
    single_coupon_rule: NotRequired[BrandMemberSingleCouponRule]
    multi_coupon_rule: NotRequired[BrandMemberMultiCouponRule]
    member_gift_rule: NotRequired[BrandMemberGiftRule]


class BrandApplicationGetByBusinessCodeParams(TypedDict):
    """BrandApplicationGetByBusinessCodeParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
    """

    business_code: str


class BrandApplicationGetByApplymentIdParams(TypedDict):
    """BrandApplicationGetByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。必填，最多 16 个字符。
    """

    applyment_id: str


class BrandApplicationCancelByApplymentIdParams(TypedDict):
    """BrandApplicationCancelByApplymentIdParams 请求字段.

    Attributes:
        applyment_id: 微信支付生成的品牌入驻申请单号，按数字字符串传入。必填，最多 16 个字符。
    """

    applyment_id: str


class BrandApplicationCancelByBusinessCodeParams(TypedDict):
    """BrandApplicationCancelByBusinessCodeParams 请求字段.

    Attributes:
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
    """

    business_code: str


class BrandCardPublishByApplymentIdParams(TypedDict):
    """BrandCardPublishByApplymentIdParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        publish_type: 审核通过后立即发布或按预约时间发布。必填。
        scheduled_publish_time: 定时发布必填，须在当前时间 1 小时后、90 天内，采用 RFC 3339。
        applyment_id: 微信支付返回的商家名片申请单号。必填，最多 25 个字符。
    """

    brand_id: str
    publish_type: Literal["IMMEDIATE_PUBLISH", "SCHEDULED_PUBLISH"]
    scheduled_publish_time: NotRequired[str]
    applyment_id: str


class BrandCardPublishByBusinessCodeParams(TypedDict):
    """BrandCardPublishByBusinessCodeParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        publish_type: 审核通过后立即发布或按预约时间发布。必填。
        scheduled_publish_time: 定时发布必填，须在当前时间 1 小时后、90 天内，采用 RFC 3339。
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
    """

    brand_id: str
    publish_type: Literal["IMMEDIATE_PUBLISH", "SCHEDULED_PUBLISH"]
    scheduled_publish_time: NotRequired[str]
    business_code: str


class BrandCardLookupByApplymentIdParams(TypedDict):
    """BrandCardLookupByApplymentIdParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        applyment_id: 微信支付返回的商家名片申请单号。必填，最多 25 个字符。
    """

    brand_id: str
    applyment_id: str


class BrandCardLookupByBusinessCodeParams(TypedDict):
    """BrandCardLookupByBusinessCodeParams 请求字段.

    Attributes:
        brand_id: 入驻成功取得的品牌 ID，与品牌商户号分开。必填，最多 20 个字符。
        business_code: 业务申请编号，仅限英文字母、数字与下划线，须保存并保证唯一。必填，最多 128 个字符。
    """

    brand_id: str
    business_code: str


class BrandSharingReturnCreateByOrderIdParams(TypedDict):
    """BrandSharingReturnCreateByOrderIdParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        return_mchid: 已成功分得资金且开通回退的商户号接收方。必填。
        amount: 金额为正整数，单位分。回退不得超过该接收方已分得的可回退金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        order_id: 微信分账单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    order_id: str


class BrandSharingReturnCreateByOutOrderNoParams(TypedDict):
    """BrandSharingReturnCreateByOutOrderNoParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        return_mchid: 已成功分得资金且开通回退的商户号接收方。必填。
        amount: 金额为正整数，单位分。回退不得超过该接收方已分得的可回退金额。必填。
        description: 分账回退的原因或用途说明。必填，最多 80 个字符。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必填。
    """

    sub_mchid: str
    out_return_no: str
    return_mchid: str
    amount: int
    description: str
    out_order_no: str


class BrandSharingReturnGetByOrderIdParams(TypedDict):
    """BrandSharingReturnGetByOrderIdParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        order_id: 微信分账单号。必填，最多 64 个字符。
    """

    sub_mchid: str
    out_return_no: str
    order_id: str


class BrandSharingReturnGetByOutOrderNoParams(TypedDict):
    """BrandSharingReturnGetByOutOrderNoParams 请求字段.

    Attributes:
        sub_mchid: 原订单收款商户号，可以是品牌主商户号或门店商户号。必填。
        out_return_no: 商户回退单号，处理期间不可更换。必填。
        out_order_no: 商户分账单号。分账和解冻分别使用不同单号，提交前保存。必填。
    """

    sub_mchid: str
    out_return_no: str
    out_order_no: str


for _model in (
    BrandApplicationAdmin,
    BrandApplicationSubject,
    BrandApplicationBasics,
    BrandApplicationCertificate,
    BrandApplicationTrademark,
    BrandApplicationCreateParams,
    BrandApplicationGetParams,
    BrandApplicationCancelParams,
    BrandCardMiniProgram,
    BrandCardCustomerService,
    BrandCardService,
    BrandCardCreateParams,
    BrandCardLookupParams,
    BrandCardPublishParams,
    BrandCardLinkCreateParams,
    BrandCardLinkUnbindParams,
    BrandCardLinkGetParams,
    BrandCardLinkListParams,
    BrandStoreBasics,
    BrandStoreAddress,
    BrandStoreBusiness,
    BrandStoreCreateParams,
    BrandStoreUpdateParams,
    BrandStoreParams,
    BrandStoreListParams,
    BrandSharingAllocation,
    BrandSharingCreateParams,
    BrandSharingGetParams,
    BrandSharingUnfreezeParams,
    BrandSharingRatioParams,
    BrandSharingRemainingParams,
    BrandSharingReturnCreateParams,
    BrandSharingReturnGetParams,
    BrandSharingReceiverDeleteParams,
    BrandSharingReceiverAddParams,
    BrandMemberValidity,
    BrandMemberJump,
    BrandMemberPurchaseJump,
    BrandMemberCustomField,
    BrandMemberForm,
    BrandMemberCardCreateParams,
    BrandMemberCardParams,
    BrandMemberCardListParams,
    BrandMemberCardUpdateParams,
    BrandMemberPersonalField,
    BrandMemberChoice,
    BrandMemberPersonalInfo,
    BrandMemberUserCardParams,
    BrandMemberUserCardListParams,
    BrandMemberUserCardUpdateParams,
    BrandMemberUserCardInvalidateParams,
    BrandMemberUserCardImportParams,
    BrandMemberUserCardConfirmParams,
    BrandMemberPreAuthTokenParams,
    BrandMemberFeedCreateParams,
    BrandMemberExchangeConfirmParams,
    BrandMemberPointsSyncParams,
    BrandMemberSingleCouponRule,
    BrandMemberMultiCouponRule,
    BrandMemberGiftStock,
    BrandMemberGiftRule,
    BrandMemberDiscountActivityCreateParams,
    BrandApplicationGetByBusinessCodeParams,
    BrandApplicationGetByApplymentIdParams,
    BrandApplicationCancelByApplymentIdParams,
    BrandApplicationCancelByBusinessCodeParams,
    BrandCardPublishByApplymentIdParams,
    BrandCardPublishByBusinessCodeParams,
    BrandCardLookupByApplymentIdParams,
    BrandCardLookupByBusinessCodeParams,
    BrandSharingReturnCreateByOrderIdParams,
    BrandSharingReturnCreateByOutOrderNoParams,
    BrandSharingReturnGetByOrderIdParams,
    BrandSharingReturnGetByOutOrderNoParams,
):
    _model.__module__ = f"{__package__}.requests"
