# V3 请求校验复核

2026-12-27（北京时间）在线核对下列微信支付专页的身份、请求、应答及相关字段。保留原契约的 `checked` 日期和权限。本次仅调整发送前的处理，未用真实账户联调。以下业务请求均为 POST，按商户 API v3 签名并验证平台响应签名，写操作不自动重试。测试仅使用合成报文、临时密钥和 HTTPX MockTransport。

## 服务商及平台合单

合单下单和关单使用 `/v3/combine-transactions/` 下对应路径。合单下单返回 HTTP 200，APP 和 JSAPI 返回 `prepay_id`，H5 返回 `h5_url`，Native 返回 `code_url`。关单按现有契约处理 HTTP 204 空体。

| 操作 ID | 支持身份 | 官方专页 |
| --- | --- | --- |
| `v3.partner.combineTransaction.app` | 普通服务商 | [APP](https://pay.weixin.qq.com/doc/v3/partner/4012758021.md) |
| `v3.partner.combineTransaction.h5` | 普通服务商 | [H5](https://pay.weixin.qq.com/doc/v3/partner/4012758208.md) |
| `v3.partner.combineTransaction.jsapi` | 普通服务商 | [JSAPI](https://pay.weixin.qq.com/doc/v3/partner/4012757938.md)、[小程序](https://pay.weixin.qq.com/doc/v3/partner/4012758246.md) |
| `v3.partner.combineTransaction.native` | 普通服务商 | [Native](https://pay.weixin.qq.com/doc/v3/partner/4012758240.md) |
| `v3.partner.combineTransactions.close` | 普通服务商 | [关单](https://pay.weixin.qq.com/doc/v3/partner/4013462171.md) |
| `v3.partner.ecommerce.combineTransaction.app` | 普通服务商、平台商户 | [APP](https://pay.weixin.qq.com/doc/v3/partner/4012760622.md) |
| `v3.partner.ecommerce.combineTransaction.h5` | 普通服务商、平台商户 | [H5](https://pay.weixin.qq.com/doc/v3/partner/4012760626.md) |
| `v3.partner.ecommerce.combineTransaction.jsapi` | 普通服务商、平台商户 | [JSAPI](https://pay.weixin.qq.com/doc/v3/partner/4012760615.md)、[小程序](https://pay.weixin.qq.com/doc/v3/partner/4012760633.md) |
| `v3.partner.ecommerce.combineTransaction.native` | 普通服务商、平台商户 | [Native](https://pay.weixin.qq.com/doc/v3/partner/4012760629.md) |
| `v3.partner.ecommerce.combineTransactions.close` | 普通服务商、平台商户 | [关单](https://pay.weixin.qq.com/doc/v3/partner/4012761093.md) |

普通服务商 JSAPI 和小程序合单仅允许一笔子单填写 `sub_appid`，同值重复也会拒绝。平台收付通的专页没有这条数量限制。每个子单的 `mchid` 由客户端注入。若 `sub_orders[i].sub_mchid` 与其相同，SDK 抛出带下标的 `RequestError`。直连合单允许发起方参与商品单，不应用该限制。实际受理关系、关单子单与原单的一致性由业务方核对，参见[服务商合单接入易错点](https://pay.wechatpay.cn/doc/v3/partner/4054257716)。

## 商家转账姓名

适用于普通商户 `/v3/fund-app/mch-transfer/transfer-bills` 及下列子路径。三个专页均要求金额达到 2,000 元时提供加密姓名。[商家转账常见问题](https://pay.weixin.qq.com/doc/v3/merchant/4013778940.md)对商家转账统一说明低于 0.3 元禁填姓名，未列授权转账例外。三种请求均按分判断，低于 30 分禁填，30 至 199999 分可选，达到 200000 分必填。旧批次转账继续使用[原有批次约束](https://pay.weixin.qq.com/doc/v3/merchant/4012458841.md)。

| 操作 ID | 官方专页 | HTTP 200 应答 |
| --- | --- | --- |
| `v3.transfers.create` | [发起转账](https://pay.weixin.qq.com/doc/v3/merchant/4012716434.md) | `TransferCreateResponse` |
| `v3.transfers.createWithAuthorization` | [发起转账并完成免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4014399293.md) | `TransferCreateWithAuthorizationResponse` |
| `v3.transfers.createAuthorized` | [用户授权后转账](https://pay.weixin.qq.com/doc/v3/merchant/4014399371.md) | `AuthorizedTransfer` |

转账受理后仍需核对最终状态。请求超时或验签失败时先按原商户单号查单。

## 下单商品详情

下列 12 个操作共用 `OrderDetail`。各专页均规定去掉多余空格和换行后，整个 `detail` 对象最长 6144 字节。按最终请求使用的紧凑 UTF-8 JSON 编码计数，保留字符串内部的空格与转义字符，计入对象花括号。正文一次编码，签名和发送复用同一份字节。

| 操作 ID | 支持身份 | 官方专页 |
| --- | --- | --- |
| `v3.transaction.app` | 直连 | [APP](https://pay.weixin.qq.com/doc/v3/merchant/4013070347.md) |
| `v3.transaction.h5` | 直连 | [H5](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md) |
| `v3.transaction.jsapi` | 直连 | [JSAPI](https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md)、[小程序](https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md) |
| `v3.transaction.native` | 直连 | [Native](https://pay.weixin.qq.com/doc/v3/merchant/4012791877.md) |
| `v3.partner.transaction.app` | 普通服务商 | [APP](https://pay.weixin.qq.com/doc/v3/partner/4013080231.md) |
| `v3.partner.transaction.h5` | 普通服务商 | [H5](https://pay.weixin.qq.com/doc/v3/partner/4012738604.md) |
| `v3.partner.transaction.jsapi` | 普通服务商 | [JSAPI](https://pay.weixin.qq.com/doc/v3/partner/4012738519.md)、[小程序](https://pay.weixin.qq.com/doc/v3/partner/4012759974.md) |
| `v3.partner.transaction.native` | 普通服务商 | [Native](https://pay.weixin.qq.com/doc/v3/partner/4012738659.md) |
| `v3.partner.ecommerce.transaction.app` | 平台商户 | [APP](https://pay.weixin.qq.com/doc/v3/partner/4012714669.md) |
| `v3.partner.ecommerce.transaction.h5` | 平台商户 | [H5](https://pay.weixin.qq.com/doc/v3/partner/4012714759.md) |
| `v3.partner.ecommerce.transaction.jsapi` | 平台商户 | [JSAPI](https://pay.weixin.qq.com/doc/v3/partner/4012714678.md)、[小程序](https://pay.weixin.qq.com/doc/v3/partner/4012714911.md) |
| `v3.partner.ecommerce.transaction.native` | 平台商户 | [Native](https://pay.weixin.qq.com/doc/v3/partner/4012714902.md) |

直连使用 `/v3/pay/transactions/`，普通服务商和平台商户使用 `/v3/pay/partner/transactions/`。各渠道 HTTP 200 的预支付标识或链接与对应渠道的合单下单应答一致。

## 商品券核销

普通服务商调用 `v3.partner.marketing.productCoupons.users.use`，路径为 `/v3/marketing/partner/product-coupon/users/{openid}/coupons/{coupon_code}/use`，HTTP 200 返回 `ProductUserCoupon`。参见[单券核销](https://pay.weixin.qq.com/doc/v3/partner/4015781608.md)和[多次优惠券核销](https://pay.weixin.qq.com/doc/v3/partner/4016435636.md)。

- 外层只能有一种订单信息。支付订单至少传 `transaction_id` 或 `out_trade_no`，支付分订单至少传 `order_id` 或 `out_order_no`。允许同一订单的两个标识并存，二者是否确实指向同一笔订单由业务方核对。
- 提供商户侧单号时必须同时传 `mchid`。直连原单只需下单商户号。服务商原单还应传 `sub_mchid`。若 `mchid` 是当前签名服务商号，SDK 强制要求子商户号，且父子号必须不同。核销方与下单方不同时，SDK 无法单凭商户号推断原订单模式，业务方仍须核对受理关系。

## 加密字段迁移

对照各操作契约的 `url` 和原字段保护逻辑，按[微信支付公钥加密敏感字段](https://pay.weixin.qq.com/doc/v3/merchant/4013053257.md)保留 43 个操作的 115 条有效请求路径。操作 ID 与路径表见 [protection.json](../spec/protection.json)，每个操作的来源仍在对应的 [spec](../spec/) 记录中。此次只迁移既有加密范围，不对未标明加密的扩展字段作推断。例如[开户意愿确认](https://pay.weixin.qq.com/doc/v3/partner/4012722388.md)中 `contact_info.id_card_number` 延续加密处理。

生成时[验证操作 ID 和字段路径](../tools/protection.py)，每个数组层级必须有 `[]`，末级必须是字符串字段。测试按[独立报文](../tests/fixtures/routes.jsonl)与[补充字段清单](../tests/fixtures/v3-request-checks.json)求差，覆盖未在原始样例中出现的可选字段。运行 `uv run --locked python -m pytest -W error -q tests/test_v3_requests.py tests/test_v3.py` 验证同步、异步、拒绝时零发送以及签名与请求字节的一致性。
