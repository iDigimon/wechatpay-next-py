"""从 x402 契约生成共享字段类型和两端订单实体."""


def _models(route: dict) -> str:
    types = ", ".join(map(repr, route["payDataTypes"]))
    return f'''"""从 spec/x402.json 生成的 x402 支付信息类型."""

from typing import Literal

from pydantic import ConfigDict, with_config
from typing_extensions import TypedDict

_CONFIG = ConfigDict(extra="forbid", strict=True)


@with_config(_CONFIG)
class SkillInfo(TypedDict):
    """SkillHub 上的技能标识.

    Attributes:
        skill_id: 技能定义中的名称。
        skill_version: 技能版本。
    """

    skill_id: str
    skill_version: str


@with_config(_CONFIG)
class PayData(TypedDict):
    """从普通微信支付下单结果提取的原始支付信息.

    Attributes:
        type: 预支付标识、Native 链接或 H5 链接。
        value: 原单返回的完整字段值。
    """

    type: Literal[{types}]
    value: str


@with_config(_CONFIG)
class PayItem(TypedDict):
    """待支付商品.

    Attributes:
        product_id: SkillHub 产品标识。
        pay_data: 对应普通下单结果中的支付信息。
    """

    product_id: str
    pay_data: PayData


@with_config(_CONFIG)
class PaymentRequired(TypedDict):
    """请求用户授权和付款.

    Attributes:
        skill_info: 技能名称与版本。
        pay_type: 商品支付。
        pay_mode: 授权并支付。
        expires_at: 未来 15 分钟内的 Unix 秒数字符串。
        pay_items: 至少一项已取得下单结果的商品。
    """

    skill_info: SkillInfo
    pay_type: Literal[{route["payType"]!r}]
    pay_mode: Literal[{route["payMode"]!r}]
    expires_at: str
    pay_items: list[PayItem]
'''


def _order(route: dict, method: str, asynchronous: bool) -> str:
    prefix, wait = ("async ", "await ") if asynchronous else ("", "")
    execute = "_aexecute" if asynchronous else "_execute"
    return f'''"""从 spec/x402.json 生成的 x402 预下单及本地凭证交付接口."""

from typing import Literal

import httpx

from ...exceptions import ConfigurationError
from ..client import Client, PreorderResult
from ..models import PaymentRequired


class OrderAPI:
    """使用绑定的 SkillHub 开发者客户端申请并交付支付凭证."""

    def __init__(self, client: Client) -> None:
        """复用当前开发者客户端的连接和凭证记录.

        Args:
            client: 同步和异步实体共用的 x402.Client 实例。

        Raises:
            ConfigurationError: 客户端不属于 x402 协议。
        """
        if not isinstance(client, Client):
            raise ConfigurationError("x402 订单需要 x402.Client")
        self._client = client

    {prefix}def {method}(self, *, payment_required: PaymentRequired) -> PreorderResult:
        """用普通下单已取得的支付信息申请一次性凭证.

        {route["method"]} {route["path"]}

        Args:
            payment_required: 包含技能信息、支付类型、模式、截止时间和商品列表。

        Returns:
            有效期内可由原客户端交付一次的预下单结果，不能据此认定付款成功。

        Raises:
            ConfigurationError: 客户端已关闭或无法使用当前连接。
            RequestError: 预下单参数无效。
            X402APIError: 预下单接口返回错误。
            ResponseError: 应答或凭证无效。
            TransportError: 传输失败，不自动重试。
        """
        return {wait}self._client.{execute}({route["id"]!r}, payment_required)

    def payment_required(
        self,
        result: PreorderResult,
        *,
        status: Literal[402, 200] = 402,
        include_body: bool = False,
    ) -> httpx.Response:
        """交付本客户端签发的有效凭证，每个结果仅能交付一次.

        Args:
            result: 当前客户端返回的原始预下单结果。
            status: 默认返回 402，网关限制时可使用 200。
            include_body: 同时在 JSON 正文返回同名字段。

        Returns:
            含 WeixinPay-Required 和 Cache-Control 的 HTTPX 响应。

        Raises:
            RequestError: 选项、归属或凭证状态无效。
        """
        return self._client._payment_required(
            result, status=status, include_body=include_body
        )
'''


def resource_sources(route: dict) -> dict[str, str]:
    """保持出站操作 ID 稳定，凭证交付只生成本地方法."""
    if route["id"] != "x402.preorder" or route["role"] != "developer":
        raise ValueError("Invalid x402 developer operation")
    module, method = route["name"].split(".")
    if module != "order" or method != "preorder":
        raise ValueError("Invalid x402 order resource")
    files = {"x402/models.py": _models(route)}
    for folder in ("api", "aio_api"):
        files[f"x402/{folder}/__init__.py"] = (
            '"""从 spec/x402.json 生成的 x402 业务实体."""\n'
        )
        files[f"x402/{folder}/{module}.py"] = _order(route, method, folder == "aio_api")
    return files
