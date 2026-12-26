"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class LegacyViolationAddress(Response):
    """LegacyViolationAddress 响应字段.

    Attributes:
        notify_url: 已配置的处置通知地址。可能省略，回包值不可直接用于发送请求。可省略，最多 256 个字符。
    """

    notify_url: Optional[str] = None


for _model in (LegacyViolationAddress,):
    _model.__module__ = f"{__package__}.responses"
