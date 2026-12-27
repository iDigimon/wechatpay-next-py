# wechatpay-next

[![CI][ci-image]][ci-url]
[![Codecov][cov-image]][cov-url]
[![PyPI version](https://badge.fury.io/py/wechatpay-next.svg)](https://badge.fury.io/py/wechatpay-next)
[![Download count](https://img.shields.io/pypi/dm/wechatpay-next)](https://img.shields.io/pypi/dm/wechatpay-next)
[![Supported Python versions](https://img.shields.io/pypi/pyversions/wechatpay-next.svg)](https://pypi.org/project/wechatpay-next/)

[ci-image]: https://github.com/iDigimon/wechatpay-next-py/actions/workflows/ci.yml/badge.svg
[ci-url]: https://github.com/iDigimon/wechatpay-next-py/actions/workflows/ci.yml
[cov-image]: https://codecov.io/gh/iDigimon/wechatpay-next-py/branch/main/graph/badge.svg
[cov-url]: https://codecov.io/gh/iDigimon/wechatpay-next-py

微信支付服务端 Python SDK。支持普通商户和合作伙伴，提供同步与原生异步 API、类型提示、通知验签解密、前端调起参数和文件下载。当前为 **1.0.0 开发预览版**，已用合成数据进行离线验证，尚未进行真实商户联调。

[接口索引](https://github.com/iDigimon/wechatpay-next-py/blob/main/API.md) · [Python 示例](https://github.com/iDigimon/wechatpay-next-py/blob/main/examples/payments.py) · [微信支付商户文档](https://pay.wechatpay.cn/doc/v3/merchant/4012791856)

| 协议 | 入口 | 覆盖范围 |
| --- | --- | --- |
| V3 普通商户 | `Client` | 129 个角色与业务操作 |
| V3 合作伙伴 | `PartnerClient` | 317 个操作，按伙伴类型检查权限 |
| V2 | `v2.Client`、`v2.PartnerClient`、`v2.SandboxClient` | 44 个正式操作，其中 32 个也支持服务商。另有 4 个独立仿真操作 |
| x402 | `x402.Client` | SkillHub 开发者预下单 |
| 入站和本地处理 | `callback`、`frontend`、`security`、`v2` | 89 个 V3 通知契约，V2 通知和调起，证书与加密字段处理 |

按原操作标识统计，固定出站共 495 项。V3 的不同角色和产品保留各自的操作 ID。V2 的 32 个服务商入口复用原操作名，按角色展开后，三个协议每端共有 527 条操作记录。动态下载、通知、调起签名以及已下线的两个违规通知地址写操作均不计入。具体产品权限取决于商户签约和账户配置。

## 安装

发行包名为 `wechatpay-next`，Python 导入名为 `wechatpay_next`。运行环境为 Python 3.9 及以上，建议部署到仍获安全更新的 Python 版本。当前可从仓库根目录安装本地源码。

```sh
python -m pip install .
```

## 从业务实体调用接口

先按协议创建凭据，再用对应角色的客户端管理连接。将客户端传给业务实体即可调用方法。同一客户端可同时绑定同步和异步实体，业务实体无需单独关闭。同步和异步分别从 `api` 和 `aio_api` 导入，类名、方法名和业务参数一致。

例如普通订单和服务商订单都在 `pay.order` 模块中，分别用 `OrderAPI` 和 `PartnerOrderAPI`。普通退款和支付分退款的 HTTP 路径相同，分别从 `pay.refund` 和 `pay.score.refund` 导入 `RefundAPI`，返回各自产品的模型。本次调整移除了旧构造参数和客户端资源树，已有代码请参阅[逐项迁移表](https://github.com/iDigimon/wechatpay-next-py/blob/main/docs/entity-migration.md)。

## 直连商户查单

用商户 API 证书对应的 RSA 私钥签名。用微信支付公钥或平台证书验签。下例的文件变量指向 PEM 文件，密钥内容不进入代码或版本控制。平台公钥 ID 与商户证书序列号是不同配置项，参见[微信支付公钥接入说明](https://pay.wechatpay.cn/doc/v3/merchant/4012153196)。

```python
import os
from pathlib import Path

from wechatpay_next import Client, V3Credentials
from wechatpay_next.api.pay.order import OrderAPI

platform_keys = {
    os.environ["WECHATPAY_PUBLIC_KEY_ID"]: Path(
        os.environ["WECHATPAY_PUBLIC_KEY_FILE"]
    ).read_bytes()
}
credentials = V3Credentials(
    mch_id=os.environ["WECHATPAY_MCH_ID"],
    app_id=os.environ["WECHATPAY_APP_ID"],
    merchant_serial_no=os.environ["WECHATPAY_MERCHANT_SERIAL"],
    merchant_private_key=Path(os.environ["WECHATPAY_PRIVATE_KEY_FILE"]).read_bytes(),
    platform_keys=platform_keys,
)

with Client(credentials=credentials) as client:
    orders = OrderAPI(client)
    order = orders.query(out_trade_no=os.environ["ORDER_NO"])
    print(order.trade_state)
```

已知微信支付订单号时用 `orders.query(transaction_id=...)`。商户订单号 `out_trade_no` 和微信支付订单号 `transaction_id` 必须且只能传一个，SDK 据此选择查询路径。身份字段由客户端按契约写入。响应为 Pydantic v2 模型，扩展字段会保留。需要字典时用 `order.model_dump(by_alias=True, exclude_unset=True)`。空响应返回 `None`，图片等文件返回 `bytes`。

使用平台证书时，`platform_keys` 的键为平台证书序列号，值为证书 PEM 字节。轮换时可同时传入多个受信材料，并以 `active_platform_id` 选择本次出站使用的材料。只在已配置信任的证书模式下调用 `wechatpay_next.api.security.platform.PlatformAPI(client).list_certificates()`，再将原始返回值和 32 字节 APIv3 密钥交给 `wechatpay_next.security.decrypt_platform_certificates`。解密结果需显式传给新凭据对象并创建新客户端，SDK 不自动替换信任配置。

## 同一个客户端调用同步和异步 API

导入路径决定请求方式。普通商户始终使用 `Client`。下面将一个已有的同步查单方法交给工作线程，同时在事件循环中用异步方法查询另一笔订单。新写的异步代码可以直接使用 `aio_api`，无需工作线程。

```python
import asyncio

from wechatpay_next import Client, V3Credentials
from wechatpay_next.api.pay.order import OrderAPI
from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI


async def query_two(credentials: V3Credentials, first_no: str, second_no: str):
    async with Client(credentials=credentials) as client:
        orders = OrderAPI(client)
        async_orders = AsyncOrderAPI(client)
        client.preload(orders.query, async_orders.query)
        # 等待两笔查询都结束，再处理异常和关闭连接。
        results = await asyncio.gather(
            asyncio.to_thread(orders.query, out_trade_no=first_no),
            async_orders.query(out_trade_no=second_no),
            return_exceptions=True,
        )
        for result in results:
            if isinstance(result, BaseException):
                raise result
        return results
```

### 连接和关闭

- **纯同步**使用 `with Client(...) as client` 或 `client.close()`。在同步上下文中发起异步请求会抛出 `ConfigurationError`。
- **异步或混用**使用 `async with Client(...) as client` 或 `await client.aclose()`。请求完成后再关闭。首次异步请求绑定当前 asyncio 事件循环，后续异步请求和关闭应在同一循环内完成。同步方法仍会阻塞调用线程。
- **连接按需创建**。同步和异步各用独立的 HTTPX 连接池。可分别通过 `http_client` 和 `async_http_client` 注入外部连接，外部连接由调用方关闭。V3 和 x402 也可分别用 `transport`、`async_transport` 自定义传输，同一端不可同时指定连接池和传输对象。
- **状态归客户端**。同一实例可以同步申请账单、异步下载，或反向操作。V2 仿真密钥与 x402 一次性交付记录也在两端共享。即使凭据相同，换一个客户端也不能接管原实例的授权。

## 服务商异步查单

```python
from wechatpay_next import PartnerClient, V3Credentials
from wechatpay_next.aio_api.pay.order import PartnerOrderAPI


async def query(credentials: V3Credentials, sub_mchid: str, number: str):
    async with PartnerClient(
        credentials=credentials, partner_type="service_provider"
    ) as partner:
        return await PartnerOrderAPI(partner).query(
            sub_mchid=sub_mchid, out_trade_no=number
        )
```

这里的 `V3Credentials` 使用服务商自己的商户号和签名材料。可选的 `partner_type` 有普通服务商 `service_provider`（默认）、平台商户 `platform`、渠道商 `channel`、银行 `bank`、支付机构 `payment_institution`、清算机构 `clearing`。例如平台收付通从 `wechatpay_next.aio_api.pay.ecommerce.order` 导入 `PartnerOrderAPI`，普通服务商从 `wechatpay_next.aio_api.pay.order` 导入。两者均用 `await PartnerOrderAPI(partner).jsapi(...)`。用子应用 OpenID 下单时同时传入 `sub_appid`。

银行和支付机构提交开户意愿申请时须提供所属渠道商户号 `channel_id`，渠道商可省略。合作伙伴中，普通服务商和平台商户可使用 `partner.frontend.payment(...)` 调起支付。APP 调起使用子应用时，须同时传入 `sub_appid` 和 `sub_mchid`，后者须与签名商户号不同。

### 按需加载和启动预热

`orders = OrderAPI(client)` 只绑定当前客户端。读取具体注解、导入某个模型或解析应答时，才加载对应产品及共享模型。请求和响应类型可分别从 `wechatpay_next.models.requests` 和 `wechatpay_next.models.responses` 导入。

要把首次模型构建放到服务启动阶段，可在创建客户端后调用 `client.preload(orders.query, orders.jsapi)`。可以混合传入两端的方法，预热本身无需 `await`。预热不发请求，传入当前客户端已绑定的业务方法。传入路径字符串、其他客户端的方法或当前身份无权使用的方法会抛出 `ConfigurationError`。

## 下单、调起和退款

金额按接口定义传入。境内普通订单的金额使用整数分。商户订单号、退款单号要与本地记录绑定并持久化。示例只定义函数，调用后会发送真实业务请求。

```python
from wechatpay_next.api.pay.order import OrderAPI
from wechatpay_next.api.pay.refund import RefundAPI


def create_payment(client, number, openid, total_fen, notify_url):
    order = OrderAPI(client).jsapi(
        description="订单支付",
        out_trade_no=number,
        payer={"openid": openid},
        notify_url=notify_url,
        amount={"total": total_fen, "currency": "CNY"},
    )
    return client.frontend.payment(channel="jsapi", prepay_id=order.prepay_id)


def apply_refund(client, number, refund_no, total_fen, refund_fen):
    return RefundAPI(client).create(
        out_trade_no=number,
        out_refund_no=refund_no,
        amount={"total": total_fen, "refund": refund_fen, "currency": "CNY"},
    )
```

JSAPI 和小程序共用下单方法，小程序调起使用 `channel="miniapp"`。其他渠道用 `OrderAPI(client).native`、`OrderAPI(client).h5`、`OrderAPI(client).app`。Native 返回 `code_url`。商家转账调起用 `frontend.transfer`。涉及敏感字段时传业务原文，由 SDK 按声明加密。Python 关键字冲突使用尾随下划线，例如退款金额中的 `from_` 对应协议字段 `from`。

[退款申请](https://pay.wechatpay.cn/doc/v3/merchant/4012791862)受理后，可用 `RefundAPI(client).query(out_refund_no=refund_no)` 查询状态。写操作超时、应答验签失败或应答字段不一致引发 `ResponseError` 时，先按原单号查证，避免重复发起支付、退款、转账或分账。入账前核对本地订单、商户归属、金额、币种和交易终态。

包根导出 `is_paid_transaction(order)` 和 `matches_refund_amount(expected, actual)`，分别检查已支付订单的基本字段、退款金额及双方提供的出资明细。业务方仍需核对本地记录。投诉图片可用 `complaint_image_id(url)` 提取媒体标识。[医保下单](https://pay.wechatpay.cn/doc/v3/merchant/4016781466)使用 `medical_id_digest(card_type, card_number)` 计算证件摘要，原证件号和摘要均属敏感信息。

商品明细 `detail` 按紧凑 JSON 的 UTF-8 编码计数，上限为 6,144 字节。新版商家转账低于 30 分时不能传收款人姓名，达到 200,000 分时必须传。传入明文即可，由 SDK 按操作和字段路径加密。

### 医保调起

[合作伙伴医保下单](https://pay.wechatpay.cn/doc/v3/partner/4018300080)支持普通服务商、银行和支付机构。用同一客户端和未经修改的下单结果构造调起参数。直连商户也可使用这个方法。

```python
from wechatpay_next.api.medical.order import PartnerOrderAPI


def prepare_medical_launch(client, fields):
    order = PartnerOrderAPI(client).create(**fields)
    return client.frontend.medical_payment(order, channel="miniapp")
```

公众号使用 `channel="jsapi"`。纯自费和混合支付需先按签约权限取得对应订单的 `prepay_id`，纯医保无需自费签名。银行、支付机构的普通支付调起权限不变。下单或调起结果不确定时，按原订单号查询医保混合订单，核对商户、各项金额和最终状态后幂等入账。

### 合单与平台补差

服务商合单的每笔子商户号必须与服务商号不同。普通服务商 JSAPI 和小程序合单最多一笔子单可传 `sub_appid`。平台收付通下单仅在 `profit_sharing=True` 时可传 `subsidy_amount`，取值为 1 至 500,000 分。合单按每笔商品单分别校验上限。退补差若指定出资，限一个账户且金额等于本次退补差总额。

合单查询会核对合单号、发起方商户号和已配置的发起方 AppID。[普通服务商合单](https://pay.wechatpay.cn/doc/v3/partner/4013462164)还逐笔核对 `sub_orders[].mchid` 与服务商号一致。[平台合单查询](https://pay.wechatpay.cn/doc/v3/partner/4012761049)可返回与发起方不同的商品单商户号，应用须确认商户号与发起方 AppID 的绑定关系。SDK 的平台合单下单和[通知](https://pay.wechatpay.cn/doc/v3/partner/4012237246)仅支持商品单商户号与发起方一致的场景。下单由 SDK 填入，通知不一致时抛出 `ResponseError`。两种场景都要按本地记录逐笔核对商品单号、商户号、子商户号、金额、币种和交易状态。

## 接收 V3 通知

使用固定场景时，类型检查器可从 `receiver.parse("payment", headers, body).plaintext` 推断出 `PaidTransaction`。多种明文共用一个场景时返回联合类型，动态字符串保留 `BaseModel` 类型。

将请求头和未经 JSON 解析的原始字节交给验签器。通知接收端不需要商户私钥。使用可信的通知路由选择场景和密钥，参见[支付成功通知](https://pay.wechatpay.cn/doc/v3/merchant/4012791861)。

```python
from wechatpay_next.callback import Notifications
from wechatpay_next.models.responses import PaidTransaction

receiver = Notifications(
    mch_id=credentials.mch_id,
    app_id=credentials.app_id,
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

普通服务商和平台收付通查单应答及支付通知中，若包含 `payer.sub_openid`，必须同时包含 `sub_appid`。支付分收款成功通知要求待收为零，已收等于收款总额，且与通知中提供的订单总额一致。支付分收款通知仅在明确给出零元总额时可省略收款信息。两者均缺失时请查单确认，勿按零元处理。

## 文件

```python
from wechatpay_next.api.pay.bill import BillAPI


def trade_bill(client, day):
    bills = BillAPI(client)
    bill = bills.apply_trade(bill_date=day, tar_type="GZIP")
    return bills.download(bill)
```

使用签发链接的同一客户端及未修改的原始结果。支持交易及资金账单、平台账单、转账和批次电子回单、代金券明细、电子发票。大账单可用 `bills.download_to_file(bill, path)`，要求目标文件尚不存在，所在目录支持硬链接。发票使用 `wechatpay_next.api.invoice.file` 的 `PartnerFileAPI(partner).download(...)` 选择文件。普通上传传入 `filename` 与 `file` 字节，例如从 `wechatpay_next.api.merchant.media` 导入 `PartnerMediaAPI`，调用 `PartnerMediaAPI(partner).upload(filename="proof.png", file=image_bytes)`。

## V2 商户、服务商和仿真

```python
from wechatpay_next import v2
from wechatpay_next.v2.api.pay.order import OrderAPI as V2OrderAPI
from wechatpay_next.v2.api.pay.order import PartnerOrderAPI as V2PartnerOrderAPI
from wechatpay_next.v2.api.sandbox.sign_key import SignKeyAPI


def query_v2(app_id, mch_id, api_v2_key, number):
    credentials = v2.Credentials(app_id=app_id, mch_id=mch_id, api_v2_key=api_v2_key)
    with v2.Client(credentials=credentials) as client:
        return V2OrderAPI(client).query(out_trade_no=number)


def query_sub_merchant(credentials, sub_mch_id, number):
    with v2.PartnerClient(credentials=credentials) as partner:
        return V2PartnerOrderAPI(partner).query(
            sub_mch_id=sub_mch_id, out_trade_no=number
        )


def initialize_sandbox(sandbox: v2.SandboxClient):
    SignKeyAPI(sandbox).initialize()
```

V2 使用独立的 32 字节 APIv2 密钥。双向 TLS 接口需配置 `certificate=(cert_file, key_file)`，也可按使用方式提供独立的 `certificate_client`、`async_certificate_client`。服务商按具体操作传入 `sub_mch_id`。付款码仿真用 `v2.SandboxClient`，先调用 `SignKeyAPI(sandbox).initialize()`，再使用 `sandbox.order.OrderAPI` 进行仿真。异步业务类从 `wechatpay_next.v2.aio_api` 下的对应模块导入，初始化也需 `await`。同一个仿真客户端仅初始化一次，并发获取会立即抛出 `ConfigurationError`，初始化失败或取消后可重试。仿真不会自动回退到正式交易。

普通支付查单、关单、申请退款或查询退款使用 `out_trade_no` 时，商户订单号须为 6 至 32 位，可含 ASCII 字母、数字、下划线、连字符、竖线和星号。统一下单和付款码支付未指定 `version` 时，`detail` 可传对象、包含商品明细的非空对象列表或对应的 JSON 文本。单品优惠使用 `version="1.0"`，只接受对象或其 JSON 文本。

### V2 委托代扣

[代扣查单](https://pay.wechatpay.cn/doc/v2/merchant/4011987538)、[申请退款](https://pay.wechatpay.cn/doc/v2/merchant/4011987741)和[退款查询](https://pay.wechatpay.cn/doc/v2/merchant/4011987766)分别使用下表中的模块。它们接受 1 至 32 位原单号，兼容含 `@` 的存量号。新申请扣款的单号不允许 `@`。原先用普通支付方法处理代扣订单的调用方需切换模块。

| 模块（位于 `wechatpay_next.v2.api`） | 直连 | 服务商 |
| --- | --- | --- |
| `papay.order` | `OrderAPI(client).query` | `PartnerOrderAPI(partner).query` |
| `papay.refund` | `RefundAPI(client).create`、`.query` | `PartnerRefundAPI(partner).create`、`.query` |

```python
from wechatpay_next.v2.api.papay.order import PartnerOrderAPI as PapayOrderAPI


def query_charge(partner, sub_mch_id, original_number):
    return PapayOrderAPI(partner).query(
        sub_mch_id=sub_mch_id, out_trade_no=original_number
    )
```

[服务商代扣查单](https://pay.wechatpay.cn/doc/v2/partner/4011988377)使用 MD5 并省略 `sign_type`。扣款返回 `ORDER_ACCEPTED` 或网络超时后，保留原单号查证，避免重复扣款。申请退款需双向证书，受理后另查退款结果。按原交易、商户和金额核对终态，幂等处理通知和查单结果。

### V2 对账和通知

对已验签的单次分账、多次分账或分账查询结果，使用 `v2.parse_sharing_receivers(result)` 读取明细。SDK 按身份和操作解析接收方，在 `account` 中返回账号，保留原始完成时间。入账前应逐笔核对分账结果。

V2 普通商户使用 `client.notifications.parse("payment", raw_body)`。服务商用 `partner.notifications.parse("payment", raw_body, sub_mch_id=expected_id)`，子商户号取自受信配置。独立接收端用 `v2.Notifications(credentials=credentials)`。服务商的支付、退款、签解约和扣费结果通知均需核对预期子商户。支付调起和预签约调起通过相应角色的 `client.frontend` 处理。

`wechatpay_next.v2.api.pay.bill` 中的 `BillAPI(client).download_fund_flow(...)` 返回原始字节。SDK 默认核对 HTTP 摘要、当前格式表头、明细与末尾收支汇总，缺摘要或不一致会抛出 `ResponseError`。GZIP 结果仍为压缩文件。交易账单有不同历史格式，当前格式可再用 `v2.validate_bill("trade", raw)` 核对汇总。独立校验函数拿不到 HTTP 摘要。

### H5 签约日志

[H5 纯签约](https://pay.wechatpay.cn/doc/v2/merchant/4011987295)的 GET 查询串包含签名、签约号、展示账户和客户端 IP。建议关闭 HTTPX 请求日志。如果需要保留 INFO 级别的请求记录，在应用启动时安装过滤器。过滤器仅移除该签约路径在 `httpx` 日志中的查询串，不改动请求。其他业务、代理和接入层日志仍需单独脱敏。

```python
import logging

from wechatpay_next import v2

logging.getLogger("httpx").addFilter(v2.H5EntrustLogFilter())
logging.getLogger("httpcore").setLevel(logging.WARNING)
```

## x402 预下单

```python
from wechatpay_next import x402
from wechatpay_next.x402.aio_api.order import OrderAPI as DeveloperOrderAPI


async def require_payment(developer_id, pub_key_id, private_key, payload):
    credentials = x402.Credentials(
        developer_id=developer_id,
        pub_key_id=pub_key_id,
        developer_private_key=private_key,
    )
    async with x402.Client(credentials=credentials) as client:
        orders = DeveloperOrderAPI(client)
        result = await orders.preorder(payment_required=payload)
        return orders.payment_required(result)
```

同步调用时，在同一个 `x402.Client` 上使用 `wechatpay_next.x402.api.order.OrderAPI`。`preorder` 向开发者接口发出请求，`payment_required` 在本地生成一次性 HTTPX 402 响应，两端都直接调用。只能由原客户端交付，重新创建订单实体也不能重复交付。支付凭证不应写入日志，预下单不能证明付款成功。

[V3 H5 下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md)的 `h5_url` 最长 256 个字符，[x402 预下单](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md)的 `pay_items[i].pay_data.value` 最长 64 个字符。超过 64 个字符的 H5 链接无法直接用于该入口。SDK 会在发送前抛出 `RequestError`，指出商品下标、实际长度和上限，错误信息不含原链接。请保留完整链接，切勿拆分、截断或改写。

## 错误与日志

捕获 `WeChatPayError` 可处理 SDK 异常。配置和参数错误分别为 `ConfigurationError`、`RequestError`。传输失败、签名失败和应答校验失败分别为 `TransportError`、`SignatureError` 和 `ResponseError`。V3 的 `APIError` 包含 `status`、`code`、`request_id`。V2 业务错误使用 `v2.V2APIError`。

默认额外重试次数为零。V3 仅对明确标记可重试的 GET 在传输失败或收到 502、503、504 时按 `max_retries` 配置重试。不要记录密钥、完整请求、下载链接或解密后的个人信息。HTTPX 的 INFO 日志可能包含完整 URL，建议应用将 `httpx` 和 `httpcore` 的日志级别设为 WARNING 或更高，并对接入层日志脱敏。
