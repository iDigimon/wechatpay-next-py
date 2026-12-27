"""Check the built wheel, rebuild the sdist and import both outside the checkout."""

import inspect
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
NAME = "wechatpay-next"
PACKAGE = "wechatpay_next"


async def check_bindings():
    """Exercise both installed entry points for every role without keys or I/O."""
    import inspect
    from importlib import import_module

    import wechatpay_next as sdk
    from wechatpay_next import v2, x402
    from wechatpay_next._generated.events import EVENTS
    from wechatpay_next._generated.operations import OPERATIONS
    from wechatpay_next._generated.x402 import ROUTE
    from wechatpay_next.models import requests, responses
    from wechatpay_next.v2._routes import PARTNER_ROUTES, ROUTES

    assert len({sdk.V3Credentials, v2.Credentials, x402.Credentials}) == 3
    assert len(OPERATIONS) == 446 and len(EVENTS) == 89
    assert len(ROUTES) == 48 and sum(op["sandbox"] for op in ROUTES.values()) == 4
    assert len(PARTNER_ROUTES) == 32 and PARTNER_ROUTES.keys() <= ROUTES.keys()
    assert ROUTE["id"] == "x402.preorder" and ROUTE["role"] == "developer"

    def record(operation, fields, *model):
        return False, operation

    async def record_async(operation, fields, *model):
        return True, operation

    def client(protocol, role=""):
        name = role + "Client"
        module = import_module(f"{protocol.__name__}.client")
        cls = getattr(protocol, name)
        assert getattr(module, name) is cls
        for namespace in (protocol, module):
            assert not hasattr(namespace, "Async" + name), name
        assert {"credentials", "http_client", "async_http_client"} <= set(
            inspect.signature(cls).parameters
        )
        assert not hasattr(cls, "pay") and not hasattr(cls, "preorder")
        assert not inspect.iscoroutinefunction(cls.close)
        assert inspect.iscoroutinefunction(cls.aclose)
        instance = object.__new__(cls)
        method = "invoke" if protocol is v2 else "execute"
        for prefix, handler in (("_", record), ("_a", record_async)):
            hook = prefix + method
            assert inspect.iscoroutinefunction(getattr(cls, hook)) == (
                handler is record_async
            )
            setattr(instance, hook, handler)
        return instance

    # Use the same six role instances for both passes through the operations.
    v3_clients = {"merchant": client(sdk), "partner": client(sdk, "Partner")}
    v2_clients = {
        "merchant": client(v2),
        "sandbox": client(v2, "Sandbox"),
        "partner": client(v2, "Partner"),
    }
    developer = client(x402)

    async def check_mode(asynchronous):
        folder = "aio_api" if asynchronous else "api"

        async def dispatch(protocol, owner, resource, identifier, fields):
            module, entity, method = resource.rsplit(".", 2)
            path = f"{protocol.__name__}.{folder}.{module}"
            api = getattr(import_module(path), entity)(owner)
            assert api._client is owner, resource
            call = getattr(api, method)
            assert inspect.iscoroutinefunction(call) == asynchronous, resource
            actual = call(**fields)
            if asynchronous:
                actual = await actual
            assert actual == (asynchronous, identifier), (resource, identifier, actual)
            return api

        for identifier, op in OPERATIONS.items():
            fields = {op["selector"]: "synthetic"} if "selector" in op else {}
            await dispatch(
                sdk, v3_clients[op["role"]], op["resource"], identifier, fields
            )

        for routes in (ROUTES, PARTNER_ROUTES):
            for identifier, op in routes.items():
                role = (
                    "partner"
                    if routes is PARTNER_ROUTES
                    else ("sandbox" if op["sandbox"] else "merchant")
                )
                assert op["role"] == role, identifier
                await dispatch(v2, v2_clients[role], op["resource"], identifier, {})

        orders = await dispatch(
            x402,
            developer,
            "order.OrderAPI.preorder",
            ROUTE["id"],
            {"payment_required": {}},
        )
        assert not inspect.iscoroutinefunction(orders.payment_required)

    await check_mode(False)
    await check_mode(True)
    for op in OPERATIONS.values():
        assert hasattr(requests, op.get("requestType", op["params"]))
        for name in op.get("requestTypes", ()):
            assert hasattr(requests, name)
        if op["result"] not in ("void", "Buffer"):
            assert hasattr(responses, op["result"])


# Only the standalone check is passed to the isolated Python processes. Neither
# the source checkout nor the build and test dependencies are on their path.
SMOKE = (
    """
import asyncio
import importlib.metadata
import sys
from pathlib import Path
import wechatpay_next as sdk
assert Path(sys.prefix) in Path(sdk.__file__).parents
assert sdk.__version__ == importlib.metadata.version("wechatpay-next")
assert "wechatpay_next.models.responses" not in sys.modules
from wechatpay_next.callback import Notifications
from wechatpay_next.v2 import H5EntrustLogFilter
from wechatpay_next.security import decrypt_platform_certificates
"""
    + inspect.getsource(check_bindings)
    + """
asyncio.run(check_bindings())
print(f"Installed and imported {sdk.__version__} on Python {sys.version.split()[0]}")
"""
)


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
    import generate_v2

    generated, _ = generate.generate()
    v2_files = generate_v2.generate()
    unexpected = generate.unexpected_sources(package, generated.keys())
    unexpected += generate_v2.unexpected_sources(package / "v2", v2_files.keys())
    if unexpected:
        raise ValueError(
            "Unexpected generated sources: " + ", ".join(map(str, unexpected))
        )
    expected = set(generated) | {
        *(f"v2/{name}" for name in v2_files),
        "models/__init__.py",
        "_generated/__init__.py",
        "core/pools.py",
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
        info = f"{NAME.replace('-', '_')}-{version}.dist-info/"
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
            "spec/v3-entities.json",
            "spec/v2.jsonl",
            "spec/v2-partner.jsonl",
            "spec/v2-sandbox.json",
            "spec/x402.json",
            "tools/generate.py",
            "tools/generate_models.py",
            "tools/generate_v2.py",
            "tools/generate_x402.py",
            "tools/protection.py",
            "tools/response_bindings.py",
            "tests/fixtures/contracts.jsonl",
            "tests/fixtures/v3-entities.json",
            "tests/fixtures/v2-cases.jsonl",
            "tests/fixtures/v2-partner-cases.jsonl",
            "tests/fixtures/v2-partner-catalog.json",
            "tests/fixtures/v2-sandbox.json",
            "tests/fixtures/x402.json",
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
