"""Run Pyright on consumer examples, requiring precisely the annotated errors."""

import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "tests" / "typing_cases.py"


def main():
    """Fail on a lost negative test, an unexpected diagnostic or a broken checker."""
    expected = Counter(
        (number, line.split("# expect: ", 1)[1].strip())
        for number, line in enumerate(CASES.read_text(encoding="utf-8").splitlines(), 1)
        if "# expect: " in line
    )
    result = subprocess.run(
        ["pyright", "--pythonversion", "3.9", "--outputjson", str(CASES)],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        text=True,
    )
    if result.returncode not in (0, 1):
        result.check_returncode()
    diagnostics = json.loads(result.stdout)["generalDiagnostics"]
    observed = Counter(
        (item["range"]["start"]["line"] + 1, item.get("rule"))
        for item in diagnostics
        if Path(item["file"]).resolve() == CASES and item["severity"] == "error"
    )
    if (
        not expected
        or observed != expected
        or len(diagnostics) != sum(expected.values())
    ):
        for item in diagnostics:
            print(item["range"]["start"]["line"] + 1, item.get("rule"), item["message"])
        raise SystemExit(f"Missing {expected - observed}, extra {observed - expected}")
    print(f"Consumer types passed with {len(expected)} expected diagnostics.")


if __name__ == "__main__":
    main()
