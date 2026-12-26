# wechatpay-next-py

微信支付服务端 Python SDK。支持普通商户和合作伙伴，提供同步、原生异步客户端、类型提示、通知验签解密、前端调起参数和文件下载。当前为 **0.1.0 开发预览版**，已用合成数据进行离线验证，尚未进行真实商户联调。

[接口索引](https://github.com/iDigimon/wechatpay-next-py/blob/main/API.md) · [Python 示例](https://github.com/iDigimon/wechatpay-next-py/blob/main/examples/payments.py) · [微信支付商户文档](https://pay.wechatpay.cn/doc/v3/merchant/4012791856)

| 协议 | 入口 | 覆盖范围 |
| --- | --- | --- |
| V3 普通商户 | `Client`、`AsyncClient` | 129 个角色与业务操作 |
| V3 合作伙伴 | `PartnerClient`、`AsyncPartnerClient` | 317 个操作，按伙伴类型检查权限 |
| V2 | `v2.Client`、`v2.AsyncClient` | 41 个正式操作，另有 4 个独立仿真操作 |
| x402 | `x402.Client`、`x402.AsyncClient` | SkillHub 开发者预下单 |
| 入站和本地处理 | `callback`、`frontend`、`security`、`v2` | 89 个 V3 通知契约，V2 通知和调起，证书与加密字段处理 |

固定出站共 492 个操作。相同 HTTP 路径下的不同商户角色、产品和请求模型分别计数。动态下载、通知、调起签名以及已下线的两个违规通知地址写操作均不计入。具体产品权限取决于商户签约和账户配置。

## 安装

运行环境为 Python 3.9 及以上。建议部署到仍获安全更新的 Python 版本。当前可从仓库根目录安装本地源码。

```sh
python -m pip install .
```

## V3 调用路径迁移

本版同步了 `wechatpay-next` 1.2.0（`aa3f8f48`）的 V3 分组。方法按请求路径组织，省略 `/v3/`，多词段使用 snake_case，订单号等动态值用关键字参数传入。升级时请同步调整调用代码、封装和测试替身。下表中 `client` 表示直连商户，`partner` 表示合作伙伴。

| 操作 | 原 Python 入口 | 当前 Python 入口 |
| --- | --- | --- |
| 直连下单 | `client.transaction.jsapi` | `client.pay.transactions.jsapi` |
| 直连查单 | `client.transactions.get_by_out_trade_no`、`client.transactions.get_by_transaction_id` | `client.pay.transactions` |
| 直连关单 | `client.transactions.close` | `client.pay.transactions.close` |
| 服务商查单 | `partner.transactions.get_by_out_trade_no`、`partner.transactions.get_by_transaction_id` | `partner.pay.partner.transactions` |
| 平台收付通下单 | `partner.ecommerce.transaction.jsapi` | `partner.pay.partner.transactions.ecommerce.jsapi` |
| 合单下单 | `client.combine_transaction.app` | `client.combine_transactions.app` |
| 申请退款 | `client.refunds.create` | `client.refund.domestic.refunds.create` |
| 支付分退款 | `client.pay_score.refunds.create` | `client.refund.domestic.refunds.pay_score.create` |
| 申请交易账单 | `client.bills.trade` | `client.bill.trade_bill` |
| 请求分账 | `client.profit_sharing.create` | `client.profit_sharing.orders.create` |

同步与异步客户端共用这些路径。请按[完整迁移表](https://github.com/iDigimon/wechatpay-next-py/blob/main/docs/v3-migration.md)替换已变更的旧入口。请求参数、返回模型和操作 ID 保持不变。V2、x402、前端调起和通知解析沿用原入口。

## 直连商户查单

用商户 API 证书对应的 RSA 私钥签名。用微信支付公钥或平台证书验签。下例的文件变量指向 PEM 文件，密钥内容不进入代码或版本控制。平台公钥 ID 与商户证书序列号是不同配置项，参见[微信支付公钥接入说明](https://pay.wechatpay.cn/doc/v3/merchant/4012153196)。

```python
import os
from pathlib import Path

from wechatpay_next_py import Client

platform_keys = {
    os.environ["WECHATPAY_PUBLIC_KEY_ID"]: Path(
        os.environ["WECHATPAY_PUBLIC_KEY_FILE"]
    ).read_bytes()
}
config = dict(
    mch_id=os.environ["WECHATPAY_MCH_ID"],
    app_id=os.environ["WECHATPAY_APP_ID"],
    merchant_serial_no=os.environ["WECHATPAY_MERCHANT_SERIAL"],
    merchant_private_key=Path(os.environ["WECHATPAY_PRIVATE_KEY_FILE"]).read_bytes(),
    platform_keys=platform_keys,
)

with Client(**config) as client:
    order = client.pay.transactions(out_trade_no=os.environ["ORDER_NO"])
    print(order.trade_state)
```

已知微信支付订单号时用 `client.pay.transactions(transaction_id=...)`。商户订单号 `out_trade_no` 和微信支付订单号 `transaction_id` 必须且只能传一个，SDK 据此选择查询路径。身份字段由客户端按契约写入。响应为 Pydantic v2 模型，扩展字段会保留。需要字典时用 `order.model_dump(by_alias=True, exclude_unset=True)`。空响应返回 `None`，图片等文件返回 `bytes`。

使用平台证书时，`platform_keys` 的键为平台证书序列号，值为证书 PEM 字节。轮换时可同时传入多个受信材料，并以 `active_platform_id` 选择本次出站使用的材料。只在已配置信任的证书模式下调用 `client.certificates.list()`，再将原始返回值和 32 字节 APIv3 密钥交给 `wechatpay_next_py.security.decrypt_platform_certificates`。解密结果需显式传给新客户端，SDK 不自动替换信任配置。

## 异步和服务商

同步客户端使用 `with` 或 `close()`，异步使用 `async with` 或 `await aclose()`。建议按身份复用客户端。传入 `http_client` 或 V2 的 `certificate_client` 时，调用方负责在所有使用它的 SDK 客户端结束后关闭连接池。选用的连接池已关闭时，V2 和 V3 会在发送前抛出 `ConfigurationError`。异步网络方法加 `await`，本地签名和验签可直接调用。

```python
from wechatpay_next_py import AsyncPartnerClient


async def query(partner_config, sub_mchid, number):
    async with AsyncPartnerClient(
        **partner_config, partner_type="service_provider"
    ) as partner:
        return await partner.pay.partner.transactions(
            sub_mchid=sub_mchid, out_trade_no=number
        )
```

`partner_config` 使用服务商自己的商户号和签名材料。可选的 `partner_type` 有普通服务商 `service_provider`（默认）、平台商户 `platform`、渠道商 `channel`、银行 `bank`、支付机构 `payment_institution`、清算机构 `clearing`。例如平台收付通使用 `partner.pay.partner.transactions.ecommerce.jsapi(...)`，普通服务商使用 `partner.pay.partner.transactions.jsapi(...)`。用子应用 OpenID 下单时同时传入 `sub_appid`。

### 按需加载和启动预热

访问 `client.pay.transactions` 只绑定当前客户端的资源。读取具体注解、导入某个模型或解析应答时，才加载对应产品及共享模型。仍可从 `wechatpay_next_py.models.requests` 和 `wechatpay_next_py.models.responses` 导入类型。

要把首次模型构建放到服务启动阶段，可在创建客户端后调用 `client.preload("pay.transactions", "pay.transactions.jsapi")`。同步和异步客户端都直接调用，无需 `await`。预热不发请求，传入 [API 索引](https://github.com/iDigimon/wechatpay-next-py/blob/main/API.md) 中当前身份可用的完整操作路径，不能只传目录名。路径未知或身份不符会抛出 `ConfigurationError`。

## 下单、调起和退款

金额按接口定义传入。境内普通订单的金额使用整数分。商户订单号、退款单号要与本地记录绑定并持久化。示例只定义函数，调用后会发送真实业务请求。

```python
def create_payment(client, number, openid, total_fen, notify_url):
    order = client.pay.transactions.jsapi(
        description="订单支付",
        out_trade_no=number,
        payer={"openid": openid},
        notify_url=notify_url,
        amount={"total": total_fen, "currency": "CNY"},
    )
    return client.frontend.payment(channel="jsapi", prepay_id=order.prepay_id)


def apply_refund(client, number, refund_no, total_fen, refund_fen):
    return client.refund.domestic.refunds.create(
        out_trade_no=number,
        out_refund_no=refund_no,
        amount={"total": total_fen, "refund": refund_fen, "currency": "CNY"},
    )
```

JSAPI 和小程序共用下单方法，小程序调起使用 `channel="miniapp"`。其他渠道用 `client.pay.transactions.native`、`client.pay.transactions.h5`、`client.pay.transactions.app`。Native 返回 `code_url`。商家转账调起用 `frontend.transfer`。涉及敏感字段时传业务原文，由 SDK 按声明加密。Python 关键字冲突使用尾随下划线，例如退款金额中的 `from_` 对应协议字段 `from`。

[退款申请](https://pay.wechatpay.cn/doc/v3/merchant/4012791862)受理后，可用 `client.refund.domestic.refunds.get(out_refund_no=refund_no)` 查询状态。写操作超时或应答验签失败时，先按原单号查证，避免重复发起支付、退款或转账。入账前核对本地订单、商户归属、金额、币种和交易终态。

包根导出 `is_paid_transaction(order)` 和 `matches_refund_amount(expected, actual)`，分别检查已支付订单的基本字段、退款金额及双方提供的出资明细。业务方仍需核对本地记录。投诉图片可用 `complaint_image_id(url)` 提取媒体标识。[医保下单](https://pay.wechatpay.cn/doc/v3/merchant/4016781466)使用 `medical_id_digest(card_type, card_number)` 计算证件摘要，原证件号和摘要均属敏感信息。

商品明细 `detail` 按紧凑 JSON 的 UTF-8 编码计数，上限为 6,144 字节。服务商合单的每笔子商户号必须与服务商号不同。普通服务商 JSAPI 和小程序合单最多一笔子单可传 `sub_appid`。新版商家转账低于 30 分时不能传收款人姓名，达到 200,000 分时必须传。传入明文即可，由 SDK 按操作和字段路径加密。

## 接收 V3 通知

使用固定场景时，类型检查器可从 `receiver.parse("payment", headers, body).plaintext` 推断出 `PaidTransaction`。多种明文共用一个场景时返回联合类型，动态字符串保留 `BaseModel` 类型。

将请求头和未经 JSON 解析的原始字节交给验签器。通知接收端不需要商户私钥。使用可信的通知路由选择场景和密钥，参见[支付成功通知](https://pay.wechatpay.cn/doc/v3/merchant/4012791861)。

```python
from wechatpay_next_py.callback import Notifications
from wechatpay_next_py.models.responses import PaidTransaction

receiver = Notifications(
    mch_id=config["mch_id"],
    app_id=config["app_id"],
    platform_keys=platform_keys,
    api_v3_key=os.environ["WECHATPAY_API_V3_KEY"].encode("utf-8"),
)


def handle_payment(headers, raw_body, settle_once):
    event = receiver.parse("payment", headers, raw_body)
    payment = event.plaintext
    if not isinstance(payment, PaidTransaction):
        return receiver.reject()
    # 业务函数在数据库事务中核对本地订单与金额，按通知和交易标识去重。
    # 仅在事务已提交或同笔交易已成功处理时返回 True。
    if not settle_once(event.id, payment):
        return receiver.reject()
    return receiver.acknowledge()
```

框架应按 `Reply.status`、`headers`、`body` 原样返回。校验失败或业务事务未完成时返回失败应答。服务商可使用 `receiver.for_sub_merchant(sub_mchid).parse("partner_payment", headers, raw_body)`。商圈有专用的 `acknowledge_business_circle()`，停车同步查费用 `ParkingFeeResponder` 签名应答。应用负责数据库幂等和 I/O 超时。

## 文件

```python
def trade_bill(client, day):
    bill = client.bill.trade_bill(bill_date=day, tar_type="GZIP")
    return client.bill.download(bill)
```

使用签发链接的同一客户端及未修改的原始结果。支持交易及资金账单、平台账单、转账和批次电子回单、代金券明细、电子发票。大账单可用 `client.bill.download_to_file(bill, path)`，要求目标文件尚不存在，所在目录支持硬链接。原有 `client.download.bill(bill)` 和 `client.download.to_file(result, path)` 仍可使用。发票使用 `partner.new_tax_control_fapiao.fapiao_applications.fapiao_files.download` 或 `partner.download.invoice` 单独选择文件。普通上传传入 `filename` 与 `file` 字节，例如服务商的 `partner.merchant.media.upload(filename="proof.png", file=image_bytes)`。

## V2 与 x402

```python
from wechatpay_next_py import v2


def query_v2(app_id, mch_id, api_v2_key, number):
    with v2.Client(app_id=app_id, mch_id=mch_id, api_v2_key=api_v2_key) as client:
        return client.pay.order_query(out_trade_no=number)
```

V2 使用独立的 32 字节 APIv2 密钥。双向 TLS 接口需配置 `certificate=(cert_file, key_file)` 或独立的 `certificate_client`。支持服务商的接口传入 `sub_mch_id`。付款码仿真用 `v2.SandboxClient` 或 `v2.AsyncSandboxClient`，先调用 `get_sign_key()`。同一个仿真客户端仅初始化一次，并发获取会立即抛出 `ConfigurationError`，初始化失败或取消后可重试。仿真不会自动回退到正式交易。V2 通知使用 `client.notifications.parse("payment", raw_body)` 等入口。

`client.pay.download_fund_flow(...)` 返回原始字节。SDK 默认核对 HTTP 摘要、当前格式表头、明细与末尾收支汇总，缺摘要或不一致会抛出 `ResponseError`。GZIP 结果仍为压缩文件。交易账单有不同历史格式，当前格式可再用 `v2.validate_bill("trade", raw)` 核对汇总。独立校验函数拿不到 HTTP 摘要。

[H5 纯签约](https://pay.wechatpay.cn/doc/v2/merchant/4011987295)的 GET 查询串包含签名、签约号、展示账户和客户端 IP。建议关闭 HTTPX 请求日志。如果需要保留 INFO 级别的请求记录，在应用启动时安装过滤器。过滤器仅移除该签约路径在 `httpx` 日志中的查询串，不改动请求。其他业务、代理和接入层日志仍需单独脱敏。

```python
import logging

from wechatpay_next_py import v2

logging.getLogger("httpx").addFilter(v2.H5EntrustLogFilter())
logging.getLogger("httpcore").setLevel(logging.WARNING)
```

### x402 预下单

x402 使用 `wechatpay_next_py.x402.Client` 或 `AsyncClient`，传入 `developer_id`、`pub_key_id` 和 `developer_private_key`。用 `preorder(payment_required=...)` 创建预下单，向同一客户端的 `payment_required(result)` 传入结果可生成一次性 HTTPX 402 响应。支付凭证不应写入日志，预下单不能证明付款成功。

[V3 H5 下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md)的 `h5_url` 最长 256 个字符，[x402 预下单](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md)的 `pay_items[i].pay_data.value` 最长 64 个字符。超过 64 个字符的 H5 链接无法直接用于该入口。SDK 会在发送前抛出 `RequestError`，指出商品下标、实际长度和上限，错误信息不含原链接。请保留完整链接，切勿拆分、截断或改写。

## 错误与日志

捕获 `WeChatPayError` 可处理 SDK 异常。配置和参数错误分别为 `ConfigurationError`、`RequestError`。传输失败、签名失败和应答校验失败分别为 `TransportError`、`SignatureError` 和 `ResponseError`。V3 的 `APIError` 包含 `status`、`code`、`request_id`。V2 业务错误使用 `v2.V2APIError`。

默认额外重试次数为零。V3 仅对明确标记可重试的 GET 在传输失败或收到 502、503、504 时按 `max_retries` 配置重试。不要记录密钥、完整请求、下载链接或解密后的个人信息。HTTPX 的 INFO 日志可能包含完整 URL，建议应用将 `httpx` 和 `httpcore` 的日志级别设为 WARNING 或更高，并对接入层日志脱敏。
