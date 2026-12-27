"""仅供 SkillHub 开发者使用的 x402 凭据."""

import re
from dataclasses import InitVar, dataclass, field

from ..core.crypto import Signer
from ..exceptions import ConfigurationError


@dataclass(frozen=True, repr=False, eq=False)
class Credentials:
    """绑定开发者身份和签名密钥，不保留 PEM 原文.

    Args:
        developer_id: SkillHub 开发者标识。
        pub_key_id: 与签名密钥配对的开发者公钥标识。
        developer_private_key: 开发者专用 RSA 2048 位 PEM 私钥。

    Raises:
        ConfigurationError: 开发者标识、公钥标识或私钥无效。
    """

    developer_id: str
    pub_key_id: str
    developer_private_key: InitVar[bytes]
    _signer: Signer = field(init=False)

    def __post_init__(self, developer_private_key: bytes) -> None:
        """校验认证头字段并解析私钥."""
        for value in (self.developer_id, self.pub_key_id):
            if (
                not isinstance(value, str)
                or not re.fullmatch("[!-~]+", value)
                or re.search(r'[",\\]', value)
            ):
                raise ConfigurationError("x402 开发者或公钥标识无效")
        if not isinstance(developer_private_key, bytes):
            raise ConfigurationError("x402 开发者私钥无效")
        try:
            signer = Signer(developer_private_key)
        except ConfigurationError:
            raise ConfigurationError("x402 开发者私钥无效") from None
        object.__setattr__(self, "_signer", signer)
