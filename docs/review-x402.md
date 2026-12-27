# x402 实体迁移与协议核对

2026-12-27 在线核对了微信支付的[接入准备](https://pay.weixin.qq.com/doc/v3/merchant/4035576711.md)、[预下单](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md)及[交付说明](https://pay.weixin.qq.com/doc/v3/merchant/4035576771.md)。预下单页面标注更新于 2026-09-01。SDK 使用[本仓契约](../spec/x402.json)的稳定操作 ID `x402.preorder`，只有这一个固定出站操作。

## 操作与身份

- 开发者在 SkillHub 开通 SkillPay 并绑定商户号。开发者 ID、公钥 ID 和配对的开发者私钥归 `x402.Credentials` 管理。私钥在构造时解析，凭据对象不保存 PEM 原文。
- 开发者客户端只向 `https://aipay.wxpapp.weixin.qq.com/aipay/preorder` 发起 POST。认证类型为 `SKILLHUB-SHA256-RSA2048`，签名与发送共用相同的 JSON 字节。客户端不跟随重定向，不自动重试。
- 请求包含技能、商品及原始支付信息。商品支付使用 `GOODS_PAY` 和 `AUTH_AND_PAY`。商品列表至少有一项，每项的 `pay_data.value` 最长 64 个字符。超过限制的完整支付链接在发送前被拒绝。
- HTTP 200 成功应答包含 `payment_code`，有效期以请求中的 `expires_at` 为准，最长 15 分钟。该接口按契约使用 HTTPS 校验应答来源。逻辑错误和系统错误通过 HTTP 状态及错误码区分。预下单不证明付款成功，商户仍需查单或接收并校验通知。

## 实体和交付

[生成器](../tools/generate_x402.py)从同一份契约生成共享请求类型和两个 `OrderAPI`。同步实体从 `x402.api.order` 导入，异步实体从 `x402.aio_api.order` 导入。两者绑定同一个 `x402.Client`。原客户端上的 `preorder` 和 `payment_required` 已移至订单实体。

同步与异步连接按需创建，异步版使用原生异步 I/O。纯同步调用可使用 `with`。涉及异步预下单时使用 `async with`，在同一事件循环内完成请求和关闭。退出时仅释放 SDK 创建的连接。传入已有的 `http_client` 或 `async_http_client` 时，调用方负责关闭。每端也可以分别传入 `transport` 或 `async_transport`，同一端的两种配置互斥。

两端的 `payment_required` 都在本地组装 HTTPX 响应，通常返回 402，网关有要求时可选 200。响应头包含 `WeixinPay-Required`，并通过 `Cache-Control: no-store` 禁止缓存。交付不会再发起支付请求。

客户端按结果对象登记凭证和过期时间。同步预下单结果可由异步实体交付，异步预下单结果也可由同步实体交付。无论重新创建实体、切换调用方式还是并发交付，每个结果只能成功交付一次。另一个客户端即使使用相同的开发者凭据，也不能交付这个结果。

[离线测试](../tests/test_x402.py)使用临时密钥、模拟传输和[独立报文样例](../tests/fixtures/x402.json)，覆盖双端请求、连接归属、错误处理、过期、跨端重复与并发交付、客户端隔离及超长支付链接。未使用真实开发者账户或发起线上预下单。
