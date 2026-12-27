"""从本仓 V2 契约和字段规则生成角色客户端、双端业务类和共享模型."""

import argparse
import json
import keyword
import re
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Collection

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "wechatpay_next" / "v2"
HEAD = '"""由 tools/generate_v2.py 生成，修改契约后重新生成."""\n'
OPEN = "xdc.apiV2GetSignKey.sign.getSignKey"
PREFIX = "xdc.apiV2Sandbox."


def _doc(doc, role):
    if doc == "face":
        return (
            "https://pay.wechatpay.cn/wiki/doc/wxfacepay/develop/android/facepay.html"
        )
    if len(doc) == 5:
        return f"https://developer.work.weixin.qq.com/document/path/{doc}"
    return f"https://pay.weixin.qq.com/doc/v2/{role}/{doc}.md"


def _rows(file):
    return [
        json.loads(s) for s in (ROOT / "spec" / file).read_text("utf8").splitlines()
    ]


def index_rows():
    """按 V2 契约列出正式和仿真入口及其操作 ID."""
    spec = ROOT / "spec"
    rows = _rows("v2.jsonl")
    by_name = {r["name"]: r for r in rows}
    if len(rows) != len(by_name) or any(r["role"] != "merchant" for r in rows):
        raise ValueError("Invalid V2 merchant contracts")
    for overlay in _rows("v2-partner.jsonl"):
        if (
            overlay["role"] != "partner"
            or overlay["subMerchant"] not in ("none", "optional", "required", "choice")
            or not isinstance(overlay["subApp"], bool)
            or overlay["name"] not in by_name
        ):
            raise ValueError("Invalid V2 partner contract")
        rows.append({**by_name[overlay["name"]], **overlay})
    sandbox = json.loads((spec / "v2-sandbox.json").read_text("utf8"))
    for row in rows:
        row.update(
            sandbox=False,
            method=row.get("method", "POST"),
            doc=_doc(row["doc"], row["role"]),
        )
    for name, route in sandbox["routes"].items():
        if name == OPEN:
            base = dict(
                title="获取签名密钥",
                response="optional",
                required=["sandbox_signkey"],
                profile="merchantOnly",
                algorithm="MD5",
                method="POST",
            )
        else:
            base = by_name[name.removeprefix(PREFIX)]
        rows.append(
            {
                **base,
                **route,
                "name": name,
                "title": "仿真" + base["title"],
                "doc": sandbox["doc"],
                "sandbox": True,
                "role": sandbox["role"],
                "checked": sandbox["checked"],
            }
        )
    targets = set()
    operations = set()
    for row in rows:
        module, entity, method = row["api"].split(".")
        if not all(
            re.fullmatch("[a-z][a-z0-9_]*", part) and not keyword.iskeyword(part)
            for part in (module, entity, method)
        ):
            raise ValueError("Invalid V2 method path")
        cls = (
            ("Partner" if row["role"] == "partner" else "")
            + entity.title().replace("_", "")
            + "API"
        )
        target = f"{module}.{entity}.{cls}.{method}"
        identity = (row["role"], row["name"])
        if (
            identity in operations
            or target in targets
            or (row["role"] == "sandbox") != row["sandbox"]
            or (module == "sandbox") != row["sandbox"]
        ):
            raise ValueError(f"Invalid or conflicting V2 entry {target}")
        targets.add(target)
        operations.add(identity)
        row["resource"] = target
    return rows


def _type(rule):
    if isinstance(rule, tuple):
        return "Literal[" + ",".join(map(repr, rule)) + "]"
    return {
        "amount": "int",
        "int32": "int",
        "uint": "int",
        "one": "Literal[1]",
        "serial": "Union[int, str]",
        "micro_detail": "Union[str, dict[str,Any], list[dict[str,Any]]]",
        "order_detail": "Union[str, dict[str,Any], list[dict[str,Any]]]",
        "scene": "Union[str,dict[str,Any]]",
        "json": "Union[str,dict[str,Any]]",
        "trades": "list[dict[str,Any]]",
        "receiver": "dict[str,Any]",
        "account": "dict[str,Any]",
        "allocations": "list[dict[str,Any]]",
        "key": "GetPublicKeyResponse",
    }.get(rule, "str")


def _class(name):
    return name[0].upper() + name[1:]


