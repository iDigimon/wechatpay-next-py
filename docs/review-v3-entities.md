# V3 业务实体迁移核对

2026-12-27 以[操作索引](../API.md)列出的稳定 ID 和官方主来源为准，逐项读取 446 份微信支付专页的 Markdown 版本。保留原契约的历史核对日期。此次复核针对入口迁移，V3 的请求路径、签名字节、请求和响应模型、账户权限与重试策略保持原有定义。

## 核对方法和结果

- 比较官方页面列出的请求方法和路径模板。446 项均能匹配，含普通商户 129 项和合作伙伴 317 项。按角色、方法、路径归类可见 20 组同路径的多产品操作，退款等场景依靠目录区分。按稳定 ID 对照[独立契约](../tests/fixtures/contracts.jsonl)与[业务入口](../tests/fixtures/v3-entities.json)，不按 URL 合并。
- 445 份页面的支持商户集合及 Authorization 声明可直接比对。普通服务商、平台商户、渠道商、银行、支付机构和清算机构分别对应原有六个权限值。例外是 [预扣费通知](https://pay.weixin.qq.com/doc/v2/merchant/4011987402.md) `v3.papay.notify`。该页在 V2 普通商户目录，采用旧版参数表，明确列出直连商户号、应用 ID、协议 ID、预计扣费金额及可选扣费持续时间。请求为 V3 POST，成功响应 204。沿用 V3 鉴权及验签，未据页面缺少通用头表开放其他身份。
- 对照应答说明或成功示例中的状态码。402 项返回 200，6 项返回 202，38 项返回 204。按既有契约，440 项校验平台签名，4 项代金券明细和 2 项投诉图片按专用规则处理。接收空响应仍需校验签名。受理不表示交易完成。
- 比较请求和应答参数表的顶层字段。区分 HTTP 头、身份注入、互斥标识和配对字段、上传的 meta 和文件、流式响应与 API 返回模型。分账的个人接收方按条件使用客户端的 app_id。商圈接口中的子商户字段仅限相应服务商场景。上传页的字段说明与普通 JSON 接口分开核对。
- 依据[独立样例](../tests/fixtures/routes.jsonl)逐项校验实际发出的签名原文、请求字段、成功和失败结果。另查 24 项文件来源与六种下载授权，拒绝替换原始结果、跨客户端或跨产品下载。

## 需要与产品签约范围一并确认的差异

下列项目是已有协议模型的覆盖边界。此次只调整入口，没有放宽未声明的请求字段，也没有依据单一页面收窄共享响应模型。

| 操作 | 官方资料与当前模型 |
| --- | --- |
| `v3.marketing.favor.stocks.create`、`v3.marketing.favor.coupons.send` 及合作伙伴对应项 | [创建批次](https://pay.weixin.qq.com/doc/v3/merchant/4012534633.md)的 `ext_info` 和[指定面额发券](https://pay.weixin.qq.com/doc/v3/merchant/4012463767.md)的 `coupon_value`、`coupon_minimum` 属于可选扩展，现有请求未开放。 |
| `v3.marketing.busiFavor.stocks.create` 及合作伙伴对应项 | [商家券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012534855.md)中的 `subsidy` 标注暂未开放，继续拒绝。 |
| `v3.partner.brand.members.cards.create` | [创建会员卡](https://pay.weixin.qq.com/doc/v3/partner/4015336970.md)列出可选的 `balance_information` 和 `purchase_information`，暂未作为新请求参数开放。 |
| `v3.partner.mobilePlus.contracts.terminate` | [高速解约](https://pay.weixin.qq.com/doc/v3/partner/4070039492.md)列出可选的 `sub_openid`，保留原已支持的身份组合。 |
| `v3.partner.marketing.productCoupons.create`、`users.send`、`users.deactivate` | [多次优惠场景](https://pay.weixin.qq.com/doc/v3/partner/4016434630.md)另列 `stock_bundle` 和 `progressive_bundle_usage_info`。共用模型保留关联的可选字段，普通发放和失效操作不必返回多次优惠详情。 |

本次比对未对每一个嵌套字段的全部条件组合重新建模，也未验证线上角色授权、密钥配置或真实交易。更多入口见 [V2 复核记录](review-v2.md) 和 [x402 复核记录](review-x402.md)。
