"""从 spec/x402.json 生成的 x402 预下单及本地凭证交付接口."""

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

    async def preorder(self, *, payment_required: PaymentRequired) -> PreorderResult:
        """用普通下单已取得的支付信息申请一次性凭证.

        POST /aipay/preorder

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
        return await self._client._aexecute("x402.preorder", payment_required)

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
