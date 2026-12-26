"""Compile the local protocol snapshot to typed resources and an API reference."""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from collections.abc import Collection
from dataclasses import dataclass
from dataclasses import field as data_field
from pathlib import Path

if __package__:
    from .generate_models import model_files, notification_types, request_types, snake
    from .generate_v2 import index_rows
    from .protection import bind_protection
    from .response_bindings import bind_responses
else:
    from generate_models import model_files, notification_types, request_types, snake
    from generate_v2 import index_rows
    from protection import bind_protection
    from response_bindings import bind_responses


ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "wechatpay_next_py"
SPEC = ROOT / "spec"


def lines(file):
    """Load a contract file in declaration order."""
    return [
        json.loads(line) for line in (SPEC / (file + ".jsonl")).read_text().splitlines()
    ]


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
    seen = set()
    for op in result:
        if (op["method"], op["path"]) in retired:
            raise ValueError("Retired operation " + op["id"])
        # Stable operation IDs identify wire contracts. Only names define the SDK tree.
        if op["name"].startswith("partner.") != (op["role"] == "partner"):
            raise ValueError("Role and resource name disagree for " + op["id"])
        parts = op["name"].removeprefix("partner.").split(".")
        op["resource"] = ".".join(map(snake, parts))
        if (
            op["id"] in seen
            or not op["path"].startswith("/v3/")
            or not all(re.fullmatch("[a-z][a-zA-Z0-9]*", part) for part in parts)
        ):
            raise ValueError("Invalid or duplicate operation " + op["id"])
        seen.add(op["id"])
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


@dataclass
class ResourceNode:
    """A URL prefix may expose both its own operation and child resources."""

    children: dict = data_field(default_factory=dict)
    routes: list = data_field(default_factory=list)


# Dynamic files have no fixed API URL. Bind them to the appropriate resources
# while keeping the originating client's verified download grants authoritative.
DOWNLOADS = {
    "merchant.bill": ("bill", "Bill", "ProfitSharingBill"),
    "partner.bill": ("bill", "Bill", "SubMerchantBill", "ProfitSharingBill"),
    "partner.ecommerce.bill": (
        "ecommerce_bill",
        "Bill",
        "SubMerchantBill",
        "ProfitSharingBill",
    ),
    "merchant.marketing.favor.stocks": ("favor_flow", "FavorFlow"),
    "partner.marketing.favor.stocks": ("favor_flow", "FavorFlow"),
    "merchant.fund_app.mch_transfer.elec_sign": ("receipt", "TransferReceipt"),
    "merchant.transfer.bill_receipt": (
        "batch_receipt",
        "LegacyBatchReceipt",
        "LegacyDetailReceipt",
    ),
    "partner.new_tax_control_fapiao.fapiao_applications.fapiao_files": (
        "invoice",
        "InvoiceFiles",
    ),
}


def download_methods(scope, prefix, wait):
    """Expose the existing verified download manager under the product resource."""
    kind, *models = DOWNLOADS[scope]
    if kind == "invoice":
        return [
            f"    {prefix}def download(self, result: res.InvoiceFiles, *, fapiao_id: str, openid: str, invoice_no: str,",
            '        invoice_code: Optional[str] = None, file_format: Optional[Literal["PDF","XML","OFD"]] = None,',
            "        **limits: Unpack[DownloadLimits]) -> bytes:",
            '        """用本客户端已验签的发票信息和指定的发票标识下载文件，校验失败时抛出 WeChatPayError."""',
            f"        return {wait}self._client.download.invoice(result, fapiao_id=fapiao_id, openid=openid, invoice_no=invoice_no,",
            "            invoice_code=invoice_code, file_format=file_format, **limits)",
        ]
    types = ", ".join("res." + name for name in models)
    typ = f"Union[{types}]" if len(models) > 1 else types
    return [
        f"    {prefix}def download(self, result: {typ}, **limits: Unpack[DownloadLimits]) -> bytes:",
        '        """下载本客户端取得的原始结果对应的文件，校验失败时抛出 WeChatPayError."""',
        f"        return {wait}self._client.download.{kind}(result, **limits)",
        f"    {prefix}def download_to_file(self, result: {typ}, path: Union[str, PathLike[str]], **limits: Unpack[DownloadLimits]) -> int:",
        '        """校验后写入新文件并返回字节数，凭据无效或文件已存在时抛出 WeChatPayError."""',
        f"        return {wait}self._client.download._to_file({kind!r}, result, path, **limits)",
    ]


