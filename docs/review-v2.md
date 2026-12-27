# V2 接口复核记录

2026-12-27 在线核对微信支付 V2 的身份、接口地址、请求字段、证书和响应约定。[普通商户契约](../spec/v2.jsonl)列出 44 项正式操作，其中 32 项也有[服务商契约](../spec/v2-partner.jsonl)。[仿真契约](../spec/v2-sandbox.json)单列 4 项。核对时以角色和稳定操作 ID 的组合区分 80 个入口，同步和异步共用契约。[回归测试](../tests/test_v2.py)仅使用合成报文和模拟传输，未发起真实交易，未验证具体商户的开通状态。

## 客户端与连接

普通商户、服务商、仿真分别使用 `v2.Client`、`v2.PartnerClient`、`v2.SandboxClient`。同一实例可以绑定 `v2.api` 和 `v2.aio_api` 下的同角色业务类。两端共用凭据和本客户端获得的原始响应授权，不能跨客户端使用银行卡公钥或红包凭据。

普通同步、普通异步、双向 TLS 同步、双向 TLS 异步各自按需创建连接池。配置 `certificate` 时两端共用同一份已加载的证书配置。改用外部证书连接时，按使用方式分别注入 `certificate_client`、`async_certificate_client`，缺少对应连接时拒绝请求。证书连接不能与普通连接共用，也不能与证书路径同时配置。

同步上下文拒绝异步请求。混用两种业务类时使用 `async with`，或在发起异步请求的同一事件循环中调用 `await client.aclose()`。关闭只释放 SDK 自建的连接池。

## 服务商资格与身份字段

