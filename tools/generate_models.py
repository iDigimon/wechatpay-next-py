"""Compile V3 schema types, field documentation and lazy public model modules."""

import keyword
import re


def snake(name):
    """Make Python keywords unambiguous without altering wire names."""
    name = re.sub("([a-z0-9])([A-Z])", r"\1_\2", name).lower()
    return name + "_" if keyword.iskeyword(name) else name


def annotation(rule, models):
    """Translate scalar, enum, nested and repeated declarations."""
    if isinstance(rule, list):
        if isinstance(rule[0], list):
            return f"list[{annotation(rule[0], models)}]"
        return "Literal[" + ",".join(map(repr, rule)) + "]"
    if rule.endswith("[]"):
        return f"list[{annotation(rule[:-2], models)}]"
    if rule in models:
        return rule
    kind = rule.partition(":")[0]
    if kind in {"integer", "int32", "positive", "uint", "positiveInt32"}:
        return "int"
    if rule in {"int64Id", "uint64", "mobilePlateColor"}:
        return "Union[int,str]"
    return {
        "binary": "bytes",
        "boolean": "bool",
        "trueOnly": "Literal[True]",
        "papayDays": "Literal[1,2,3]",
    }.get(rule, "str")


def request_types(ops, shapes):
    """Enforce both route selectors and single-operation exclusive alternatives."""
    result = dict(shapes)
    for op in ops:
        name = op["params"]
        shape = shapes[name]
        selectors = set(shape.get("$oneOf", []))
        path_fields = set(re.findall(r"{(\w+)}", op["path"]))
        if op.get("selector"):
            path_fields.add(op["selector"])
        selected = selectors & path_fields
        if not selectors:
            continue
        if len(selected) > 1:
            raise ValueError(f"Ambiguous selector for {op['id']}")
        choices = []
        for key in sorted(selected or selectors):
            typed = (
                name.removesuffix("Params")
                + "By"
                + key.title().replace("_", "")
                + "Params"
            )
            paired = shape.get("$paired", {})
            narrowed = dict(shape)
            for field in sorted(selectors | set(paired.values())):
                rule = narrowed.pop(field + "?")
                if field == key or field == paired.get(key):
                    narrowed[field] = rule
            if typed in result and result[typed] != narrowed:
                raise ValueError(f"Conflicting shape for {typed}")
            result[typed] = narrowed
            choices.append(typed)
        if selected:
            op["requestType"] = choices[0]
            op["selector"] = next(iter(selected))
        else:
            op["requestTypes"] = choices
    return result


def ordered(shapes):
    """Emit dependencies first so TypedDict can resolve NotRequired at import."""
    done, stack = set(), set()

    def visit(name):
        if name in done:
            return
        if name in stack:
            raise ValueError(f"Cyclic field type {name}")
        stack.add(name)
        for reference in references(shapes[name], shapes):
            yield from visit(reference)
        stack.remove(name)
        done.add(name)
        yield name, shapes[name]

    for name in shapes:
        yield from visit(name)


def references(shape, shapes):
    """Find the model dependencies of one declaration."""
    for field, rule in shape.items():
        if not field.startswith("$") and isinstance(rule, str):
            reference = rule.removesuffix("[]")
            if reference in shapes:
                yield reference


def model_files(ops, events, shapes, descriptions, response):
    """Group models by product, sharing the transitive dependencies of products."""
    users = {name: set() for name in shapes}
    origin, protected = {}, set()

    def mark(name, group):
        if name not in users or group in users[name]:
            return
        users[name].add(group)
        for ref in references(shapes[name], shapes):
            mark(ref, group)

    for op in ops:
        group = snake(op["name"].removeprefix("partner.").split(".")[0])
        if response:
            mark(op["result"], group)
            continue
        base = op["params"]
        mark(base, group)
        for name in op.get("requestTypes") or [op.get("requestType", base)]:
            origin[name] = base
            mark(name, group)
        for path in op.get("encrypt", []):
            model = base
            *parents, leaf = path.replace("[]", "").split(".")
            for field in parents:
                shape = shapes[model]
                model = shape.get(field, shape.get(field + "?")).removesuffix("[]")
            protected.add((model, leaf))
    if response:
        for event in events:
            mark(event["model"], "callback")
    for name in shapes:
        if not users[name]:
            mark(name, "other")
    groups = {
        name: next(iter(tags)) if len(tags) == 1 else "shared"
        for name, tags in users.items()
    }
    facade = "responses" if response else "requests"
    files = {}
    body = [
        '"""Generated public model names. Resolve each product only on first use."""',
        "from importlib import import_module",
        "from typing import TYPE_CHECKING",
        f"_GROUPS = {groups!r}",
        "if not TYPE_CHECKING:",
        "    __all__ = list(_GROUPS)",
        "def __dir__() -> list[str]:",
        '    """List public models without importing any product."""',
        "    return sorted(set(globals()).union(_GROUPS))",
        "if TYPE_CHECKING:",
    ]
    if response:
        body.insert(3, "from . import Response as Response")
    for group in sorted(set(groups.values())):
        module = f"_{facade}_{group}"
        files[f"models/{module}.py"] = model_source(
            shapes, descriptions, response, group, groups, origin, protected
        )
        names = [f"{name} as {name}" for name, tag in groups.items() if tag == group]
        body.append(f"    from .{module} import {', '.join(names)}")
    body += [
        "else:",
        "    def __getattr__(name: str) -> type:",
        '        """Resolve only declared names and cache the original class."""',
        "        if name not in _GROUPS:",
        '            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")',
        f'        module = import_module("._{facade}_" + _GROUPS[name], __package__)',
        "        return globals().setdefault(name, getattr(module, name))",
    ]
    files[f"models/{facade}.py"] = "\n".join(body)
    return files


