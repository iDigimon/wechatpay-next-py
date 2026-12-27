"""Compare four local llms.txt files with the pinned official catalog.

Run python tools/check_catalog.py v3-merchant.txt v3-partner.txt v2-merchant.txt v2-partner.txt.
This script never downloads documents or rewrites the offline expectations.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "tests" / "fixtures" / "catalog.json"


def main() -> int:
    """Return a nonzero exit status if any local index has changed."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("v3_merchant", type=Path)
    parser.add_argument("v3_partner", type=Path)
    parser.add_argument("v2_merchant", type=Path)
    parser.add_argument("v2_partner", type=Path)
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    catalog["v2_partner"] = json.loads(
        CATALOG.with_name("v2-partner-catalog.json").read_text(encoding="utf-8")
    )
    failed = False
    for key, path in (
        ("merchant", args.v3_merchant),
        ("partner", args.v3_partner),
        ("v2", args.v2_merchant),
        ("v2_partner", args.v2_partner),
    ):
        item = catalog[key]
        try:
            raw = path.read_bytes()
            body = raw.decode("utf-8")
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
        base = item["source"].removesuffix("llms.txt")
        ids = set(re.findall(re.escape(base) + r"([0-9]+)\.md", body))
        planned = set().union(
            *(item[k] for k in ("fixed", "callback", "launch", "download"))
        )
        digest = hashlib.sha256(raw).hexdigest()
        changed = (
            digest != item["sha256"]
            or len(ids) != item["documents"]
            or not planned <= ids
        )
        print(
            key,
            "CHANGED" if changed else "OK",
            f"documents={len(ids)}/{item['documents']}",
            f"mapped={len(planned & ids)}/{len(planned)}",
            f"sha256={digest}",
        )
        if planned - ids:
            print("Missing", *sorted(planned - ids))
        failed |= changed
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
