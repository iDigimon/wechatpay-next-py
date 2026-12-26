"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class SecurityEcho(Response):
    """SecurityEcho 响应字段.

    Attributes:
        echo_message: 用于核对请求或通知的回显内容。必返，最多 256 个字符。
        encrypted_echo_message: 已用商户私钥解密并与原请求核对的明文。可省略。
    """

    echo_message: str
    encrypted_echo_message: Optional[str] = None


for _model in (SecurityEcho,):
    _model.__module__ = f"{__package__}.responses"
