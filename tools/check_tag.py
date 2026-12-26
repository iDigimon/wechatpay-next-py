"""Check a Git tag against the package version in its target commit."""

import argparse
import subprocess
import sys
from pathlib import Path

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib


def check_tag(tag: str, revision: str) -> None:
    """Require an exact version match after removing one optional lowercase v."""
    project = subprocess.check_output(
        ["git", "cat-file", "--", "blob", f"{revision}^{{commit}}:pyproject.toml"],
        cwd=Path(__file__).resolve().parents[1],
    )
    version = tomllib.loads(project.decode("utf-8"))["project"]["version"]
    if tag.removeprefix("v") != version:
        raise SystemExit(
            f"Git tag {tag!r} does not match package version {version!r} at {revision}."
        )
    print(f"Git tag {tag!r} matches package version {version!r} at {revision}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", help="Tag to check, such as v0.1.0 or 0.1.0")
    parser.add_argument("revision", nargs="?", default="HEAD", help="Target commit")
    args = parser.parse_args()
    check_tag(args.tag, args.revision)