def notification_types(events):
    """Describe every literal scenario and keep dynamic endpoints usable."""
    scenarios = {}
    for event in events:
        scenario = event["scenario"]
        scenarios.setdefault(scenario, set()).add("res." + event["model"])
        if scenario.startswith("partner_invoice_"):
            scenarios.setdefault("partner_invoice", set()).add("res." + event["model"])
    body = [
        '"""Generated notification signatures from verified callback scenarios."""',
        "from __future__ import annotations",
        "from typing import Literal, Mapping, Optional, Protocol, Union, overload",
        "from pydantic import BaseModel",
        "from ..models import responses as res",
        "from ..callback import Notification",
        "class ParseNotification(Protocol):",
        '    """Map a trusted endpoint name to its possible plaintext types."""',
    ]
    for scenario, models in [*scenarios.items(), (None, {"BaseModel"})]:
        key = f"Literal[{scenario!r}]" if scenario else "str"
        value = ", ".join(sorted(models))
        if len(models) > 1:
            value = f"Union[{value}]"
        body += [
            "    @overload",
            f"    def __call__(self, scenario: {key}, headers: Mapping[str,str], raw_body: bytes, *, sub_mchid: Optional[str] = None) -> Notification[{value}]: ...",
        ]
    return "\n".join(body)


def field_doc(base, shape, key, rule, shapes, descriptions, protected, response):
    """Combine business meaning with constraints enforced by this SDK."""
    name = key.rstrip("?")
    label = f"{base}.{name}"
    description = descriptions.get(label, descriptions.get(name))
    if not description or description == name:
        raise ValueError(f"Missing description for {label}")
    optional = key.endswith("?")
    if response:
        qualifiers = ["可省略" if optional else "必返"]
    elif name in shape.get("$oneOf", []) and optional:
        others = "、".join(k for k in shape["$oneOf"] if k != name)
        qualifiers = [f"与 {others} 必须且只能选一项"]
    elif name in shape.get("$anyOf", []):
        qualifiers = ["、".join(shape["$anyOf"]) + " 中至少填一项"]
    elif optional and any(
        word in description for word in ("必填", "必须", "禁填", "禁止", "不得填")
    ):
        qualifiers = []
    else:
        qualifiers = ["选填" if optional else "必填"]
    if isinstance(rule, str):
        kind, _, limit = rule.removesuffix("[]").partition(":")
        if limit and kind in {"string", "text", "url", "bytes"}:
            unit = "个 UTF-8 字节" if kind == "bytes" else "个字符"
            prefix = "每项" if rule.endswith("[]") else ""
            qualifiers.append(f"{prefix}最多 {limit} {unit}")
        if limit and kind == "positive":
            qualifiers.append(f"范围 1 至 {limit}")
        maximum = shapes.get(kind, {}).get("$maxJsonBytes")
        if maximum:
            qualifiers.append(f"JSON 编码后最多 {maximum} 字节")
    for first, second in shape.get("$paired", {}).items():
        if name in {first, second}:
            qualifiers.append(f"与 {second if name == first else first} 成对填写")
    if name in shape.get("$dependentRequired", {}):
        qualifiers.append(
            "填写时还需提供 " + "、".join(shape["$dependentRequired"][name])
        )
    if (base, name) in protected and "加密" not in description:
        qualifiers.append("由 SDK 按接口要求加密")
    qualifiers = [value for value in qualifiers if value not in description]
    suffix = "，".join(qualifiers) + "。" if qualifiers else ""
    return description.rstrip("。") + "。" + suffix


def model_source(shapes, descriptions, response, group, groups, origin, protected):
    """Render field documentation and public type declarations."""
    body = [
        '"""Generated business models. Edit spec/models.json to regenerate."""',
        "from typing import Literal, Union",
    ]
    if response:
        body += [
            "from typing import Optional",
            "from pydantic import Field",
            "from . import Response",
        ]
    else:
        body += ["from typing_extensions import NotRequired,TypedDict"]
    facade = "responses" if response else "requests"
    imports = set()
    for name, shape in shapes.items():
        if groups[name] == group:
            imports.update(
                ref for ref in references(shape, shapes) if groups[ref] != group
            )
    for ref in sorted(imports):
        body.append(f"from ._{facade}_{groups[ref]} import {ref}")
    for name, shape in ordered(shapes):
        if groups[name] != group:
            continue
        parent = "Response" if response else "TypedDict"
        body.append(f"class {name}({parent}):")
        fields, docs = [], []
        for key, rule in shape.items():
            if key.startswith("$"):
                continue
            wire = key.rstrip("?")
            field = snake(wire)
            typ = annotation(rule, shapes)
            base = origin.get(name, name)
            description = field_doc(
                base, shape, key, rule, shapes, descriptions, protected, response
            )
            docs.append(f"        {field}: {description}")
            default = ""
            if key.endswith("?"):
                typ = f"Optional[{typ}]" if response else f"NotRequired[{typ}]"
                if response:
                    default = " = None"
            if field != wire and response:
                default = f" = Field({'None, ' if default else ''}alias={wire!r})"
            fields.append(f"    {field}: {typ}{default}")
        doc = f"{name} {'响应' if response else '请求'}字段."
        if docs:
            doc += "\n\n    Attributes:\n" + "\n".join(docs) + "\n    "
        body.append('    """' + doc.replace(chr(92), chr(92) * 2) + '"""')
        body.extend(fields)
    # Preserve the public pickle path even when a product moves to another file.
    local = ", ".join(name for name in shapes if groups[name] == group)
    body += [
        f"for _model in ({local},):",
        f'    _model.__module__ = f"{{__package__}}.{facade}"',
    ]
    return "\n".join(body)
