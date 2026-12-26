"""Generated business models. Edit spec/models.json to regenerate."""

from typing_extensions import NotRequired, TypedDict


class SecurityEchoParams(TypedDict):
    """SecurityEchoParams 请求字段.

    Attributes:
        echo_message: 明文回显消息，请勿填写敏感数据。必填，最多 256 个字符。
        encrypted_echo_message: 传入待加密的测试明文，SDK 在签名前使用选中的平台密钥加密。选填。
        notify_url: 接收业务结果通知的公网 HTTPS 地址，不携带查询参数。选填，最多 256 个字符。
    """

    echo_message: str
    encrypted_echo_message: NotRequired[str]
    notify_url: NotRequired[str]


for _model in (SecurityEchoParams,):
    _model.__module__ = f"{__package__}.requests"
