"""Compile the local protocol snapshot to typed resources and an API reference."""

import argparse
import json
import keyword
import re
import subprocess
import sys
import tempfile
from collections.abc import Collection
from pathlib import Path

if __package__:
    from .generate_models import model_files, notification_types, request_types
    from .generate_v2 import index_rows
    from .generate_x402 import resource_sources as x402_sources
    from .protection import bind_protection
    from .response_bindings import bind_responses
else:
    from generate_models import model_files, notification_types, request_types
    from generate_v2 import index_rows
    from generate_x402 import resource_sources as x402_sources
    from protection import bind_protection
    from response_bindings import bind_responses


ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "wechatpay_next"
SPEC = ROOT / "spec"


def lines(file):
    """Load a contract file in declaration order."""
    return [
        json.loads(line) for line in (SPEC / (file + ".jsonl")).read_text().splitlines()
    ]


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate entity declaration " + key)
        result[key] = value
    return result


def entity_bindings(entities):
    """Resolve logical names independently of HTTP paths and wire IDs."""
    bindings = {}
    for module, names in entities.items():
        parts = module.split(".")
        if (
            len(parts) < 2
            or not names
            or any(".".join(parts[:i]) in entities for i in range(1, len(parts)))
        ):
            raise ValueError("Invalid entity module or package collision " + module)
        for name, action in names.items():
            if name in bindings or any(
                not re.fullmatch("[a-z][a-z0-9_]*", word) or keyword.iskeyword(word)
                for word in [*parts, action]
            ):
                raise ValueError("Invalid entity mapping " + name)
            bindings[name] = (module, action)
    return bindings


def operations():
    """Resolve scenario-specific overlays without merging operations by URL."""
    base = [
        op
        for file in sorted(SPEC.glob("B*.jsonl"), key=lambda f: int(f.stem[1:]))
        for op in lines(file.stem)
    ]
    lookup = {op["id"]: op for op in base}
    retired = {(row["method"], row["path"]) for row in lines("retired-v3")}
    result = list(base)
    for file in ("ecommerce-payments", "ecommerce-bills", "traffic-refunds"):
        for variant in lines(file):
            original = lookup[variant.pop("route")]
            extra = dict(original)
            extra.pop("relatedDocs", None)
            if "product" in variant:
                product = variant.pop("product")
                extra["id"] = original["id"].replace(
                    "refunds.", f"{product}.refunds.", 1
                )
                extra["name"] = original["name"].replace(
                    "refunds.", f"refunds.{product}.", 1
                )
                if original["role"] == "partner":
                    variant["partnerTypes"] = ["service_provider"]
            else:
                extra["id"] = original["id"].replace(
                    "partner.", "partner.ecommerce.", 1
                )
                extra["name"] = re.sub(
                    r"^partner\.(pay\.partner\.transactions|combineTransactions|bill\.\w+|profitSharing\.bills)(?=\.|$)",
                    lambda match: match[0] + ".ecommerce",
                    original["name"],
                )
            if extra["name"] == original["name"] or {"name", "id"} & variant.keys():
                raise ValueError("Invalid scenario overlay for " + original["id"])
            result.append({**extra, **variant})
    bindings = entity_bindings(
        json.loads((SPEC / "v3-entities.json").read_text(), object_pairs_hook=_unique)
    )
    seen = set()
    used = set()
    for op in result:
        if (op["method"], op["path"]) in retired:
            raise ValueError("Retired operation " + op["id"])
        # Names select an entity. Stable IDs identify the wire contract.
        partner = op["role"] == "partner"
        if (
            op["name"].startswith("partner.") != partner
            or ("partnerTypes" in op) != partner
            or (partner and not op["partnerTypes"])
        ):
            raise ValueError("Role and resource name disagree for " + op["id"])
        name = op["name"].removeprefix("partner.")
        if name not in bindings or op["role"] not in {"merchant", "partner"}:
            raise ValueError("Unknown entity or role for " + op["id"])
        used.add(name)
        module, action = bindings[name]
        role = "Partner" if partner else ""
        entity = module.split(".")[-1].title().replace("_", "")
        op["resource"] = f"{module}.{role}{entity}API.{action}"
        parts = name.split(".")
        if (
            op["id"] in seen
            or not op["path"].startswith("/v3/")
            or not all(re.fullmatch("[a-z][a-zA-Z0-9]*", part) for part in parts)
        ):
            raise ValueError("Invalid or duplicate operation " + op["id"])
        seen.add(op["id"])
    if missing := bindings.keys() - used:
        raise ValueError(f"Unused entity mappings: {sorted(missing)}")
    return result


