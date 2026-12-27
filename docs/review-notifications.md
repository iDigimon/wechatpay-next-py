# 医保支付调起与支付分订单核对

2026-12-27（北京时间）在线核实下列微信支付官方专页，链接中的数字为文档 ID。保留[医保](../spec/B19.jsonl)、[支付分](../spec/B18.jsonl)和[通知](../spec/callback_contracts.jsonl)中原先的核实日期。服务端请求继续使用 V3 商户签名，按真实应答字节验签。以下核对使用合成报文、临时密钥和 MockTransport，未向微信发起交易。

## 医保自费混合支付

| 身份 | 下单 | 小程序 | JSAPI |
| --- | --- | --- | --- |
| 普通商户 | [4016781466](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md) | [4016781545](https://pay.weixin.qq.com/doc/v3/merchant/4016781545.md) | [4016781549](https://pay.weixin.qq.com/doc/v3/merchant/4016781549.md) |
| 普通服务商、银行和支付机构 | [4012503131](https://pay.weixin.qq.com/doc/v3/partner/4012503131.md) | [4012166993](https://pay.weixin.qq.com/doc/v3/partner/4012166993.md) | [4012809233](https://pay.weixin.qq.com/doc/v3/partner/4012809233.md) |
| [间连医保指引](https://pay.weixin.qq.com/doc/v3/partner/4016824703.md)列出的合作伙伴流程 | [4018300080](https://pay.weixin.qq.com/doc/v3/partner/4018300080.md) | [4018300079](https://pay.weixin.qq.com/doc/v3/partner/4018300079.md) | [4018300083](https://pay.weixin.qq.com/doc/v3/partner/4018300083.md) |

`v3.medical.orders.create` 和 `v3.partner.medical.orders.create` 均调用 `POST /v3/med-ins/orders`，成功返回 HTTP 200。仅这两个操作的已验签待支付原对象可用于同一客户端的 `frontend.medical_payment`。签名取自下单时使用的商户身份，按 `openid` 或 `sub_openid` 选取 `appid` 或 `sub_appid`。自费预支付标识来自该次下单的请求，响应若返回该标识必须一致。纯医保无自费签名。调用方应保证预支付标识有效且对应同笔交易，最终状态以混合订单查单或已核实的通知为准。

[调起测试](../tests/test_frontend.py)覆盖同步和异步下单、两种渠道的商户公钥验签、纯医保、应答省略预支付标识及跨客户端、查询结果、复制和篡改拒绝。银行和支付机构的普通支付调起权限保持不变。已有签名仍可交给独立的 `frontend.medical_payment_launch` 做格式校验与组装。未验证线上商户资质、获取自费预支付标识的流程或微信客户端实际调起。

## 支付分

普通商户使用 `v3.payScore.orders.*`，基础路径为 `/v3/payscore/serviceorder`。普通服务商使用 `v3.partner.payScore.orders.*`，基础路径为 `/v3/payscore/partner/serviceorder`。下表的后缀直接拼接到相应基础路径。

| 操作或事件 | 方法与后缀 | 普通商户 | 普通服务商 |
| --- | --- | --- | --- |
| `create` | POST | [4012587900](https://pay.weixin.qq.com/doc/v3/merchant/4012587900.md) · 200 | [4013138534](https://pay.weixin.qq.com/doc/v3/partner/4013138534.md) · 200 |
| `get` | GET | [4012587902](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) · 200 | [4013138559](https://pay.weixin.qq.com/doc/v3/partner/4013138559.md) · 200 |
| `complete` | POST `/{out_order_no}/complete` | [4012587955](https://pay.weixin.qq.com/doc/v3/merchant/4012587955.md) · 200 | [4013138598](https://pay.weixin.qq.com/doc/v3/partner/4013138598.md) · 204 |
| `modify` | POST `/{out_order_no}/modify` | [4012587957](https://pay.weixin.qq.com/doc/v3/merchant/4012587957.md) · 200 | [4013138819](https://pay.weixin.qq.com/doc/v3/partner/4013138819.md) · 204 |
| `sync` 应答 | POST `/{out_order_no}/sync` | [4012587962](https://pay.weixin.qq.com/doc/v3/merchant/4012587962.md) · 200 | [4013138975](https://pay.weixin.qq.com/doc/v3/partner/4013138975.md) · 204 |
| `PAYSCORE.USER_CONFIRM` | POST 商户回调地址 | [4012587953](https://pay.weixin.qq.com/doc/v3/merchant/4012587953.md) | [4012586137](https://pay.weixin.qq.com/doc/v3/partner/4012586137.md) |
| `PAYSCORE.USER_PAID` | POST 商户回调地址 | [4012587960](https://pay.weixin.qq.com/doc/v3/merchant/4012587960.md) | [4012586136](https://pay.weixin.qq.com/doc/v3/partner/4012586136.md) |

- [直连明细说明](https://pay.weixin.qq.com/doc/v3/merchant/4012587259.md)及[服务商行业说明](https://pay.weixin.qq.com/doc/v3/partner/4012586150.md)要求后付费明细传入时为 1 至 100 条。优惠项目至多 30 条，已给出的名称不能重复。单项数量为 1 至 100。改价按完结规则处理。创单时的风险名称和金额按[应答绑定清单](../spec/response-bindings.json)核对。
- 后付费项目金额之和减去优惠金额之和应等于最终收款额，单位为分。每行金额已是小计，数量仅作展示。仅含计费说明、使用时长或缺失可选金额时，不将缺失值当作零。直连完结和改价应答省略一组明细时，可用同一请求中的明细核对。查单和同步应答未返回优惠列表，或部分优惠未给出金额时，只用已知费用合计减去已知优惠作为收款上限。
- 依照[状态流转及风险模式](https://pay.weixin.qq.com/doc/v3/merchant/4012587166.md)，待支付时已收为零，已支付时待收为零。比较可确定的订单总额、收款总额、相应的待收或已收金额，实收明细之和不得超过已收额。先免模式的收款不能超过风险金额，先享模式的预估额不作为上限。
- 通知先验签再解密。直连确认要求 `state_description=USER_CONFIRM`，直连收款要求 `notify_url`。服务商保留相应字段的可选性。两端收款通知的 `DONE` 状态均不带确认说明。服务商查单及两种通知若有 `sub_openid` 必须有 `sub_appid`。处理成功可应答 200 或 204，SDK 沿用 204。
- 零元订单可不含收款对象。收款通知缺少该对象时，SDK 要求顶层总额明确为零，并核对可计算的明细。两者均缺时无法确认收款，维持拒绝并建议查单。查询应答中的可选金额仍可省略。

回归覆盖见[支付分请求与应答](../tests/test_pay_score.py)、[独立应答绑定检查](../tests/test_v3_responses.py)和[签名通知测试](../tests/test_callback.py)。
