"""Offline generation and distribution checks with synthetic files."""

import asyncio
import io
import sys
import tarfile
import zipfile
from pathlib import Path

import pytest
from packaging.version import Version


@pytest.fixture
def verifier(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import verify_package

    return verify_package


def test_entity_dispatch(verifier, monkeypatch):
    from wechatpay_next.x402.aio_api.order import OrderAPI
    from wechatpay_next.x402.api.order import OrderAPI as SyncOrderAPI

    seen = []
    original = OrderAPI.__init__

    def track(self, client):
        seen.append(client)
        original(self, client)

    monkeypatch.setattr(OrderAPI, "__init__", track)
    monkeypatch.setattr(SyncOrderAPI, "__init__", track)
    asyncio.run(verifier.check_bindings())
    assert len(seen) == 2 and seen[0] is seen[1]

    async def wrong_transport(self, **fields):
        return self._client._execute("x402.preorder", fields)

    async def wrong_operation(self, **fields):
        return await self._client._aexecute("wrong.operation", fields)

    for method in (wrong_transport, wrong_operation):
        monkeypatch.setattr(OrderAPI, "preorder", method)
        with pytest.raises(AssertionError, match="x402.preorder"):
            asyncio.run(verifier.check_bindings())


def test_obsolete_client_export_is_rejected(verifier, monkeypatch):
    from wechatpay_next import v2

    monkeypatch.setattr(v2, "AsyncPartnerClient", v2.PartnerClient, raising=False)
    with pytest.raises(AssertionError, match="PartnerClient"):
        asyncio.run(verifier.check_bindings())


@pytest.mark.parametrize(
    ("tag", "matches"),
    [
        ("1.2.0", True),
        ("v1.2.0", True),
        ("1.2", False),
        ("v1.2.1", False),
        ("vv1.2.0", False),
        ("V1.2.0", False),
        ("release/v1.2.0", False),
        ("v1.2.0rc1", False),
    ],
)
def test_tag_matches_target_commit(monkeypatch, tag, matches):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import check_tag

    def read_project(command, *, cwd):
        assert command[-1] == "target^{commit}:pyproject.toml"
        return b'[project]\nversion = "1.2.0"\n'

    monkeypatch.setattr(check_tag.subprocess, "check_output", read_project)
    if matches:
        check_tag.check_tag(tag, "target")
    else:
        with pytest.raises(SystemExit, match="does not match package version"):
            check_tag.check_tag(tag, "target")


def test_generated_sources_checked_before_packaging(tmp_path, verifier, monkeypatch):
    import generate
    import generate_v2

    package = tmp_path / verifier.PACKAGE
    generated = {
        "models/requests.py": "",
        "api/__init__.py": "",
        "aio_api/resource.py": "",
        "_generated/rules.py": "",
        "x402/api/order.py": "",
        "x402/aio_api/order.py": "",
    }
    v2_generated = {"api/pay/order.py": "", "aio_api/sandbox/order.py": ""}
    expected = {*generated, *(f"v2/{name}" for name in v2_generated)}
    handwritten = {
        "models/__init__.py",
        "_generated/__init__.py",
        "client.py",
        "core/pools.py",
        "py.typed",
    }
    for name in expected | handwritten:
        file = package / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.touch()

    monkeypatch.setattr(generate, "ROOT", tmp_path)
    monkeypatch.setattr(generate, "PKG", package)
    monkeypatch.setattr(generate, "generate", lambda: (generated, ""))
    monkeypatch.setattr(generate_v2, "generate", lambda: v2_generated)
    checked = verifier.source_contents(package)
    assert set(checked) == {
        f"{verifier.PACKAGE}/{name}" for name in expected | handwritten
    }
    extras = [
        package / name
        for name in (
            "models/_obsolete.py",
            "api/old/__init__.py",
            "aio_api/extra.pyi",
            "_generated/old/data.py",
            "models/old/typing.pyi",
            "x402/api/old.py",
            "x402/aio_api/old/order.pyi",
        )
    ]
    for path in extras:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('"""Generated obsolete source."""\n', encoding="utf8")
    assert generate.unexpected_sources(package, generated) == sorted(extras)
    for options in (["--check"], []):
        monkeypatch.setattr(sys, "argv", ["generate.py", *options])
        with pytest.raises(SystemExit) as error:
            generate.main()
        for path in extras:
            assert str(path.relative_to(tmp_path)) in str(error.value)
            assert path.is_file()
    with pytest.raises(ValueError) as error:
        verifier.source_contents(package)
    for path in extras:
        assert path.name in str(error.value)
        path.unlink()

    for old in ("v2/api/obsolete.py", "v2/aio_api/sandbox/obsolete.pyi"):
        path = package / old
        path.touch()
        with pytest.raises(ValueError, match="obsolete"):
            verifier.source_contents(package)
        path.unlink()

    for old in ("async_client.py", "v2/async_client.pyi", "x402/async_client.py"):
        path = package / old
        path.touch()
        assert path in generate.unexpected_sources(package, generated)
        with pytest.raises(ValueError, match="async_client"):
            verifier.source_contents(package)
        path.unlink()

    for missing in (
        "models/requests.py",
        "core/pools.py",
        "v2/api/pay/order.py",
        "x402/aio_api/order.py",
    ):
        path = package / missing
        path.unlink()
        with pytest.raises(ValueError, match=missing):
            verifier.source_contents(package)
        path.touch()


def _archive(tmp_path, verifier, kind, contents, mutate):
    """Create a temporary wheel or sdist from a synthetic source manifest."""
    config = (verifier.ROOT / "pyproject.toml").read_bytes()
    project = verifier.tomllib.loads(config.decode())["project"]
    version = Version(project["version"])
    prefix = f"{project['name'].replace('-', '_')}-{version}"
    requirements = list(project["dependencies"])
    files = dict(contents)
    if kind == "sdist":
        files.update(
            {
                "pyproject.toml": config,
                "API.md": b"",
                "README.md": b"",
                "LICENSE": b"",
                "uv.lock": b"",
                "spec/models.json": b"{}",
                "spec/protection.json": b"{}",
                "spec/response-bindings.json": b"{}",
                "spec/v3-entities.json": b"{}",
                "spec/v2.jsonl": b"",
                "spec/v2-partner.jsonl": b"",
                "spec/v2-sandbox.json": b"{}",
                "spec/x402.json": b"{}",
                "tools/generate.py": b"",
                "tools/generate_models.py": b"",
                "tools/generate_v2.py": b"",
                "tools/generate_x402.py": b"",
                "tools/protection.py": b"",
                "tools/response_bindings.py": b"",
                "tests/fixtures/contracts.jsonl": b"",
                "tests/fixtures/v3-entities.json": b"{}",
                "tests/fixtures/v2-cases.jsonl": b"",
                "tests/fixtures/v2-partner-cases.jsonl": b"",
                "tests/fixtures/v2-partner-catalog.json": b"{}",
                "tests/fixtures/v2-sandbox.json": b"{}",
                "tests/fixtures/x402.json": b"{}",
            }
        )
    mutate(files, requirements)
    metadata = "\n".join(
        [
            "Metadata-Version: 2.4",
            f"Name: {project['name']}",
            f"Version: {version}",
            f"Requires-Python: {project['requires-python']}",
            *[f"Requires-Dist: {r}" for r in requirements],
            "",
        ]
    ).encode()
    if kind == "wheel":
        path = tmp_path / f"{prefix}-py3-none-any.whl"
        files[f"{prefix}.dist-info/METADATA"] = metadata
        with zipfile.ZipFile(path, "w") as archive:
            for name, body in files.items():
                archive.writestr(name, body)
        verifier.check_wheel(path, version, contents)
    else:
        path = tmp_path / f"{prefix}.tar.gz"
        files["PKG-INFO"] = metadata
        with tarfile.open(path, "w:gz") as archive:
            for name, body in files.items():
                info = tarfile.TarInfo(f"{prefix}/{name}")
                info.size = len(body)
                archive.addfile(info, io.BytesIO(body))
        verifier.check_sdist(path, version, contents)


@pytest.mark.parametrize(
    "missing",
    [
        "spec/v3-entities.json",
        "spec/v2-partner.jsonl",
        "tools/generate_x402.py",
        "tests/fixtures/v2-partner-cases.jsonl",
    ],
)
def test_required_sdist_inputs(tmp_path, verifier, missing):
    with pytest.raises(ValueError, match=missing):
        _archive(tmp_path, verifier, "sdist", {}, lambda files, _: files.pop(missing))


@pytest.mark.parametrize("kind", ["wheel", "sdist"])
def test_distribution_integrity(tmp_path, verifier, kind):
    module = f"{verifier.PACKAGE}/models/requests.py"
    unknown = f"{verifier.PACKAGE}/models/stale/extra.pyi"
    contents = {module: b"pass\n", f"{verifier.PACKAGE}/py.typed": b""}

    def check(mutate):
        _archive(tmp_path, verifier, kind, contents, mutate)

    check(lambda files, deps: deps.reverse())
    with pytest.raises(ValueError, match=unknown):
        check(lambda files, deps: files.update({unknown: b""}))
    with pytest.raises(ValueError, match=module):
        check(lambda files, deps: files.pop(module))
    with pytest.raises(ValueError, match=module):
        check(lambda files, deps: files.update({module: b"changed\n"}))


@pytest.mark.parametrize(
    "paths",
    [
        ["sdk/module.py", "sdk/module.py"],
        ["sdk/models/../old.py"],
        ["sdk//models/extra.py"],
        [r"sdk\extra.py"],
        ["sdk/AGENTS.md"],
    ],
)
def test_archive_paths(verifier, paths):
    with pytest.raises(ValueError) as caught:
        verifier.check_paths(paths)
    assert paths[-1] in str(caught.value)


@pytest.mark.parametrize("kind", ["wheel", "sdist"])
@pytest.mark.parametrize("change", ["bounds", "marker", "duplicate", "missing"])
def test_distribution_dependencies(tmp_path, verifier, kind, change):
    def mutate(files, requirements):
        if change == "bounds":
            index = next(
                i for i, req in enumerate(requirements) if req.startswith("httpx")
            )
            requirements[index] = "httpx>=0.27"
        elif change == "marker":
            index = next(
                i for i, req in enumerate(requirements) if "python_full_version" in req
            )
            requirements[index] = requirements[index].split(";")[0]
        elif change == "duplicate":
            requirements.append(requirements[0])
        else:
            requirements.pop()

    with pytest.raises(ValueError, match="Requires-Dist"):
        _archive(tmp_path, verifier, kind, {}, mutate)