def _request_models(row, fields):
    """保留原始请求类型，同时按每种有效标识组合生成重载专用类型."""
    models = {row["request"]: fields}
    if "identifiers" not in row:
        return models
    choices = row["identifiers"]
    selectors = {key for group in choices for key in group}
    if (
        len(choices) < 2
        or len({frozenset(g) for g in choices}) != len(choices)
        or any(not g or len(set(g)) != len(g) for g in choices)
        or any(key + "?" not in fields for key in selectors)
    ):
        raise ValueError(f"Invalid V2 identifier choices for {row['name']}")
    common = {k: v for k, v in fields.items() if k.rstrip("?") not in selectors}
    for group in choices:
        suffix = "And".join(key.title().replace("_", "") for key in group)
        name = row["request"].removesuffix("Request") + "By" + suffix + "Request"
        shared = common.copy()
        if row.get("subMerchant") == "choice" and "brand_mch_id" in group:
            shared.pop("sub_appid?", None)
        models[name] = {**shared, **{key: fields[key + "?"] for key in group}}
    return models


def _models(rows):
    definitions = runpy.run_path(str(PKG / "_rules.py"))
    rules = definitions["RULES"]
    if set(rules) != {r["name"] for r in rows if not r["sandbox"]}:
        raise ValueError("V2 request rules and contracts differ")
    out = [
        HEAD,
        """from typing import Any, ClassVar, Literal, Union
from typing_extensions import NotRequired, TypedDict
from ._protocol import Result
""",
    ]
    stems = set()
    for r in rows:
        name = r["name"]
        source = name.removeprefix(PREFIX)
        prefix = {"merchant": "", "partner": "Partner", "sandbox": "Sandbox"}[r["role"]]
        stem = prefix + r.get("modelPrefix", "") + _class(name.split(".")[-1])
        if not re.fullmatch("[A-Z][a-zA-Z0-9]*", stem) or stem in stems:
            raise ValueError(f"Invalid or conflicting V2 model {stem}")
        stems.add(stem)
        fields = definitions["request_fields"](source, r) if name != OPEN else {}
        r["request"] = stem + "Request" if fields else None
        r["model"] = stem + "Response"
        if r["response"] == "bill":
            r["model"] = "bytes"
        if name == OPEN:
            r["model"] = "None"
        if fields:
            requests = _request_models(r, fields)
            r["overloads"] = list(requests)[1:]
            for request, shape in requests.items():
                title = r["title"] + "的请求字段"
                if {
                    "total_fee",
                    "total_amount",
                    "amount",
                    "return_amount",
                    "receivers",
                } & shape.keys():
                    title += "，金额单位为分"
                out.append(f'class {request}(TypedDict):\n    """{title}."""')
                for key, rule in shape.items():
                    kind = _type(rule)
                    if key.endswith("?"):
                        kind = f"NotRequired[{kind}]"
                    out.append(f"    {key.rstrip('?')}: {kind}")
        if r["model"] not in ("None", "bytes"):
            out.append(
                f'class {r["model"]}(Result):\n    """{r["title"]}的响应，保留 XML 字段原文."""'
            )
            if "receivers" in r["required"]:
                layout = r.get("sharingFormat")
                if layout != (
                    "query" if name == "pay.profitSharingQuery" else r["role"]
                ):
                    raise ValueError(f"Invalid receiver format for {r['role']}.{name}")
                out.append(f'    _sharing_format: ClassVar[str] = "{layout}"')
            required = ["return_code", *r["required"]]
            if r["response"] == "signed":
                required.append("sign")
                if r.get("subMerchant") == "required":
                    required.append("sub_mch_id")
            if not r.get("singleCode") and r["profile"] != "face":
                required.append("result_code")
            for field in required:
                out.append(f"    {field}: str")
            if r["sandbox"]:
                out.append("    sandbox: Literal[True] = True")
    return "\n".join(out)


def _method(row, asynchronous):
    model = row["model"]
    ret = "models." + model if model not in ("None", "bytes") else model
    method = (
        ("async " if asynchronous else "") + "def " + row["resource"].split(".")[-1]
    )
    out = []
    for request in row.get("overloads", ()):
        out.append(
            f"    @overload\n    {method}(self, **fields: Unpack[models.{request}]) -> {ret}: ..."
        )
    params = f", **fields: Unpack[models.{row['request']}]" if row["request"] else ""
    documentation = f"{row['method']} {row['path']}。"
    if row["cert"]:
        documentation += "需要商户双向证书。"
    if params:
        documentation += (
            f"\n\n        Args:\n            **fields: {row['request']} 的关键字参数。"
        )
    documentation += "\n\n        Returns:\n            " + (
        "已核对摘要、笔数和金额的资金账单原始字节。"
        if row["name"] == "pay.downloadFundFlow"
        else "账单文件原始字节。"
        if ret == "bytes"
        else "密钥保存在当前仿真客户端，返回 None。"
        if ret == "None"
        else "经协议校验的响应，需另核对业务状态。"
    )
    documentation += "\n\n        Raises:\n            WeChatPayError: 参数、网络、验签或业务响应异常。"
    out.append(f'''    {method}(self{params}) -> {ret}:
        """{row["title"]}.

        {documentation}
        """
        return {"await self._client._ainvoke" if asynchronous else "self._client._invoke"}("{row["name"]}",{"fields" if params else "{}"},{ret})''')
    return "\n".join(out)


