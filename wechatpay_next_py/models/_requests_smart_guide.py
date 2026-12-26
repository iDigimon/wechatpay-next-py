"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import NotRequired, TypedDict


class SmartGuideListParams(TypedDict):
    """SmartGuideListParams 请求字段.

    Attributes:
        store_id: 门店在微信支付商户平台的唯一标识。必填。
        userid: 企业微信通讯录中的员工 ID。选填，最多 64 个字符。
        mobile: 服务人员手机号，传明文，由 SDK 加密。选填。
        work_id: 个人微信商家通过小程序登记的服务人员工号。选填。
        limit: 每页最多 10 人。选填。
        offset: 起始位置，默认为 0。选填。
    """

    store_id: int
    userid: NotRequired[str]
    mobile: NotRequired[str]
    work_id: NotRequired[str]
    limit: NotRequired[int]
    offset: NotRequired[int]


class SmartGuideCreateParams(TypedDict):
    """SmartGuideCreateParams 请求字段.

    Attributes:
        corpid: 商户的企业微信 ID。必填。
        store_id: 门店在微信支付商户平台的唯一标识。必填。
        userid: 企业微信通讯录中的员工 ID。必填，最多 64 个字符。
        name: 服务人员姓名，传明文，由 SDK 加密。必填。
        mobile: 服务人员手机号，传明文，由 SDK 加密。必填。
        qr_code: 员工个人二维码 URL，仅限企业微信商家。必填，最多 1024 个字符。
        avatar: 企业微信提供的头像 URL。必填，最多 1024 个字符。
        group_qrcode: 员工所在企业微信群的群活码 URL。选填，最多 1024 个字符。
    """

    corpid: str
    store_id: int
    userid: str
    name: str
    mobile: str
    qr_code: str
    avatar: str
    group_qrcode: NotRequired[str]


class SmartGuideUpdateParams(TypedDict):
    """SmartGuideUpdateParams 请求字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。必填，最多 64 个字符。
        name: 服务人员姓名，传明文，由 SDK 加密。选填。
        mobile: 服务人员手机号，传明文，由 SDK 加密。选填。
        qr_code: 员工个人二维码 URL，仅限企业微信商家。选填，最多 1024 个字符。
        avatar: 企业微信提供的头像 URL。选填，最多 1024 个字符。
        group_qrcode: 员工所在企业微信群的群活码 URL。选填，最多 1024 个字符。
    """

    guide_id: str
    name: NotRequired[str]
    mobile: NotRequired[str]
    qr_code: NotRequired[str]
    avatar: NotRequired[str]
    group_qrcode: NotRequired[str]


class SmartGuideAssignParams(TypedDict):
    """SmartGuideAssignParams 请求字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。必填，最多 64 个字符。
        out_trade_no: 商户订单号，须在顾客完成支付前分配服务人员。必填。
    """

    guide_id: str
    out_trade_no: str


class PartnerSmartGuideListParams(TypedDict):
    """PartnerSmartGuideListParams 请求字段.

    Attributes:
        store_id: 门店在微信支付商户平台的唯一标识。必填。
        userid: 企业微信通讯录中的员工 ID。选填，最多 64 个字符。
        mobile: 服务人员手机号，传明文，由 SDK 加密。选填。
        work_id: 个人微信商家通过小程序登记的服务人员工号。选填。
        limit: 每页最多 10 人。选填。
        offset: 起始位置，默认为 0。选填。
        sub_mchid: 已开通支付即服务并授予调用权限的特约商户号。必填。
    """

    store_id: int
    userid: NotRequired[str]
    mobile: NotRequired[str]
    work_id: NotRequired[str]
    limit: NotRequired[int]
    offset: NotRequired[int]
    sub_mchid: str


class PartnerSmartGuideCreateParams(TypedDict):
    """PartnerSmartGuideCreateParams 请求字段.

    Attributes:
        corpid: 商户的企业微信 ID。必填。
        store_id: 门店在微信支付商户平台的唯一标识。必填。
        userid: 企业微信通讯录中的员工 ID。必填，最多 64 个字符。
        name: 服务人员姓名，传明文，由 SDK 加密。必填。
        mobile: 服务人员手机号，传明文，由 SDK 加密。必填。
        qr_code: 员工个人二维码 URL，仅限企业微信商家。必填，最多 1024 个字符。
        avatar: 企业微信提供的头像 URL。必填，最多 1024 个字符。
        group_qrcode: 员工所在企业微信群的群活码 URL。选填，最多 1024 个字符。
        sub_mchid: 已开通支付即服务并授予调用权限的特约商户号。必填。
    """

    corpid: str
    store_id: int
    userid: str
    name: str
    mobile: str
    qr_code: str
    avatar: str
    group_qrcode: NotRequired[str]
    sub_mchid: str


class PartnerSmartGuideUpdateParams(TypedDict):
    """PartnerSmartGuideUpdateParams 请求字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。必填，最多 64 个字符。
        name: 服务人员姓名，传明文，由 SDK 加密。选填。
        mobile: 服务人员手机号，传明文，由 SDK 加密。选填。
        qr_code: 员工个人二维码 URL，仅限企业微信商家。选填，最多 1024 个字符。
        avatar: 企业微信提供的头像 URL。选填，最多 1024 个字符。
        group_qrcode: 员工所在企业微信群的群活码 URL。选填，最多 1024 个字符。
        sub_mchid: 已开通支付即服务并授予调用权限的特约商户号。必填。
    """

    guide_id: str
    name: NotRequired[str]
    mobile: NotRequired[str]
    qr_code: NotRequired[str]
    avatar: NotRequired[str]
    group_qrcode: NotRequired[str]
    sub_mchid: str


class PartnerSmartGuideAssignParams(TypedDict):
    """PartnerSmartGuideAssignParams 请求字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。必填，最多 64 个字符。
        out_trade_no: 商户订单号，须在顾客完成支付前分配服务人员。必填。
        sub_mchid: 已开通支付即服务并授予调用权限的特约商户号。必填。
    """

    guide_id: str
    out_trade_no: str
    sub_mchid: str


for _model in (
    SmartGuideListParams,
    SmartGuideCreateParams,
    SmartGuideUpdateParams,
    SmartGuideAssignParams,
    PartnerSmartGuideListParams,
    PartnerSmartGuideCreateParams,
    PartnerSmartGuideUpdateParams,
    PartnerSmartGuideAssignParams,
):
    _model.__module__ = f"{__package__}.requests"