[服务商目录](https://pay.weixin.qq.com/doc/v2/partner/llms.txt)共 167 个文档 ID。[目录快照](../tests/fixtures/v2-partner-catalog.json)记录 32 个固定接口页面、4 个通知页面、4 个调起页面。固定接口页面中，31 页为主要来源，另有[交易保障](https://pay.weixin.qq.com/doc/v2/partner/4011936651.md)补充单笔上报规则。[刷脸终端凭证](https://pay.wechatpay.cn/wiki/doc/wxfacepay/develop/android/facepay.html)由两种角色共用目录外专页，服务商模式下 SDK 要求指定子商户以核对签名响应。

服务商使用自己的应用 ID、商户号及 APIv2 密钥。是否指定子商户、是否需要双向证书、是否可调用该操作分别核对。业务类校验客户端类型，请求层再次检查角色和操作。下表的数量按服务商操作计。

| 子商户号规则 | 数量 | 已核实的例外与约束 |
| --- | ---: | --- |
| 必填 | 26 | [查单](https://pay.weixin.qq.com/doc/v2/partner/4012202507.md)、[关单](https://pay.weixin.qq.com/doc/v2/partner/4011936646.md)逐次指定子商户。[发放普通红包](https://pay.weixin.qq.com/doc/v2/partner/4011983137.md)还需 `msgappid` 和双向证书 |
| 可选 | 1 | [下载交易账单](https://pay.weixin.qq.com/doc/v2/partner/4011941628.md)允许不指定子商户。提供 `sub_appid` 时，SDK 要求一并提供子商户号 |
| 不接受 | 3 | [资金账单](https://pay.weixin.qq.com/doc/v2/partner/4012181559.md)、[红包记录](https://pay.weixin.qq.com/doc/v2/partner/4011983160.md)、[订单剩余待分金额](https://pay.weixin.qq.com/doc/v2/partner/4011985079.md)均使用服务商身份 |
| 二选一 | 2 | [添加](https://pay.weixin.qq.com/doc/v2/partner/4011984782.md)和[删除](https://pay.weixin.qq.com/doc/v2/partner/4011984847.md)分账接收方选择子商户号或品牌主商户号。品牌主分账需开通对应能力 |

[单次分账](https://pay.weixin.qq.com/doc/v2/partner/4011984565.md)禁止出资子商户接收该笔分账，[多次分账](https://pay.weixin.qq.com/doc/v2/partner/4011984646.md)允许。增删接收方的返回表仅列出子商户号，未说明品牌主分支如何回传身份。SDK 要求品牌主分支返回的签名报文带有匹配的 `brand_mch_id`。缺失或仅返回其他子商户号时拒绝，待实际联调确认。

[APP 预签约](https://pay.weixin.qq.com/doc/v2/partner/4011988366.md)、[H5 签约](https://pay.weixin.qq.com/doc/v2/partner/4011988368.md)、[申请扣款](https://pay.weixin.qq.com/doc/v2/partner/4011988372.md)和[查询签约关系](https://pay.weixin.qq.com/doc/v2/partner/4011988379.md)使用含 `partner` 的专用路径。[申请解约](https://pay.weixin.qq.com/doc/v2/partner/4011988374.md)仍使用 `/papay/deletecontract`。H5 签约按已有字段范围开放，未收录额外的设备、联系方式等可选字段。两种 H5 签约路径均可使用日志过滤器隐藏查询串。

[APP 支付](https://pay.weixin.qq.com/doc/v2/partner/4011941437.md)以子商户号作为 `partnerid`。[JSAPI](https://pay.weixin.qq.com/doc/v2/partner/4011936643.md)和[小程序](https://pay.weixin.qq.com/doc/v2/partner/4011983201.md)使用与下单一致的应用身份。[APP 签约](https://pay.weixin.qq.com/doc/v2/partner/4016049199.md)调起前复核预签约响应签名及预期子商户身份，旧版入口仅限仍获授权的存量模板。服务商客户端处理[支付](https://pay.weixin.qq.com/doc/v2/partner/4011936650.md)、[退款](https://pay.weixin.qq.com/doc/v2/partner/4011936652.md)、[代扣](https://pay.weixin.qq.com/doc/v2/partner/4011988376.md)和[签解约](https://pay.weixin.qq.com/doc/v2/partner/4011988378.md)通知时均需预先指定子商户号。

服务商普通支付查单、关单、付款码、撤销和普通退款查询的字段表未单列 `sign_type`。SDK 沿用现有可选算法规则，按[服务商签名说明](https://pay.weixin.qq.com/doc/v2/partner/4011985884.md)支持 MD5 和 HMAC-SHA256，按请求算法验签，未实测各专页对显式签名类型的兼容性。

服务商目录中的清关报关页 `4011985104` 本次返回公益 404 页面，无法核实服务商权限，不导出服务商报关入口。[查询最大分账比例](https://pay.weixin.qq.com/doc/v2/partner/4011985120.md)是现有操作集以外的独立接口，本次未新增。

## 分账响应

2026-12-27 分别核对普通商户和服务商的分账专页。下列操作均按 HMAC-SHA256 签名和验签，创建分账还需双向 TLS。两种身份的创建响应都带有 `appid`。SDK 按操作 ID 和身份选定明细格式，响应解码和 `parse_sharing_receivers` 共用同一规则。

| 操作 ID | 普通商户专页 | 服务商专页 | POST 路径 |
| --- | --- | --- | --- |
| `secapi.pay.profitSharing` | [单次分账](https://pay.weixin.qq.com/doc/v2/merchant/4011941670.md) | [单次分账](https://pay.weixin.qq.com/doc/v2/partner/4011984565.md) | `/secapi/pay/profitsharing` |
| `secapi.pay.multiProfitSharing` | [多次分账](https://pay.weixin.qq.com/doc/v2/merchant/4011983158.md) | [多次分账](https://pay.weixin.qq.com/doc/v2/partner/4011984646.md) | `/secapi/pay/multiprofitsharing` |
| `pay.profitSharingQuery` | [查询分账](https://pay.weixin.qq.com/doc/v2/merchant/4011983179.md) | [查询分账](https://pay.weixin.qq.com/doc/v2/partner/4011984717.md) | `/pay/profitsharingquery` |

普通商户创建分账的响应使用 `receiver_account` 和带时区的 RFC 3339 完成时间。服务商创建分账和两种身份的查询响应使用 `account` 和 14 位 `yyyyMMddHHmmss` 完成时间。解析助手统一提供 `account`，保留原始完成时间。创建响应按请求核对账号、金额和描述，完成状态还要核对接收方是否齐全。商户号类型的 `receiver_mchid` 与账号在部分文档示例中不一致，SDK 要求二者相同。处理结果不明时应按原单号查询。

## 账单、明细及本地处理

| 操作 ID | 官方专页 | 本次核对的约束 |
| --- | --- | --- |
| `pay.downloadFundFlow` | [下载资金账单](https://pay.wechatpay.cn/doc/v2/merchant/4011935220) | 商户使用双向 TLS、HMAC-SHA256 请求资金账单。成功返回文本或 GZIP，检查 SHA 摘要、表头和末两行的笔数与收支金额，失败仍走 XML 解析 |
| `pay.downloadBill` | [下载交易账单](https://pay.wechatpay.cn/doc/v2/merchant/4011939627) | 交易账单存在历史版本，保留原始下载行为。现行格式可使用独立的汇总校验 |
| `pay.unifiedOrder` | [普通商户统一下单](https://pay.wechatpay.cn/doc/v2/merchant/4011936530)、[服务商统一下单](https://pay.weixin.qq.com/doc/v2/partner/4011936644.md)、[单品优惠](https://pay.wechatpay.cn/doc/v2/partner/4011983265) | 普通商品详情上限为 6144 字节。订单原价及单价为整数分，数量为正整数。单品优惠要求版本号及规定的商品字段，允许示例中的空商品名称 |
| `pay.microPay` | [普通商户付款码支付](https://pay.wechatpay.cn/doc/v2/merchant/4011937125)、[服务商付款码支付](https://pay.weixin.qq.com/doc/v2/partner/4011941293.md)、[单品优惠](https://pay.wechatpay.cn/doc/v2/partner/4011983208) | 普通商品详情上限为 6000 字节。同样校验已提供的金额和数量，保留旧版商品详情的扩展字段 |
| `papay.h5EntrustWeb` | [H5 纯签约](https://pay.wechatpay.cn/doc/v2/merchant/4011987295) | GET 查询串涉及签名、签约号、用户账户和 IP。可选过滤器只处理 HTTPX 的日志记录 |
| `risk.getPublicKey`、`mmpaymkttransfers.sendMiniProgramHb` | [获取 RSA 公钥](https://pay.wechatpay.cn/doc/v2/merchant/4011941097)、[小程序红包](https://pay.wechatpay.cn/doc/v2/merchant/4011937425) | 均依赖双向 TLS。授权快照仍与本客户端的原始响应绑定，响应释放时一并清理 |

2026-12-27 复核统一下单和付款码支付。未指定 `version` 时，`detail` 接受原有对象和普通商品示例中的非空对象数组，也可传入对应的 JSON 文本。数组中的每组都需包含非空 `goods_detail`。指定 `version="1.0"` 的单品优惠仍要求对象，限制为 6000 字节。`scene_info` 等其他对象字段不接受数组。

下载资金账单时要求现行表头的 11 个字段，可保留额外列。逐行检查流水号、收支方向、金额和账户结余格式。独立的 `validate_bill` 仍支持只保留汇总必需列的历史导出文件。

资金账单专页未区分 GZIP 压缩前后的摘要范围。为兼容既有样例，SDK 要求唯一的 `Digest` 值匹配原始压缩字节或解压后的完整内容，并对解压后的每行做汇总校验。原始文件保持不变。未压缩时只计算一次摘要。此约定尚未在真实商户环境联调。

2026-12-27 核对[支付验收指引](https://pay.wechatpay.cn/doc/v2/merchant/4011984810)。仿真付款码支付 `xdc.apiV2Sandbox.pay.microPay` 和查单 `xdc.apiV2Sandbox.pay.orderQuery` 分别沿用正式接口的商品详情和商户订单号规则。

仿真取密钥操作 `xdc.apiV2GetSignKey.sign.getSignKey` 在同一客户端只能有一个进行中的请求。同步与异步的 `SignKeyAPI.initialize()` 共用该限制。失败或取消会释放获取资格，成功后另一端直接使用已有仿真密钥，重复初始化会被拒绝。见[并发回归](../tests/test_v2_sandbox.py)。

## 代扣订单与普通订单

2026-12-27 核对直连和服务商的委托代扣专页。两种身份均需已开通对应业务，服务商逐次传入 `sub_mch_id`，可传 `sub_appid`。下列操作使用 HTTPS POST 和 XML，按操作 ID 与身份选取契约。三个入口分别与普通支付共用请求路径，只有退款申请需要双向证书。

| 操作 ID | 直连专页 | 服务商专页 | 路径 | 允许的查询标识 |
| --- | --- | --- | --- | --- |
| `papay.orderQuery` | [查单](https://pay.weixin.qq.com/doc/v2/merchant/4011987538.md) | [查单](https://pay.weixin.qq.com/doc/v2/partner/4011988377.md) | `/pay/orderquery` | 商户或微信订单号二选一，不传 `version` |
| `papay.refund` | [申请退款](https://pay.weixin.qq.com/doc/v2/merchant/4011987741.md) | [申请退款](https://pay.weixin.qq.com/doc/v2/partner/4011988381.md) | `/secapi/pay/refund` | 商户或微信订单号二选一，另传商户退款单号和金额 |
| `papay.refundQuery` | [查询退款](https://pay.weixin.qq.com/doc/v2/merchant/4011987766.md) | [查询退款](https://pay.weixin.qq.com/doc/v2/partner/4011988382.md) | `/pay/refundquery` | 商户或微信侧的订单号、退款单号四选一 |

这三个操作的 `out_trade_no` 为 1 至 32 位，除普通支付的字符外还允许 `@`。新申请扣款 `pay.papPayApply` 仍按[直连](https://pay.weixin.qq.com/doc/v2/merchant/4011987377.md)和[服务商](https://pay.weixin.qq.com/doc/v2/partner/4011988372.md)的申请规则校验。收到 `ORDER_ACCEPTED` 时保留原单号查单，避免重发扣款。查单返回 `ACCEPT` 仍表示等待扣款，`SUCCESS` 时核对微信订单号、交易类型、支付时间和金额。申请退款成功仅表示受理，需另查退款状态。退款查询的字段表列出汇总金额，示例未返回该字段，SDK 校验已返回的汇总和当前页明细。

上述六份专页中，服务商代扣查单请求未列 `sign_type`，签名字段限定 32 位，SDK 按该表使用 MD5 并省略 `sign_type`。其余五份专页明确支持 MD5 和 HMAC-SHA256，默认 MD5。按请求使用的算法验签并核对商户、子商户和请求单号。通信或业务失败由 `V2APIError` 区分，签名缺失或错误不能按成功处理。

## 互斥标识

2026-12-27 复核下表中的普通支付查单、申请退款、查询退款和[直连关单](https://pay.weixin.qq.com/doc/v2/merchant/4011935216.md)，以及对应的[服务商查单](https://pay.weixin.qq.com/doc/v2/partner/4012202507.md)、[服务商申请退款](https://pay.weixin.qq.com/doc/v2/partner/4011941447.md)、[服务商查询退款](https://pay.weixin.qq.com/doc/v2/partner/4011941513.md)和[服务商关单](https://pay.weixin.qq.com/doc/v2/partner/4011936646.md)。`pay.orderQuery`、`secapi.pay.refund`、`pay.refundQuery` 和 `pay.closeOrder` 的 `out_trade_no` 只允许 6 至 32 位 ASCII 字母、数字、下划线、连字符、竖线和星号。`out_refund_no` 仍按退款单号单独校验。

以下接口沿用现有运行时的标识选择规则。个别官方页面同时列出多个字段的处理优先级。SDK 继续要求调用者显式选择一组，避免把互相矛盾的单号交给服务端。同步和异步类型重载及运行时校验使用同一组 `identifiers` 定义。

| 操作 ID | 官方专页 | 允许的组合 |
| --- | --- | --- |
| `pay.orderQuery`、`secapi.pay.reverse`、`secapi.pay.refund` | [查询订单](https://pay.wechatpay.cn/doc/v2/merchant/4011937320)、[撤销订单](https://pay.wechatpay.cn/doc/v2/merchant/4011937361)、[申请退款](https://pay.wechatpay.cn/doc/v2/merchant/4011937624) | 商户订单号或微信订单号 |
| `pay.refundQuery` | [查询退款](https://pay.wechatpay.cn/doc/v2/merchant/4011939577) | 商户或微信侧的订单号、退款单号四选一，另接受历史订单所需的微信订单号与微信退款单号组合 |
| `pay.profitSharingReturnQuery`、`secapi.pay.profitSharingReturn` | [查询分账回退](https://pay.wechatpay.cn/doc/v2/merchant/4011984233)、[申请分账回退](https://pay.wechatpay.cn/doc/v2/merchant/4011984166) | 微信分账单号或商户分账单号 |
| `papay.queryContract`、`papay.deleteContract` | [查询签约关系](https://pay.wechatpay.cn/doc/v2/merchant/4011987640)、[申请解约](https://pay.wechatpay.cn/doc/v2/merchant/4011987432) | 协议 ID，或模板 ID 与签约协议号一起提供 |
| `cgiBin.mch.customs.customDeclareQuery` | [查询报关](https://pay.wechatpay.cn/doc/v2/merchant/4011985273) | 商户或微信侧的订单号、子订单号四选一 |
| `cgiBin.mch.newCustoms.customDeclareRedeclare` | [重新报关](https://pay.wechatpay.cn/doc/v2/merchant/4011985318) | 商户订单号或微信订单号，子订单字段独立传入 |
| `xdc.apiV2Sandbox.pay.orderQuery`、`xdc.apiV2Sandbox.secapi.pay.reverse` | [付款码仿真验收](https://pay.wechatpay.cn/doc/v2/merchant/4011984810) | 模拟查单、撤销继承正式接口的单号组合，排除子商户字段 |

## 支付与退款对账

2026-12-27 复核以下专页。保留按角色声明的 HTTPS POST、XML 签名及证书策略。支付和退款在通信、签名与业务结果通过后再校验明细，金额单位为分。见[双端对账测试](../tests/test_v2_reconciliation.py)。

- `pay.profitSharingAddReceiver` 按[服务商添加分账接收方](https://pay.wechatpay.cn/doc/v2/partner/4011984782)区分出资身份。指定 `brand_mch_id` 时采用品牌主的六种关系，包含 `PLATFORM` 和 `OTHERS`。指定 `sub_mch_id` 的原有关系及 `CUSTOM` 配对要求保留。
- 服务商的 `pay.microPay` [付款码支付](https://pay.wechatpay.cn/doc/v2/partner/4011941293)、`pay.orderQuery` [普通查单](https://pay.wechatpay.cn/doc/v2/partner/4012202507)、`papay.orderQuery` [代扣查单](https://pay.wechatpay.cn/doc/v2/partner/4011988377)及 [payment 通知](https://pay.wechatpay.cn/doc/v2/partner/4011936650)返回 `sub_openid` 时校验非空、最多 128 字符及对应的子应用。
- [普通商户查单](https://pay.wechatpay.cn/doc/v2/merchant/4011937320)、[支付通知](https://pay.wechatpay.cn/doc/v2/merchant/4011935221)及相应服务商场景，券数、各券面额和类型齐全时，按下标归集 `NO_CASH`，应结金额等于总额减去免充值券金额。缺少券类型时不假设为现金券。
- `pay.refundQuery` 的[直连](https://pay.wechatpay.cn/doc/v2/merchant/4011939577)和[服务商](https://pay.wechatpay.cn/doc/v2/partner/4011941513)以及上文 `papay.refundQuery` 在总笔数明确、当前页已包含全部退款且均成功时，核对已返回的退款总额与明细和完全一致。分页、缺少总笔数或含未成功退款时仅校验已知成功金额的上界。成功时间可省略，出现时必须是有效的成功记录时间。