def _api(rows):
    files = {}
    clients = [HEAD, "from ._client import Session, PartnerSession, SandboxSession"]
    types = {}
    for role, label, title in (
        ("merchant", "", "普通商户"),
        ("partner", "Partner", "服务商"),
        ("sandbox", "Sandbox", "仿真"),
    ):
        name = types[role] = label + "Client"
        clients.append(f'''class {name}({label}Session):
    """微信支付 V2 {title}客户端，支持同步和异步业务类."""

    _role = "{role}"''')
    groups = {}
    for row in rows:
        module, entity, cls, _ = row["resource"].split(".")
        groups.setdefault(f"{module}/{entity}", {}).setdefault(cls, []).append(row)
    for folder in ("api", "aio_api"):
        files[f"{folder}/__init__.py"] = HEAD
        for module, classes in groups.items():
            files[f"{folder}/{module.split('/')[0]}/__init__.py"] = HEAD
            out = [
                HEAD,
                "from typing_extensions import Unpack, overload",
                "from ... import models",
                "from ...client import " + ", ".join(types.values()),
                "from ..._client import Resource",
            ]
            for cls, methods in classes.items():
                client = types[methods[0]["role"]]
                out.append(f'''class {cls}(Resource[{client}]):
    """绑定一个 V2 {client}，复用该客户端的凭据和会话."""

    _client_type = {client}''')
                out.extend(_method(row, folder == "aio_api") for row in methods)
            files[f"{folder}/{module}.py"] = "\n".join(out)
    files["client.py"] = "\n".join(clients)
    return files


def generate():
    """给同步和异步业务类、模型与运行时路由提供同一份角色契约."""
    rows = index_rows()

    def table(partners):
        return {
            r["name"]: {
                k: v
                for k, v in r.items()
                if k
                not in (
                    "doc",
                    "name",
                    "title",
                    "api",
                    "checked",
                    "relatedDocs",
                    "modelPrefix",
                )
            }
            for r in rows
            if (r["role"] == "partner") == partners
        }

    data = json.loads((ROOT / "spec/v2-sandbox.json").read_text("utf8"))
    tables = (
        HEAD
        + "ROUTES = "
        + repr(table(False))
        + "\nPARTNER_ROUTES = "
        + repr(table(True))
        + "\nNEGATIVE_TESTS = "
        + repr(tuple(data["negativeTests"]))
    )
    return {"models.py": _models(rows), "_routes.py": tables, **_api(rows)}


def unexpected_sources(package: Path, expected: Collection[str]) -> list[Path]:
    """递归核对两端业务目录及原有生成模块，保留手写协议层."""
    extras = []
    for path in package.rglob("*"):
        if path.suffix not in (".py", ".pyi") or not path.is_file():
            continue
        relative = path.relative_to(package)
        if relative.as_posix() not in expected and (
            relative.parts[0] in ("api", "aio_api")
            or path.read_text("utf8").startswith(HEAD)
        ):
            extras.append(path)
    return sorted(extras)


def main():
    """生成 V2 模块或在不写工作区的情况下验证结果."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    outputs = generate()
    extras = unexpected_sources(PKG, outputs.keys())
    if extras:
        raise SystemExit(
            "Unexpected generated V2 sources: " + ", ".join(map(str, extras))
        )
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for filename, source in outputs.items():
            path = folder / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(source, encoding="utf8")
        for command in (["check", "--fix", "--select", "I,F401"], ["format"]):
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "ruff",
                    *command,
                    "--quiet",
                    "--config",
                    str(ROOT / "pyproject.toml"),
                    str(folder),
                ],
                cwd=ROOT,
                check=True,
            )
        for filename in outputs:
            path = PKG / filename
            content = (folder / filename).read_bytes()
            if not path.exists() or path.read_bytes() != content:
                if check:
                    raise SystemExit(f"Outdated V2 source {path}")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)


if __name__ == "__main__":
    main()
