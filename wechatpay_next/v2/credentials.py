"""微信支付 V2 的身份与签名凭据."""

import re
from dataclasses import dataclass
from typing import Literal, Optional

from ..exceptions import ConfigurationError
from ._protocol import APP, MCH


@dataclass(frozen=True, repr=False)
class Credentials:
    """V2 商户或服务商的签名配置，业务调用按客户端选择角色.

    Attributes:
        app_id: 与商户号绑定的应用 ID。
        mch_id: 签名商户号，子商户号由操作单独指定。
        api_v2_key: 32 字节的 APIv2 密钥。
        sign_type: 可选算法接口的签名算法。
        work_secret: 发放企业红包和向员工付款时使用的企业应用密钥。
    """

    app_id: str
    mch_id: str
    api_v2_key: str
    sign_type: Optional[Literal["MD5", "HMAC-SHA256"]] = None
    work_secret: Optional[str] = None

    def __post_init__(self):
        """配置必须先于网络连接完成校验."""
        if (
            not isinstance(self.app_id, str)
            or not APP.fullmatch(self.app_id)
            or not isinstance(self.mch_id, str)
            or not MCH.fullmatch(self.mch_id)
            or self.sign_type not in (None, "MD5", "HMAC-SHA256")
            or not isinstance(self.api_v2_key, str)
            or not self.api_v2_key.strip()
            or len(self.api_v2_key.encode("utf8", "replace")) != 32
            or re.search("[\ud800-\udfff]", self.api_v2_key)
            or (
                self.work_secret is not None
                and (
                    not isinstance(self.work_secret, str)
                    or not self.work_secret.strip()
                )
            )
        ):
            raise ConfigurationError("Invalid V2 credentials")
