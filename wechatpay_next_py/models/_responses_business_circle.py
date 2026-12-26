"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Literal, Optional

from . import Response


class BusinessCircleAuthorization(Response):
    """BusinessCircleAuthorization 响应字段.

    Attributes:
        openid: 顾客在对应 AppID 下的 OpenID。必返，最多 64 个字符。
        authorize_state: 未授权、已授权或已取消授权。必返。
        authorize_time: 成功授权的时间。可省略。
        deauthorize_time: 取消授权的时间。可省略。
    """

    openid: str
    authorize_state: Literal["UNAUTHORIZED", "AUTHORIZED", "DEAUTHORIZED"]
    authorize_time: Optional[str] = None
    deauthorize_time: Optional[str] = None


class BusinessCirclePointsStatus(Response):
    """BusinessCirclePointsStatus 响应字段.

    Attributes:
        points_commit_status: PENDING 可引导用户提交积分申请，FINISHED 表示当前没有待提交记录。未返回时状态未知。可省略。
    """

    points_commit_status: Optional[Literal["PENDING", "FINISHED"]] = None


for _model in (
    BusinessCircleAuthorization,
    BusinessCirclePointsStatus,
):
    _model.__module__ = f"{__package__}.responses"
