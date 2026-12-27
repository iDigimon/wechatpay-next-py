"""由 tools/generate_v2.py 生成，修改契约后重新生成."""

from ._client import PartnerSession, SandboxSession, Session


class Client(Session):
    """微信支付 V2 普通商户客户端，支持同步和异步业务类."""

    _role = "merchant"


class PartnerClient(PartnerSession):
    """微信支付 V2 服务商客户端，支持同步和异步业务类."""

    _role = "partner"


class SandboxClient(SandboxSession):
    """微信支付 V2 仿真客户端，支持同步和异步业务类."""

    _role = "sandbox"
