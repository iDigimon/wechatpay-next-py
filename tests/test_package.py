"""Offline generation and distribution checks with synthetic files."""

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

    package = tmp_path / verifier.PACKAGE
    generated = {
        "models/requests.py": "",
        "api/__init__.py": "",
        "aio_api/resource.py": "",
        "_generated/rules.py": "",
    }
    handwritten = {
        "models/__init__.py",
        "_generated/__init__.py",
        "client.py",
        "py.typed",
    }
    for name in (*generated, *handwritten):
        file = package / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.touch()

    monkeypatch.setattr(generate, "ROOT", tmp_path)
    monkeypatch.setattr(generate, "PKG", package)
    monkeypatch.setattr(generate, "generate", lambda: (generated, ""))
    checked = verifier.source_contents(package)
    assert set(checked) == {
        f"{verifier.PACKAGE}/{name}" for name in (*generated, *handwritten)
    }
    extras = [
        package / name
        for name in (
            "models/_obsolete.py",
            "api/old/__init__.py",
            "aio_api/extra.pyi",
            "_generated/old/data.py",
            "models/old/typing.pyi",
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

    (package / "models/requests.py").unlink()
    with pytest.raises(ValueError, match=r"models/requests\.py"):
        verifier.source_contents(package)


def _archive(tmp_path, verifier, kind, contents, mutate):
    """Create a temporary wheel or sdist from a synthetic source manifest."""
    config = (verifier.ROOT / "pyproject.toml").read_bytes()
    project = verifier.tomllib.loads(config.decode())["project"]
    version = Version(project["version"])
    prefix = f"{project['name'].replace('-', '_')}-{version}"
    requirements = list(project["dependencies"])
    files = dict(contents)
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
        files.update(
            {
                "PKG-INFO": metadata,
                "pyproject.toml": config,
                "API.md": b"",
                "README.md": b"",
                "LICENSE": b"",
                "uv.lock": b"",
                "spec/models.json": b"{}",
                "tools/generate.py": b"",
                "tools/generate_models.py": b"",
                "tools/generate_v2.py": b"",
                "tools/protection.py": b"",
                "tools/response_bindings.py": b"",
                "spec/protection.json": b"{}",
                "spec/response-bindings.json": b"{}",
                "tests/fixtures/contracts.jsonl": b"",
            }
        )
        with tarfile.open(path, "w:gz") as archive:
            for name, body in files.items():
                info = tarfile.TarInfo(f"{prefix}/{name}")
                info.size = len(body)
                archive.addfile(info, io.BytesIO(body))
        verifier.check_sdist(path, version, contents)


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
