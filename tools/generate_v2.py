"""从本仓 V2 契约和字段规则生成两套客户端及共享模型."""

import argparse
import json
import re
import runpy
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "wechatpay_next_py" / "v2"
HEAD = '"""由 tools/generate_v2.py 生成，修改契约后重新生成."""\n'
OPEN = "xdc.apiV2GetSignKey.sign.getSignKey"
PREFIX = "xdc.apiV2Sandbox."


def _doc(doc):
    if doc == "face":
        return (
            "https://pay.wechatpay.cn/wiki/doc/wxfacepay/develop/android/facepay.html"
        )
    if len(doc) == 5:
        return f"https://developer.work.weixin.qq.com/document/path/{doc}"
    return f"https://pay.wechatpay.cn/doc/v2/merchant/{doc}"


def index_rows():
    """按 V2 契约列出正式和仿真入口及其操作 ID."""
    spec = ROOT / "spec"
    rows = [json.loads(s) for s in (spec / "v2.jsonl").read_text("utf8").splitlines()]
    sandbox = json.loads((spec / "v2-sandbox.json").read_text("utf8"))
    for row in rows:
        row.update(
            sandbox=False, method=row.get("method", "POST"), doc=_doc(row["doc"])
        )
    by_name = {r["name"]: r for r in rows}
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
            }
        )
    for row in rows:
        path = "getSignKey" if row["name"] == OPEN else row["name"].removeprefix(PREFIX)
        row["resource"] = re.sub(r"(?<=[a-z0-9])([A-Z])", r"_\1", path).lower()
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
        "micro_detail": "Union[str, dict[str,Any]]",
        "order_detail": "Union[str, dict[str,Any]]",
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
    fields = {
        k: v for k, v in fields.items() if not (row["sandbox"] and k.startswith("sub_"))
    }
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
        models[name] = {**common, **{key: fields[key + "?"] for key in group}}
    return models


def _models(rows):
    rules = runpy.run_path(str(PKG / "_rules.py"))["RULES"]
    if set(rules) != {r["name"] for r in rows if not r["sandbox"]}:
        raise ValueError("V2 request rules and contracts differ")
    out = [
        HEAD,
        """from typing import Any, Literal, Union
from typing_extensions import NotRequired, TypedDict
from ._protocol import Result
""",
    ]
    for r in rows:
        name = r["name"]
        source = name.removeprefix(PREFIX)
        stem = ("Sandbox" if r["sandbox"] else "") + _class(name.split(".")[-1])
        fields = rules.get(source, {})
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
            required = ["return_code", *r["required"]]
            if r["response"] == "signed":
                required.append("sign")
            if not r.get("singleCode") and r["profile"] != "face":
                required.append("result_code")
            for field in required:
                out.append(f"    {field}: str")
            if r["sandbox"]:
                out.append("    sandbox: Literal[True] = True")
    return "\n".join(out)


def _api(rows):
    out = [
        HEAD,
        """from functools import cached_property
from typing_extensions import Unpack, overload
from . import models
from ._client import Session, AsyncSession, Resource, AsyncResource, SandboxSession, AsyncSandboxSession
""",
    ]
    for sandbox in (False, True):
        groups = {}
        for r in rows:
            if r["sandbox"] != sandbox:
                continue
            pieces = (
                r["name"].removeprefix(PREFIX).split(".")[:-1]
                if r["name"] != OPEN
                else []
            )
            path = r["resource"].split(".")[:-1]
            for i in range(len(path) + 1):
                key = "".join(_class(s) for s in pieces[:i])
                children, methods = groups.setdefault(key, ({}, []))
                if i == len(path):
                    methods.append(r)
                else:
                    children[path[i]] = key + _class(pieces[i])
        for mode in ("", "Async"):
            prefix = mode + ("Sandbox" if sandbox else "")
            for group, (children, methods) in groups.items():
                cls = prefix + (group + "API" if group else "Client")
                base = (mode + "Resource") if group else prefix + "Session"
                out.append(f'class {cls}({base}):\n    """微信支付 V2 {cls}."""')
                for attr, child in children.items():
                    typ = prefix + child + "API"
                    parent = "self._session" if group else "self"
                    out.append(f'''    @cached_property
    def {attr}(self) -> "{typ}":
        """返回绑定到当前客户端的 {attr} 资源."""
        return {typ}({parent})''')
                for r in methods:
                    model = r["model"]
                    ret = "models." + model if model not in ("None", "bytes") else model
                    method = (
                        ("async " if mode else "")
                        + "def "
                        + r["resource"].split(".")[-1]
                    )
                    for request in r.get("overloads", ()):
                        out.append(
                            f"    @overload\n    {method}(self, **fields: Unpack[models.{request}]) -> {ret}: ..."
                        )
                    params = (
                        (", **fields: Unpack[models." + r["request"] + "]")
                        if r["request"]
                        else ""
                    )
                    args = "fields" if params else "{}"
                    documentation = f"""        {r["method"]} {r["path"]}。""" + (
                        "需要商户双向证书。" if r["cert"] else ""
                    )
                    if params:
                        documentation += f"\n\n        Args:\n            **fields: {r['request']} 的关键字参数。"
                    documentation += "\n\n        Returns:\n            " + (
                        "已核对摘要、笔数和金额的资金账单原始字节。"
                        if r["name"] == "pay.downloadFundFlow"
                        else "账单文件原始字节。"
                        if ret == "bytes"
                        else "密钥保存在当前仿真客户端，返回 None。"
                        if ret == "None"
                        else "经协议校验的响应，需另核对业务状态。"
                    )
                    documentation += "\n\n        Raises:\n            WeChatPayError: 参数、网络、验签或业务响应异常。"
                    out.append(f'''    {method}(self{params}) -> {ret}:
        """{r["title"]}.

{documentation}
        """
        return {"await " if mode else ""}{"self._session" if group else "self"}._invoke("{r["name"]}",{args},{ret})''')
    return "\n".join(out)


def main():
    """生成 V2 模块或在不写工作区的情况下验证结果."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    rows = index_rows()
    tables = {
        r["name"]: {
            k: v for k, v in r.items() if k not in ("doc", "name", "resource", "title")
        }
        for r in rows
    }
    data = json.loads((ROOT / "spec/v2-sandbox.json").read_text("utf8"))
    outputs = {
        "models.py": _models(rows),
        "_api.py": _api(rows),
        "_routes.py": HEAD
        + "ROUTES = "
        + repr(tables)
        + "\nNEGATIVE_TESTS = "
        + repr(tuple(data["negativeTests"])),
    }
    for path in PKG.glob("*.py"):
        if path.name not in outputs and path.read_text("utf8").startswith(HEAD):
            raise SystemExit(f"Unexpected generated V2 source {path}")
    for filename, source in outputs.items():
        path = PKG / filename
        for command in (
            ["check", "--fix-only", "--quiet", "--select", "I,F401"],
            ["format"],
        ):
            source = subprocess.run(
                ["ruff", *command, "--stdin-filename", str(path), "-"],
                cwd=ROOT,
                input=source,
                text=True,
                stdout=subprocess.PIPE,
                check=True,
            ).stdout
        if check:
            if not path.exists() or path.read_text("utf8") != source:
                raise SystemExit(f"Outdated V2 source {path}")
        else:
            path.write_text(source, encoding="utf8")


if __name__ == "__main__":
    main()
