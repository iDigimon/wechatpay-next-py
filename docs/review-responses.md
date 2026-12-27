# V3 应答字段与金额核对

## 原有标识核对范围

2026-12-27（北京时间）在线复核了 [应答绑定清单](../spec/response-bindings.json) 所列的 244 个操作。清单逐项记录稳定操作 ID、商户或合作伙伴专页 ID、应答字段路径和请求来源。访问地址为 `https://pay.weixin.qq.com/doc/v3/{doc}.md`，完整地址也可按操作查阅 [API 索引](../API.md) 或对应的 B 系列及场景契约。原始契约中的核对日期继续保留。

原清单有 71 个普通商户操作和 173 个合作伙伴操作，按方法计有 120 个 GET、118 个 POST 和 6 个 PATCH。对照官方专页的支持商户、方法、路径、认证头、成功状态和相关字段表，核实涉及的请求和应答字段。均保留既有商户签名、平台验签和 HTTP 200 成功策略。对账单下载等特殊应答没有新增规则。其他业务参数和线上权限不在核实范围内。

## 各类标识如何比较

[生成工具](../tools/response_bindings.py) 按操作 ID 校验清单与已展开的请求、响应结构。绑定方向为应答字段路径到请求字段路径，`@mch_id`、`@app_id` 指向客户端身份。对象使用点号分层，应答中的 `[]` 表示逐项核对。请求和响应路径均使用报文键，禁止在任意层级写入模型的可选标记 `?`。枚举回显的两端声明必须一致。必返字段的存在性由响应模型校验。可选应答字段只在出现时比较，未传的请求标识或未配置的应用号不提供比较依据。识别到的常规商户和订单字段继续保留扩展字段检查，其他新增字段保留原值。

