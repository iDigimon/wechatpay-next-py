"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class SmartGuideInfo(Response):
    """SmartGuideInfo 响应字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。可省略。
        store_id: 门店在微信支付商户平台的唯一标识。可省略。
        name: SDK 验签并核对归属后解密的服务人员姓名。可省略。
        mobile: SDK 验签并核对归属后解密的服务人员手机号。可省略。
        userid: 企业微信通讯录中的员工 ID。可省略，最多 64 个字符。
        work_id: 个人微信商家通过小程序登记的服务人员工号。可省略。
    """

    guide_id: Optional[str] = None
    store_id: Optional[int] = None
    name: Optional[str] = None
    mobile: Optional[str] = None
    userid: Optional[str] = None
    work_id: Optional[str] = None


class SmartGuidePage(Response):
    """SmartGuidePage 响应字段.

    Attributes:
        data: 符合条件的服务人员列表。可省略。
        total_count: 符合筛选条件的服务人员总数。可省略。
        limit: 每页最多 10 人。可省略。
        offset: 起始位置，默认为 0。可省略。
    """

    data: Optional[list[SmartGuideInfo]] = None
    total_count: Optional[int] = None
    limit: Optional[int] = None
    offset: Optional[int] = None


class SmartGuideCreated(Response):
    """SmartGuideCreated 响应字段.

    Attributes:
        guide_id: 服务人员在支付即服务系统中的唯一标识。必返，最多 64 个字符。
    """

    guide_id: str


for _model in (
    SmartGuidePage,
    SmartGuideInfo,
    SmartGuideCreated,
):
    _model.__module__ = f"{__package__}.responses"