def response_type(op):
    """Render the return type for a single HTTP operation."""
    return {"void": "None", "Buffer": "bytes"}.get(op["result"], "res." + op["result"])


def resource_method(key, routes, shapes, prefix, wait):
    """Preserve route-specific types when one method accepts several identifiers."""
    first = routes[0]
    param = first["params"]
    results = list(dict.fromkeys(map(response_type, routes)))
    typ = results[0] if len(results) == 1 else f"Union[{', '.join(results)}]"
    members = []
    if len(routes) > 1:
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
            f"            return {wait}self._client._execute({op['id']!r}, fields)",
        ]
    members.append(
        f"        return {wait}self._client._execute({routes[-1]['id']!r}, fields)"
    )
    return members


def resource_sources(ops, shapes, async_mode):
    """Build role-specific clients and lazy, typed resource properties."""
    folder = "aio_api" if async_mode else "api"
    prefix, wait = ("async ", "await ") if async_mode else ("", "")
    header = [
        '"""Generated resources. Edit spec and tools/generate.py to regenerate."""',
        "from __future__ import annotations",
        "from functools import cached_property",
    ]
    executor = "AsyncExecutor" if async_mode else "Executor"
    root = header + [
        "from typing import TYPE_CHECKING",
        f"from ..core.resource import {executor}",
    ]
    modules = {}
    downloads = set()
    for role in ("merchant", "partner"):
        tree = ResourceNode()
        for op in ops:
            if op["role"] != role:
                continue
            node = tree
            for key in op["resource"].split("."):
                node = node.children.setdefault(key, ResourceNode())
            node.routes.append(op)
        properties = []
        for group, branch in tree.children.items():
            module = role + "_" + group
            body = [
                *header,
                "from os import PathLike",
                "from typing import Literal, Optional, Union, overload",
                "from typing_extensions import Unpack",
                "from ..core.download import DownloadLimits",
                f"from ..core.resource import Resource, {executor}",
                "from ..models import requests as req, responses as res",
            ]

            def render(node, path):
                """Emit nested classes before their parents."""
                cls = "".join(k.title().replace("_", "") for k in path) + "API"
                scope = ".".join(path)
                members = [
                    f"class {cls}(Resource[{executor}]):",
                    f'    """{scope} 资源."""',
                ]
                if node.routes:
                    members += resource_method(
                        "__call__", node.routes, shapes, prefix, wait
                    )
                for key, child in node.children.items():
                    if child.children:
                        sub = render(child, path + [key])
                        members += [
                            "    @cached_property",
                            f"    def {key}(self) -> {sub}:",
                            f'        """访问 {key} 资源."""',
                            f"        return self.__dict__.setdefault({key!r}, {sub}(self._client))",
                        ]
                    else:
                        members += resource_method(
                            key, child.routes, shapes, prefix, wait
                        )
                if scope in DOWNLOADS:
                    if node.children.keys() & {"download", "download_to_file"}:
                        raise ValueError(f"Download path collision for {scope}")
                    downloads.add(scope)
                    members += download_methods(scope, prefix, wait)
                body.extend(members)
                return cls

            cls = render(branch, [role, group])
            modules[f"{folder}/{module}.py"] = "\n".join(body)
            root += ["if TYPE_CHECKING:", f"    from .{module} import {cls}"]
            properties += [
                "    @cached_property",
                f"    def {group}(self) -> {cls}:",
                f'        """访问 {group} 资源."""',
                f"        from .{module} import {cls}",
                f"        return self.__dict__.setdefault({group!r}, {cls}(self))",
            ]
        root += [
            f"class {role.title()}Resources({executor}):",
            f'    """{role} 业务目录."""',
            *properties,
        ]
    if downloads != DOWNLOADS.keys():
        raise ValueError(f"Missing download resources: {DOWNLOADS.keys() - downloads}")
    modules[f"{folder}/__init__.py"] = "\n".join(root)
    return modules