- [按微信批次单号查询](https://pay.wechatpay.cn/doc/v3/merchant/4012458868) 和 [按商家批次单号查询](https://pay.wechatpay.cn/doc/v3/merchant/4012458877) 的 `transfer_batch` 内校验商户号、已配置的 AppID 和当前查询标识。批次明细同时核对批次号与明细号。
- [查询特约商户限制](https://pay.wechatpay.cn/doc/v3/partner/4012803072) 返回的 `mchid` 对应请求中的 `sub_mchid`。[注销后提现](https://pay.wechatpay.cn/doc/v3/partner/4012778400) 沿用响应里的 `withdrawl_apply` 原始拼写。
- [平台进件申请查询](https://pay.wechatpay.cn/doc/v3/partner/4012691469) 等接口中的数字型规则由生成器识别。仅两侧都声明相同整数 ID 规则时，允许规范十进制字符串与整数等值。文本单号保留全部字符，包括前导零。
- [查询停车场信息](https://pay.wechatpay.cn/doc/v3/partner/4023070758) 同时传两个编号时，微信停车场编号优先。应答表将编号列为选填，字段说明明确查询成功时返回，因此成功应答模型继续要求两个编号。
- [直连查单](https://pay.wechatpay.cn/doc/v3/merchant/4012791859) 和 [服务商查单](https://pay.wechatpay.cn/doc/v3/partner/4012739008) 的金额为可省略对象。嵌套对象出现时拒绝显式 JSON `null`，由 SDK 抛出 `ResponseError`。已付款交易仍要求有效的总金额、币种和微信订单号。

## 合单查询与写操作复核

2026-12-27（北京时间）重新在线核对下列 2 个 GET 和 17 个 POST 的身份、方法、路径、认证、成功状态、请求与响应字段。均在原清单中，沿用商户签名、平台验签与 HTTP 200。表中操作 ID 前缀与后缀合并后可在[应答绑定清单](../spec/response-bindings.json)查到各自的专页和字段。其他操作沿用原核对记录。

两种合单查询均核对 `combine_out_trade_no`、`combine_mchid` 及客户端已配置的 `combine_appid`。

- [普通服务商合单查询](https://pay.wechatpay.cn/doc/v3/partner/4013462164) `v3.partner.combineTransactions.get` 还要求每笔 `sub_orders[].mchid` 等于当前服务商号。
- [平台合单查询](https://pay.wechatpay.cn/doc/v3/partner/4012761049) `v3.partner.ecommerce.combineTransactions.get` 的商品单商户号须与发起方 AppID 有绑定关系。SDK 不要求该商户号等于合单发起方商户号，也无法从查询应答验证绑定关系。应用应逐笔核对本地商品单号、商户号、子商户号、金额、币种及交易状态，确认无遗漏或重复。

下列前缀分别接 `.profitSharing.create` 和 `.profitSharing.returns.create`。请求分账核对接收方明细，分账回退核对 `amount`。

| 操作 ID 前缀 | 官方专页与身份 | 接收方账号和分账单状态 |
| --- | --- | --- |
| `v3` | 直连[分账](https://pay.wechatpay.cn/doc/v3/merchant/4012524936)和[回退](https://pay.wechatpay.cn/doc/v3/merchant/4012525287) | `account`、`state` |
| `v3.partner` | 普通服务商[分账](https://pay.wechatpay.cn/doc/v3/partner/4012690683)和[回退](https://pay.wechatpay.cn/doc/v3/partner/4012466854) | `account`、`state` |
| `v3.partner.ecommerce` | 平台商户[分账](https://pay.wechatpay.cn/doc/v3/partner/4012691594)和[回退](https://pay.wechatpay.cn/doc/v3/partner/4012477737) | `receiver_account`、`status` |
| `v3.partner.brand` | 普通服务商的品牌[分账](https://pay.wechatpay.cn/doc/v3/partner/4012692975)和[回退](https://pay.wechatpay.cn/doc/v3/partner/4012467097) | `account`、`status` |

分账按接收方类型与账号匹配金额，允许换序，拒绝重复或未请求的接收方。`FINISHED` 要求所有接收方都有明细且无 `PENDING`。已关闭的明细仍需逐笔处理。处理中或可选状态缺失时仅核对已返回的明细。查询和解冻没有请求接收方列表，仍会核对已返回的明细号不重复、终态无待处理项。

| 操作 ID | 官方专页与身份 | 与请求核对的字段 |
| --- | --- | --- |
| `v3.partner.ecommerce.subsidies.create`、`.return` | 普通服务商[补差](https://pay.wechatpay.cn/doc/v3/partner/4012477631)和[退补差](https://pay.wechatpay.cn/doc/v3/partner/4012477636) | `amount` |
| `v3.partner.ecommerce.overseas.create` | 平台商户[资金出境](https://pay.wechatpay.cn/doc/v3/partner/4012476113) | `amount`、`foreign_currency` |
| `v3.payScore.orders.complete`、`.modify` | 直连[完结订单](https://pay.wechatpay.cn/doc/v3/merchant/4012587955)和[修改金额](https://pay.wechatpay.cn/doc/v3/merchant/4012587957) | `total_amount`，包括零元 |
| `v3.parking.orders.create`、`v3.partner.parking.orders.create` | [直连](https://pay.wechatpay.cn/doc/v3/merchant/4012534352)和[普通服务商](https://pay.wechatpay.cn/doc/v3/partner/4012534427)停车扣费 | `amount.total` |
| `v3.medical.orders.create`、`v3.partner.medical.orders.create` | [直连](https://pay.wechatpay.cn/doc/v3/merchant/4016781466)和[普通服务商、银行或支付机构](https://pay.wechatpay.cn/doc/v3/partner/4012503131)医保下单 | `total_fee` 及双方提供的五项费用分量 |

金额按整数比对，不套用数字标识的字符串转换。医保费用分量为 `wechat_pay_cash_fee`、`med_ins_cash_fee`、`med_ins_gov_fee`、`med_ins_self_fee`、`med_ins_other_fee`。两端仅比较双方都提供的可选金额。应答不一致时抛出 `ResponseError`，需按原单号查证受理状态。

## 退款和批次

[平台退款申请](https://pay.wechatpay.cn/doc/v3/partner/4012476892)、按 [微信退款单号](https://pay.wechatpay.cn/doc/v3/partner/4012476908) 或 [商户退款单号](https://pay.wechatpay.cn/doc/v3/partner/4012476911) 查询和 [异常退款处理](https://pay.wechatpay.cn/doc/v3/partner/4015181616) 共用平台退款金额结构。用户退款及垫付金额分别不能超过退款额，用户所得与优惠退款之和不能超过退款额。优惠明细中单券的退款不能超过面额，累计不得超过可用的优惠退款金额。可选明细缺失时不推断其数值。出资账户列表存在时检查账户唯一性与合计金额，请求也指定账户时按账户比对，顺序不影响结果。申请中选择允许平台垫付不代表实际出资方，不能强制比较 `refund_account`。

平台退款申请的受理应答未声明 `status`、`success_time` 和 `amount.total`。若收到这些扩展字段，SDK 原样保留，不能据此认定退款成功。查询应答已声明退款状态，仍须校验成功时间与状态一致。

批次的已知统计不能超过总金额、总笔数。仅在 `FINISHED` 且成功和失败两项统计齐全时才要求各自的合计等于批次总值。对应结果同时出现笔数与金额时核对零值是否一致。处理中允许进度变化，已完成查询允许省略可选统计。回调保留原有完整性要求。商户仍须核对本地订单、最终状态和幂等入账。

## 查询与申请结果的一致性

2026-12-27 对以下专页核对产品、身份、字段和状态。沿用各操作契约记录的请求路径、签名和成功状态。申请使用 POST，查询使用 GET，均验签后再核对 HTTP 200 的业务应答。金额单位为分，未提供的可选统计不会补作零值来认定完结。

- `v3.partner.transactions` 和 `v3.partner.ecommerce.transactions` 的 `.getByTransactionId`、`.getByOutTradeNo` 对 `payer.sp_openid` 与 `payer.sub_openid` 分别校验非空和 128 字符上限，返回后者时必须有对应的 `sub_appid`。见服务商的[微信单号](https://pay.wechatpay.cn/doc/v3/partner/4012738964)、[商户单号](https://pay.wechatpay.cn/doc/v3/partner/4012739008)和平台的[微信单号](https://pay.wechatpay.cn/doc/v3/partner/4012760565)、[商户单号](https://pay.wechatpay.cn/doc/v3/partner/4012760568)。
- `v3.partner.ecommerce.combineTransaction.jsapi` [平台合单下单](https://pay.wechatpay.cn/doc/v3/partner/4012760615)由 SDK 注入签名商户号。平台[支付通知](https://pay.wechatpay.cn/doc/v3/partner/4012237246)按相同范围核对，跨商户绑定需另行核实，不会据查询结果放宽通知归属。
- `.profitSharing.get` 沿用上表四个前缀，分别对照[直连](https://pay.wechatpay.cn/doc/v3/merchant/4012525210)、[普通服务商](https://pay.wechatpay.cn/doc/v3/partner/4012466850)、[平台](https://pay.wechatpay.cn/doc/v3/partner/4012477734)和[品牌](https://pay.wechatpay.cn/doc/v3/partner/4012467002)。`.profitSharing.unfreeze` 在[直连](https://pay.wechatpay.cn/doc/v3/merchant/4012526374)和[服务商](https://pay.wechatpay.cn/doc/v3/partner/4012466860)返回相同明细结构。查询不推断应有接收方数量。
- `v3.partner.ecommerce.balances.subMerchants.get` [实时余额](https://pay.wechatpay.cn/doc/v3/partner/4012476690)和 `.dayEnd` [日终余额](https://pay.wechatpay.cn/doc/v3/partner/4012476693)仅在双方都提供 `account_type` 时比较。支付分 `.payScore.orders.create` 同理核对风险金名称和金额，见[直连](https://pay.wechatpay.cn/doc/v3/merchant/4012587900)和[服务商](https://pay.wechatpay.cn/doc/v3/partner/4013138534)。
- `v3.partner.ecommerce.overseas.create` 及 `.get` 的[实际出境金额](https://pay.wechatpay.cn/doc/v3/partner/4012476127)不得超过申请额。平台承担手续费或手续费账户付费时应等于申请额。二级商户非收支分离时可扣除手续费。承担方或费额不完整时只排除能确定的矛盾。
- `v3.parking.orders` 和 `v3.partner.parking.orders` 的 `.create`、`.get` 核对已知实付和折扣之和不超过总额。见[直连受理](https://pay.wechatpay.cn/doc/v3/merchant/4012534352)、[直连查询](https://pay.wechatpay.cn/doc/v3/merchant/4012534308)、[服务商受理](https://pay.wechatpay.cn/doc/v3/partner/4012534427)和[服务商查询](https://pay.wechatpay.cn/doc/v3/partner/4012534441)。
- `v3.medical.orders`、`v3.partner.medical.orders` 的 `.create` 比对支付类型及双方提供的加收和减免明细，允许换序。与 `.getByMixTradeNo`、`.getByOutTradeNo` 以及通知共用总额计算。医保统筹、个账和其他支付合计加微信实付及减免应等于总额。涉及医保时，医保三项加结算自费额与补充费用也应等于总额。见直连[混合单号](https://pay.wechatpay.cn/doc/v3/merchant/4016781479)、[商户单号](https://pay.wechatpay.cn/doc/v3/merchant/4016781490)和合作伙伴[混合单号](https://pay.wechatpay.cn/doc/v3/partner/4012503155)、[机构单号](https://pay.wechatpay.cn/doc/v3/partner/4012503286)。

## 离线回归

[应答测试](../tests/test_v3_responses.py) 从独立请求、成功报文和[补充向量](../tests/fixtures/v3-response-checks.json)推导期望集合，逐项与生成清单求差。覆盖 467 组标识、26 组金额或币种、6 组枚举，共 499 组字段，另有 4 种分账明细绑定。标识中 102 组为 GET 路径与同名顶层应答的比较。每次替换单个合成字段后，用临时平台密钥重新签名，双端通过 MockTransport 验证应答处理。另测可选对象、编号优先级、扩展字段、批次和退款金额边界。未进行真实商户联调。