def flattened(shapes):
    """Expand inheritance, including changes to required fields."""
    output = {}
    for name, raw in shapes.items():
        shape = dict(output[raw["$base"]]) if "$base" in raw else {}
        for key, value in raw.items():
            if key == "$base":
                continue
            clean = key.rstrip("?")
            shape.pop(clean, None)
            shape.pop(clean + "?", None)
            shape[key] = value
        output[name] = shape
    return output


# Dynamic files have no fixed API URL. Bind them to the appropriate resources
# while keeping the originating client's verified download grants authoritative.
DOWNLOADS = {
    "pay.bill.BillAPI": ("bill", "Bill", "ProfitSharingBill"),
    "pay.bill.PartnerBillAPI": ("bill", "Bill", "SubMerchantBill", "ProfitSharingBill"),
    "pay.ecommerce.bill.PartnerBillAPI": (
        "ecommerce_bill",
        "Bill",
        "SubMerchantBill",
        "ProfitSharingBill",
    ),
    "marketing.favor.stock.StockAPI": ("favor_flow", "FavorFlow"),
    "marketing.favor.stock.PartnerStockAPI": ("favor_flow", "FavorFlow"),
    "transfer.receipt.ReceiptAPI": ("receipt", "TransferReceipt"),
    "transfer.batch.receipt.ReceiptAPI": (
        "batch_receipt",
        "LegacyBatchReceipt",
        "LegacyDetailReceipt",
    ),
    "invoice.file.PartnerFileAPI": (
        "invoice",
        "InvoiceFiles",
    ),
}


def download_methods(scope, prefix, wait):
    """Expose the existing verified download manager under the product resource."""
    kind, *models = DOWNLOADS[scope]
    manager = "_adownload" if prefix else "_download"
    if kind == "invoice":
        return [
            f"    {prefix}def download(self, result: res.InvoiceFiles, *, fapiao_id: str, openid: str, invoice_no: str,",
            '        invoice_code: Optional[str] = None, file_format: Optional[Literal["PDF","XML","OFD"]] = None,',
            "        **limits: Unpack[DownloadLimits]) -> bytes:",
            '        """凭本客户端的 result、发票标识和格式按 limits 下载发票字节，校验失败抛出 WeChatPayError."""',
            f"        return {wait}self._client.{manager}.invoice(result, fapiao_id=fapiao_id, openid=openid, invoice_no=invoice_no,",
            "            invoice_code=invoice_code, file_format=file_format, **limits)",
        ]
    types = ", ".join("res." + name for name in models)
    typ = f"Union[{types}]" if len(models) > 1 else types
    return [
        f"    {prefix}def download(self, result: {typ}, **limits: Unpack[DownloadLimits]) -> bytes:",
        '        """按 limits 限制下载本客户端原始 result 对应的文件字节，校验失败抛出 WeChatPayError."""',
        f"        return {wait}self._client.{manager}.{kind}(result, **limits)",
        f"    {prefix}def download_to_file(self, result: {typ}, path: Union[str, PathLike[str]], **limits: Unpack[DownloadLimits]) -> int:",
        '        """按 limits 校验 result 对应的文件并写入新路径 path，返回字节数，失败抛出 WeChatPayError."""',
        f"        return {wait}self._client.{manager}._to_file({kind!r}, result, path, **limits)",
    ]


def response_type(op):
    """Render the return type for a single HTTP operation."""
    return {"void": "None", "Buffer": "bytes"}.get(op["result"], "res." + op["result"])


