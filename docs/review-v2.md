# V2 接口复核记录

2026-12-27 在线核对以下微信支付文档。操作 ID 沿用 [V2 契约](../spec/v2.jsonl)和[仿真契约](../spec/v2-sandbox.json)。本次只调整本地校验、类型提示和日志处理。请求路径、方法、凭据、证书、签名算法和响应码约定保持不变。[回归测试](../tests/test_v2.py)使用合成报文和模拟传输，未访问交易接口。

## 账单、明细及本地处理

| 操作 ID | 官方专页 | 本次核对的约束 |
| --- | --- | --- |
| `pay.downloadFundFlow` | [下载资金账单](https://pay.wechatpay.cn/doc/v2/merchant/4011935220) | 商户使用双向 TLS、HMAC-SHA256 请求资金账单。成功返回文本或 GZIP，检查 SHA 摘要、表头和末两行的笔数与收支金额，失败仍走 XML 解析 |
| `pay.downloadBill` | [下载交易账单](https://pay.wechatpay.cn/doc/v2/merchant/4011939627) | 交易账单存在历史版本，保留原始下载行为。现行格式可使用独立的汇总校验 |
| `pay.unifiedOrder` | [统一下单](https://pay.wechatpay.cn/doc/v2/merchant/4011936530)、[单品优惠](https://pay.wechatpay.cn/doc/v2/partner/4011983265) | 订单原价及单价为整数分，数量为正整数。单品优惠要求版本号及规定的商品字段，允许示例中的空商品名称 |
| `pay.microPay` | [付款码支付](https://pay.wechatpay.cn/doc/v2/merchant/4011937125)、[单品优惠](https://pay.wechatpay.cn/doc/v2/partner/4011983208) | 同样校验已提供的金额和数量，保留旧版商品详情的扩展字段 |
| `papay.h5EntrustWeb` | [H5 纯签约](https://pay.wechatpay.cn/doc/v2/merchant/4011987295) | GET 查询串涉及签名、签约号、用户账户和 IP。可选过滤器只处理 HTTPX 的日志记录 |
| `risk.getPublicKey`、`mmpaymkttransfers.sendMiniProgramHb` | [获取 RSA 公钥](https://pay.wechatpay.cn/doc/v2/merchant/4011941097)、[小程序红包](https://pay.wechatpay.cn/doc/v2/merchant/4011937425) | 均依赖双向 TLS。授权快照仍与本客户端的原始响应绑定，响应释放时一并清理 |

下载资金账单时要求现行表头的 11 个字段，可保留额外列。逐行检查流水号、收支方向、金额和账户结余格式。独立的 `validate_bill` 仍支持只保留汇总必需列的历史导出文件。

资金账单专页未区分 GZIP 压缩前后的摘要范围。为兼容既有样例，SDK 要求唯一的 `Digest` 值匹配原始压缩字节或解压后的完整内容，并对解压后的每行做汇总校验。原始文件保持不变。未压缩时只计算一次摘要。此约定尚未在真实商户环境联调。

仿真取密钥操作 `xdc.apiV2GetSignKey.sign.getSignKey` 在同一客户端只能有一个进行中的请求。失败或取消会释放获取资格，成功后不再覆盖已有仿真密钥。见[并发回归](../tests/test_v2_sandbox.py)。

## 互斥标识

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
