"""Check the built wheel, rebuild the sdist and import both outside the checkout."""

import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from collections import Counter
from email.parser import BytesParser
from pathlib import Path, PurePosixPath

from packaging.requirements import Requirement
from packaging.utils import parse_sdist_filename, parse_wheel_filename
from packaging.version import Version

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
NAME = "wechatpay-next-py"
PACKAGE = "wechatpay_next_py"

SMOKE = """
import asyncio
import importlib.metadata
import inspect
import sys
from operator import attrgetter
from pathlib import Path
import wechatpay_next_py as sdk
assert Path(sys.prefix) in Path(sdk.__file__).parents
assert sdk.__version__ == importlib.metadata.version("wechatpay-next-py")
assert "wechatpay_next_py.models.responses" not in sys.modules
from wechatpay_next_py import Client, AsyncClient, PartnerClient, AsyncPartnerClient
from wechatpay_next_py import api, aio_api
from wechatpay_next_py._generated.operations import OPERATIONS
from wechatpay_next_py._generated.events import EVENTS
from wechatpay_next_py.models import requests, responses
from wechatpay_next_py.callback import Notifications
from wechatpay_next_py.v2 import Client as V2, AsyncSandboxClient, H5EntrustLogFilter
from wechatpay_next_py.x402 import AsyncClient as Developer
from wechatpay_next_py.security import decrypt_platform_certificates
assert len(OPERATIONS) == 446 and len(EVENTS) == 89

async def check_bindings():
    # Exercise every installed resource without constructing payment credentials.
    async def record_async(operation, fields):
        return operation

    for module in (api, aio_api):
        clients = {"merchant": module.MerchantResources(), "partner": module.PartnerResources()}
        for client in clients.values():
            client._execute = record_async if module is aio_api else lambda operation, fields: operation
        for identifier, op in OPERATIONS.items():
            method = attrgetter(op["resource"])(clients[op["role"]])
            fields = {op["selector"]: "synthetic"} if "selector" in op else {}
            dispatched = method(**fields)
            if module is aio_api:
                dispatched = await dispatched
            assert dispatched == identifier, (identifier, dispatched)

asyncio.run(check_bindings())
for op in OPERATIONS.values():
    assert hasattr(requests, op.get("requestType", op["params"]))
    for name in op.get("requestTypes", ()):
        assert hasattr(requests, name), (op["id"], name)
    if op["result"] not in ("void","Buffer"):
        assert hasattr(responses, op["result"])
assert inspect.iscoroutinefunction(Developer.preorder)
assert inspect.iscoroutinefunction(AsyncSandboxClient.get_sign_key)
print(f"Installed and imported {sdk.__version__} on Python {sys.version.split()[0]}")
"""


def check_paths(paths):
    """Exclude secrets, developer notes and temporary outputs."""
    seen = set()
    for entry in paths:
        path = PurePosixPath(entry)
        if (
            path.is_absolute()
            or path in seen
            or "\\" in entry
            or entry.rstrip("/") != str(path)
            or {"..", "docs", ".git", ".venv", "__pycache__"} & set(path.parts)
            or path.name in ("AGENTS.md", ".env")
            or path.suffix.lower()
            in (".pem", ".p12", ".key", ".pfx", ".pyc", ".crt", ".cer")
        ):
            raise ValueError(f"Unexpected or duplicate archive path: {entry}")
        seen.add(path)


def source_contents(package: Path) -> dict[str, bytes]:
    """Check generated file names against the spec before accepting checkout files."""
    import generate

    generated, _ = generate.generate()
    unexpected = generate.unexpected_sources(package, generated.keys())
    if unexpected:
        raise ValueError(
            "Unexpected generated sources: " + ", ".join(map(str, unexpected))
        )
    expected = set(generated) | {
        "models/__init__.py",
        "_generated/__init__.py",
        "py.typed",
    }
    missing = sorted(name for name in expected if not (package / name).is_file())
    if missing:
        raise ValueError("Missing SDK files: " + ", ".join(missing))
    contents = {
        PACKAGE + "/" + path.relative_to(package).as_posix(): path.read_bytes()
        for path in package.rglob("*")
        if path.is_file() and path.suffix in {".py", ".pyi"}
    }
    contents[PACKAGE + "/py.typed"] = (package / "py.typed").read_bytes()
    return contents