def index(ops, events, x402):
    """Build the user-facing index from public Python names."""
    rows = [
        "# 微信支付 Python API 索引",
        "",
        "由本仓协议快照生成。同步和异步使用相同的资源路径，异步方法需要 await。来源链接沿用参考项目的记录，实际权限以账户开通情况为准。",
        "",
        "## API v3",
        "",
        "普通商户使用 Client，合作伙伴使用 PartnerClient。直连查单用 `client.pay.transactions(out_trade_no=number)`，服务商查单用 `partner.pay.partner.transactions(sub_mchid=mch, transaction_id=number)`。相同方法按传入的单号选择路径。表中的伙伴类型是契约允许的身份。",
        "",
        "| 身份 | 方法 | HTTP | 请求 → 结果 | 业务与来源 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for op in ops:
        roles = ", ".join(op.get("partnerTypes", ["merchant"]))
        result = {"void": "None", "Buffer": "bytes"}.get(op["result"], op["result"])
        params = " / ".join(
            op.get("requestTypes", [op.get("requestType", op["params"])])
        )
        rows.append(
            f"| {roles} | `{op['resource']}` | `{op['method']} {op['path']}` | `{params}` → {op['status']} `{result}` | [{op['title']}]({op['url']}) |"
        )
    rows += [
        "",
        "## 下载、签名与辅助方法",
        "",
        "下载时传入同一客户端取得的原始响应对象。除发票外，下列资源均支持 `download(result)` 和 `download_to_file(result, path)`。也可继续使用 `client.download` 下的独立方法。",
        "",
        "| 身份 | 下载入口 | 请求所需的响应模型 |",
        "| --- | --- | --- |",
    ]
    for scope, (kind, *models) in DOWNLOADS.items():
        role, path = scope.split(".", 1)
        methods = (
            ["download"] if kind == "invoice" else ["download", "download_to_file"]
        )
        names = "、".join(f"`{path}.{method}`" for method in methods)
        rows.append(f"| {role} | {names} | {', '.join(models)} |")
    rows += [
        "",
        "| 入口 | 用途 |",
        "| --- | --- |",
        "| `client.preload` | 按完整操作路径预热 V3 资源、请求类型和响应校验器，无网络请求 |",
        "| `client.download.bill`、`ecommerce_bill` | 普通账单和平台收付通账单 |",
        "| `client.download.receipt`、`batch_receipt`、`favor_flow` | 转账回单、批次回单、代金券明细 |",
        "| `client.download.invoice`、`to_file` | 发票下载，或将非发票文件校验后写入新路径 |",
        "| `client.frontend.payment`、`choose_wx_pay`、`transfer` | 支付与商家转账调起 |",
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
        "| 客户端 | 方法 | HTTP | 双向 TLS | 业务与来源 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in index_rows():
        rows.append(
            f"| {'SandboxClient' if row['sandbox'] else 'Client'} | `{row['resource']}` | `{row['method']} {row['path']}` | {'是' if row['cert'] else '否'} | [{row['title']}]({row['doc']}) |"
        )
    rows += [
        "",
        "V2 通知用 `client.notifications.parse`，场景为 `payment`、`contract_payment`、`refund`、`papay_contract`、`papay_payment`。调起方法位于 `client.frontend` 和 `client.frontend.papay`。明细辅助方法包括 `v2.find_refund`、`v2.parse_promotions`、`v2.parse_sharing_receivers`、`v2.validate_bill`。需要保留 HTTPX 请求日志时，可显式安装 `v2.H5EntrustLogFilter` 隐去 H5 签约查询串。",
        "",
        "## x402",
        "",
        f"`client.preorder` · `{x402['method']} {x402['path']}` · [开发者预下单]({x402['url']})",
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
    files = {}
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
    return sorted(
        path
        for name in ("api", "aio_api", "models", "_generated")
        for path in (package / name).rglob("*")
        if path.is_file()
        and path.suffix in {".py", ".pyi"}
        and (key := path.relative_to(package).as_posix()) not in expected
        and key not in handwritten
    )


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