def resource_method(key, routes, shapes, prefix, wait):
    """Preserve route-specific types when one method accepts several identifiers."""
    execute = "_aexecute" if prefix else "_execute"
    first = routes[0]
    param = first["params"]
    results = list(dict.fromkeys(map(response_type, routes)))
    typ = results[0] if len(results) == 1 else f"Union[{', '.join(results)}]"
    members = []
    if len(routes) > 1 or first.get("selector"):
        keys = {op.get("selector") for op in routes}
        if (
            len(keys) != len(routes)
            or keys != set(shapes[param].get("$oneOf", []))
            or any(
                op["params"] != param
                or op["name"] != first["name"]
                or op.get("partnerTypes") != first.get("partnerTypes")
                for op in routes
            )
        ):
            raise ValueError("Ambiguous resource method " + first["resource"])
    if len(routes) > 1 or first.get("requestTypes"):
        for op in routes:
            for variant in op.get("requestTypes") or [op["requestType"]]:
                members += [
                    "    @overload",
                    f"    {prefix}def {key}(self, **fields: Unpack[req.{variant}]) -> {response_type(op)}: ...",
                ]
    title = "或".join(op["title"] for op in routes)
    members += [
        f"    {prefix}def {key}(self, **fields: Unpack[req.{param}]) -> {typ}:",
        f'        """{title}.',
        "",
        *(f"        {op['method']} {op['path']}" for op in routes),
        "",
        "        Args:",
        f"            **fields: {param} 请求字段。",
        "",
        "        Returns:",
        f"            {typ}，详见对应接口契约。",
        "",
        "        Raises:",
        "            WeChatPayError: 请求校验、网络、验签或业务处理失败。",
        '        """',
    ]
    # The shared validator enforces exactly one selector and all paired fields.
    for op in routes[:-1]:
        members += [
            f"        if {op['selector']!r} in fields:",
            f"            return {wait}self._client.{execute}({op['id']!r}, fields)",
        ]
    members.append(
        f"        return {wait}self._client.{execute}({routes[-1]['id']!r}, fields)"
    )
    return members


def resource_sources(ops, shapes, async_mode):
    """Generate explicit role-bound entities in product packages."""
    folder = "aio_api" if async_mode else "api"
    prefix, wait = ("async ", "await ") if async_mode else ("", "")
    groups = {}
    for op in ops:
        module, cls, key = op["resource"].rsplit(".", 2)
        group = groups.setdefault(module, {}).setdefault(cls, {})
        group.setdefault(key, []).append(op)
    modules = {}
    downloads = set()
    header = '"""Generated resources. Edit spec and tools/generate.py to regenerate."""'
    for module, classes in sorted(groups.items()):
        path = Path(folder, *module.split(".")).with_suffix(".py")
        for parent in path.parents:
            if parent != Path("."):
                modules[(parent / "__init__.py").as_posix()] = header
        body = [
            header,
            "from __future__ import annotations",
            "from os import PathLike",
            "from typing import Literal, Optional, Union, overload",
            "from typing_extensions import Unpack",
            "from wechatpay_next.client import Client, PartnerClient",
            "from wechatpay_next.core.download import DownloadLimits",
            "from wechatpay_next.core.resource import Resource",
            "from wechatpay_next.models import requests as req, responses as res",
            f"__all__ = {sorted(classes)!r}",
        ]
        for cls, actions in sorted(classes.items()):
            scope = f"{module}.{cls}"
            roles = {op["role"] for routes in actions.values() for op in routes}
            if len(roles) != 1:
                raise ValueError("Mixed roles for " + scope)
            partner = roles == {"partner"}
            client = "PartnerClient" if partner else "Client"
            label = "合作伙伴" if partner else "普通商户"
            body += [
                f"class {cls}(Resource[{client}]):",
                f'    """{label}的 {module} 业务接口."""',
                f"    _client_type = {client}",
            ]
            for key, routes in sorted(actions.items()):
                body += resource_method(key, routes, shapes, prefix, wait)
            if scope in DOWNLOADS:
                if actions.keys() & {"download", "download_to_file"}:
                    raise ValueError(f"Download path collision for {scope}")
                downloads.add(scope)
                body += download_methods(scope, prefix, wait)
        modules[path.as_posix()] = "\n".join(body)
    if downloads != DOWNLOADS.keys():
        raise ValueError(f"Missing download resources: {DOWNLOADS.keys() - downloads}")
    return modules