def _check_modules(files, read, contents):
    modules = {name for name in files if name.startswith(PACKAGE + "/")}
    if modules != contents.keys():
        raise ValueError(
            f"SDK files differ, missing {sorted(contents.keys() - modules)}, "
            f"unexpected {sorted(modules - contents.keys())}"
        )
    for path in sorted(modules):
        if read(path) != contents[path]:
            raise ValueError(f"Packaged file differs from checkout: {path}")


def _check_metadata(raw, version):
    with (ROOT / "pyproject.toml").open("rb") as file:
        project = tomllib.load(file)["project"]
    metadata = BytesParser().parsebytes(raw)
    if (
        metadata["Name"] != NAME
        or project["name"] != NAME
        or metadata["Version"] != str(version)
        or Version(project["version"]) != version
        or metadata["Requires-Python"] != project["requires-python"]
    ):
        raise ValueError(
            "Distribution identity or Python requirement differs from pyproject.toml"
        )
    expected = Counter(Requirement(req) for req in project["dependencies"])
    actual = Counter(Requirement(req) for req in metadata.get_all("Requires-Dist", []))
    if actual != expected:
        raise ValueError(
            f"Requires-Dist differs from pyproject.toml, missing {expected - actual}, "
            f"unexpected {actual - expected}"
        )


def check_wheel(wheel, version, contents):
    """Check package files and the complete wheel metadata before installation."""
    package, release, _, _ = parse_wheel_filename(wheel.name)
    assert (package, release) == (NAME, version)
    with zipfile.ZipFile(wheel) as archive:
        check_paths(archive.namelist())
        files = set(archive.namelist())
        _check_modules(files, archive.read, contents)
        info = f"{PACKAGE}-{version}.dist-info/"
        for name in files - contents.keys():
            if not name.startswith(info):
                raise ValueError(f"Unexpected wheel file: {name}")
        _check_metadata(archive.read(info + "METADATA"), version)


def check_sdist(source, version, contents):
    """Inspect the sdist directly, including files a wheel rebuild could omit."""
    prefix = source.name.removesuffix(".tar.gz") + "/"
    with tarfile.open(source) as archive:
        check_paths(archive.getnames())
        names = set()
        for member in archive.getmembers():
            if member.isdir():
                continue
            if not member.isfile() or not member.name.startswith(prefix):
                raise ValueError(f"Unexpected sdist entry: {member.name}")
            names.add(member.name.removeprefix(prefix))

        def read(name):
            with archive.extractfile(prefix + name) as file:
                return file.read()

        _check_metadata(read("PKG-INFO"), version)
        if read("pyproject.toml") != (ROOT / "pyproject.toml").read_bytes():
            raise ValueError("Packaged pyproject.toml differs from checkout")
        _check_modules(names, read, contents)
        required = {
            "API.md",
            "LICENSE",
            "README.md",
            "uv.lock",
            "spec/models.json",
            "spec/protection.json",
            "spec/response-bindings.json",
            "tools/generate.py",
            "tools/generate_models.py",
            "tools/generate_v2.py",
            "tools/protection.py",
            "tools/response_bindings.py",
            "tests/fixtures/contracts.jsonl",
        }
        if required - names:
            raise ValueError(f"Missing sdist files: {sorted(required - names)}")


def main():
    """Verify both distributions without relying on the editable installation."""
    (wheel,) = DIST.glob("*.whl")
    (source,) = DIST.glob("*.tar.gz")
    project, version = parse_sdist_filename(source.name)
    assert project == NAME
    contents = source_contents(ROOT / PACKAGE)
    check_sdist(source, version, contents)
    check_wheel(wheel, version, contents)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        subprocess.run(
            ["uv", "build", "--wheel", "--no-build-logs", str(source), "-o", tmp],
            cwd=tmp,
            check=True,
        )
        rebuilt = folder / wheel.name
        check_wheel(rebuilt, version, contents)
        for number, artifact in enumerate((wheel, rebuilt)):
            env = folder / f"check{number}"
            subprocess.run(
                ["uv", "venv", "--python", sys.executable, str(env)],
                cwd=tmp,
                check=True,
            )
            python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
            subprocess.run(
                ["uv", "pip", "install", "--python", str(python), str(artifact)],
                check=True,
                cwd=tmp,
            )
            subprocess.run([str(python), "-I", "-c", SMOKE], cwd=tmp, check=True)


if __name__ == "__main__":
    main()
