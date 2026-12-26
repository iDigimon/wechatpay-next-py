"""Bind V3 request encryption to verified model paths by operation ID."""

import json
from pathlib import Path

SPEC = Path(__file__).resolve().parents[1] / "spec" / "protection.json"


def _unique_ids(pairs):
    operations = {}
    for key, value in pairs:
        if key in operations:
            raise ValueError(f"Duplicate encryption declaration for {key}")
        operations[key] = value
    return operations


def _text_field(shapes, model, path):
    """Resolve every component, including list markers at any depth."""
    if not isinstance(path, str) or not path:
        return False
    for part in path.split("."):
        shape = shapes.get(model, {})
        key = part.removesuffix("[]")
        rule = shape.get(key, shape.get(key + "?"))
        if (
            not key.isidentifier()
            or not isinstance(rule, str)
            or part.endswith("[]") != rule.endswith("[]")
        ):
            return False
        model = rule.removesuffix("[]")
    return model.partition(":")[0] in {"string", "text"}


def bind_protection(ops, shapes):
    """Validate the request encryption policy before emitting any operations."""
    declarations = json.loads(SPEC.read_text("utf-8"), object_pairs_hook=_unique_ids)
    by_id = {op["id"]: op for op in ops}
    for identifier, paths in declarations.items():
        if identifier not in by_id or not isinstance(paths, list) or not paths:
            raise ValueError(f"Invalid encryption declaration for {identifier}")
        op = by_id[identifier]
        for path in paths:
            if not _text_field(shapes, op["params"], path):
                raise ValueError(f"Invalid encryption path for {identifier}: {path}")
        if len(paths) != len(set(paths)):
            raise ValueError(f"Duplicate encryption path for {identifier}")
        op["encrypt"] = paths