def index(ops, events, x402):
    """Build the user-facing index from public Python names."""
    rows = [
        "# 微信支付 Python API 索引",
        "",
        "本索引由本仓协议快照生成。下表以 `模块.类.方法` 列出出站操作。每个角色的同一个客户端均可绑定两端实体。各协议的同步实体从 `api` 导入，异步实体从 `aio_api` 导入，异步请求需要 `await`。纯同步使用 `with`，异步或混用时用 `async with` 管理连接。实际权限以账户开通情况为准。",
        "",
        "## API v3",
        "",
        "从 `wechatpay_next.api.pay.order` 导入 `OrderAPI` 和 `PartnerOrderAPI`。用 `V3Credentials` 创建对应角色的客户端，直连用 `OrderAPI(client).query(out_trade_no=number)`，服务商用 `PartnerOrderAPI(partner).query(sub_mchid=mch, transaction_id=number)`。表中的伙伴类型是契约允许的身份。",
        "",
        "| 身份 | 方法与操作 ID | HTTP | 请求 → 结果 | 业务与来源 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for op in ops:
        roles = ", ".join(op.get("partnerTypes", ["merchant"]))
        result = {"void": "None", "Buffer": "bytes"}.get(op["result"], op["result"])
        params = " / ".join(
            op.get("requestTypes", [op.get("requestType", op["params"])])
        )
        rows.append(
            f"| {roles} | `{op['resource']}`<br>`{op['id']}` | `{op['method']} {op['path']}` | `{params}` → {op['status']} `{result}` | [{op['title']}]({op['url']}) |"
        )
    rows += [
        "",
        "## 下载、签名与辅助方法",
        "",
        "下载时传入同一客户端取得的原始响应对象。除发票外，下列资源均支持 `download(result)` 和 `download_to_file(result, path)`。",
        "",
        "| 身份 | 下载入口 | 请求所需的响应模型 |",
        "| --- | --- | --- |",
    ]
    for scope, (kind, *models) in DOWNLOADS.items():
        role = "partner" if scope.split(".")[-1].startswith("Partner") else "merchant"
        methods = (
            ["download"] if kind == "invoice" else ["download", "download_to_file"]
        )
        names = "、".join(f"`{scope}.{method}`" for method in methods)
        rows.append(f"| {role} | {names} | {', '.join(models)} |")
    rows += [
        "",
        "| 入口 | 用途 |",
        "| --- | --- |",
        "| `client.preload(orders.query, orders.jsapi)` | 传入本客户端绑定的 V3 方法，预热请求类型和响应校验器，无网络请求 |",
        "| `client.frontend.payment`、`choose_wx_pay`、`transfer` | 支付与商家转账调起 |",
        "| `client.frontend.medical_payment` | 使用本客户端已验签的医保下单结果生成调起参数 |",
        "| `frontend.medical_payment_launch`、`pay_score_confirm_launch` | 医保和支付分 |",
        "| `frontend.mobile_plus_sign_launch`、`parking_service_launch`、`parking_repayment_launch`、`is_parking_repayment_due` | 高速、停车与补缴 |",
        "| `frontend.brand_member_attach`、`brand_member_launch`、`product_coupon_receive_launch`、`product_coupon_use_launch` | 品牌、会员与商品券 |",
        "| `security.decrypt_platform_certificates`、`decrypt_security_echo` | 解密已验签材料 |",
        "| `complaint_image_id`、`medical_id_digest` | 从投诉图片地址取媒体 ID，计算医保身份摘要 |",
        "| `is_known_trade_state`、`is_known_refund_status`、`is_paid_transaction`、`matches_refund_amount` | 订单状态和退款金额辅助核对 |",
        "",
        "## V3 通知",
        "",
        "| 身份 | 场景 | 事件 | 原始类型 | 结果 | 依据 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for event in events:
        rows.append(
            f"| {event['role']} | `{event['scenario']}` | `{event['event']}` | `{event['original']}` | `{event['model']}` | [{event['title']}]({event['url']}) |"
        )
    rows += [
        "",
        "## API v2",
        "",
        "使用 `v2.Credentials` 和对应角色的 V2 客户端。实体位于 `wechatpay_next.v2.api` 和 `wechatpay_next.v2.aio_api`，仿真先用 `SignKeyAPI(sandbox).initialize()` 获取密钥。",
        "",
        "| 客户端 | 方法与原操作名 | HTTP | 双向 TLS | 业务与来源 |",
        "| --- | --- | --- | --- | --- |",
    ]
    clients = {
        "merchant": "Client",
        "partner": "PartnerClient",
        "sandbox": "SandboxClient",
    }
    for row in index_rows():
        rows.append(
            f"| {clients[row['role']]} | `{row['resource']}`<br>`{row['name']}` | `{row['method']} {row['path']}` | {'是' if row['cert'] else '否'} | [{row['title']}]({row['doc']}) |"
        )
    rows += [
        "",
        "V2 通知用 `client.notifications.parse`，普通商户支持 `payment`、`contract_payment`、`refund`、`papay_contract`、`papay_payment`。服务商支持除 `contract_payment` 以外的四种场景，并需传入预期 `sub_mch_id`。调起方法位于 `client.frontend` 和 `client.frontend.papay`。明细辅助方法包括 `v2.find_refund`、`v2.parse_promotions`、`v2.parse_sharing_receivers`、`v2.validate_bill`。需要保留 HTTPX 请求日志时，可显式安装 `v2.H5EntrustLogFilter` 隐去 H5 签约查询串。",
        "",
        "## x402",
        "",
        "使用 `x402.Credentials` 和开发者客户端。订单实体从 `wechatpay_next.x402.api.order` 或 `wechatpay_next.x402.aio_api.order` 导入。`OrderAPI(client).payment_required(result)` 在本地交付一次，两端都无需等待。",
        "",
        f"`OrderAPI(client).preorder` · `{x402['id']}` · `{x402['method']} {x402['path']}` · [开发者预下单]({x402['url']})",
        "",
        "## 已下线",
        "",
    ]
    for row in lines("retired-v3"):
        rows.append(
            f"- [{row['title']}]({row['url']}) · `{row['method']} {row['path']}`，不提供调用入口。"
        )
    return "\n".join(rows) + "\n"


def generate():
    """Assemble all artifacts from this checkout alone."""
    ops = operations()
    models = json.loads((SPEC / "models.json").read_text())
    req = flattened(models["input"])
    res = flattened(models["output"])
    bind_protection(ops, req)
    bind_responses(ops, req, res)
    events = lines("callback_contracts")
    x402 = json.loads((SPEC / "x402.json").read_text())
    results = {*res, "void", "Buffer"}
    for event in events:
        if event["model"] not in res:
            raise ValueError("Unknown notification model for " + event["scenario"])
    for op in ops:
        if op["params"] not in req or op["result"] not in results:
            raise ValueError(op["id"])
    signatures = request_types(ops, req)
    files = x402_sources(x402)
    for name, content in (
        ("operations", {op["id"]: op for op in ops}),
        ("events", events),
        ("rules", {**req, **res}),
        ("x402", x402),
    ):
        const = "ROUTE" if name == "x402" else name.upper()
        files[f"_generated/{name}.py"] = (
            f'"""Generated {name} from spec."""\n{const} = {content!r}\n'
        )
    for response, shapes in ((False, signatures), (True, res)):
        files.update(model_files(ops, events, shapes, models["docs"], response))
    files["_generated/notifications.py"] = notification_types(events)
    for async_mode in (False, True):
        files.update(resource_sources(ops, req, async_mode))
    return files, index(ops, events, x402)


def unexpected_sources(package: Path, expected: Collection[str]) -> list[Path]:
    """Report stale and unknown sources recursively, keeping hand-written files."""
    handwritten = {"models/__init__.py", "_generated/__init__.py"}
    unexpected = [
        path
        for name in (
            "api",
            "aio_api",
            "models",
            "_generated",
            "x402/api",
            "x402/aio_api",
        )
        for path in (package / name).rglob("*")
        if path.is_file()
        and path.suffix in {".py", ".pyi"}
        and (key := path.relative_to(package).as_posix()) not in expected
        and key not in handwritten
    ]
    for protocol in (package, package / "v2", package / "x402"):
        for old in ("async_client.py", "async_client.pyi"):
            if (protocol / old).is_file():
                unexpected.append(protocol / old)
    return sorted(unexpected)


def main():
    """Write generated sources, or report drift without editing them."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files, docs = generate()
    unknown = unexpected_sources(PKG, files)
    if unknown:
        sys.exit(
            "Unexpected sources: "
            + ", ".join(str(path.relative_to(ROOT)) for path in unknown)
        )
    changes = []
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        for path, text in files.items():
            file = dest / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text, encoding="utf-8")
        for cmd in (["check", "--fix", "--select", "F401,I"], ["format"]):
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "ruff",
                    *cmd,
                    "--quiet",
                    "--config",
                    str(ROOT / "pyproject.toml"),
                    str(dest),
                ],
                check=True,
            )
        results = {PKG / name: (dest / name).read_bytes() for name in files}
        results[ROOT / "API.md"] = docs.encode()
        for file, data in results.items():
            if not file.exists() or file.read_bytes() != data:
                changes.append(file)
                if not args.check:
                    file.parent.mkdir(parents=True, exist_ok=True)
                    file.write_bytes(data)
    if args.check and changes:
        sys.exit(
            "Generation drift: " + ", ".join(str(p.relative_to(ROOT)) for p in changes)
        )
    v2 = ROOT / "tools/generate_v2.py"
    subprocess.run([sys.executable, str(v2), *sys.argv[1:]], check=True)


if __name__ == "__main__":
    main()
