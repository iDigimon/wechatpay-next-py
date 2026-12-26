"""Trace the pinned directory IDs to SDK operations, callbacks and launch helpers.

catalog.json retains the independent directory inventories. The three mapping
files omit field tables and document text. Primary page IDs count once, even
when the same guide also describes a download or client-side navigation.
"""

import inspect
import json
import re
from collections import Counter
from pathlib import Path
from typing import get_args

from wechatpay_next_py import frontend
from wechatpay_next_py._generated.events import EVENTS
from wechatpay_next_py._generated.operations import OPERATIONS
from wechatpay_next_py._generated.x402 import ROUTE
from wechatpay_next_py.callback import Notifications, ParkingFeeResponder
from wechatpay_next_py.core.download import AsyncDownloadManager, DownloadManager
from wechatpay_next_py.v2._routes import ROUTES
from wechatpay_next_py.v2.frontend import Frontend as V2Frontend
from wechatpay_next_py.v2.frontend import Papay
from wechatpay_next_py.v2.notifications import Scenario

FIXTURES = Path(__file__).parent / "fixtures"
SPEC = FIXTURES.parents[1] / "spec"
CATALOG = json.loads((FIXTURES / "catalog.json").read_text(encoding="utf-8"))


def _rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


FIXED = _rows(FIXTURES / "catalog-operations.jsonl")
CALLBACKS = _rows(FIXTURES / "catalog-callbacks.jsonl")
LAUNCHES = _rows(FIXTURES / "catalog-launches.jsonl")


def _doc(url):
    return url.rsplit("/", 1)[1].removesuffix(".md")


def test_directory_baseline():
    assert sum(item["documents"] for item in CATALOG.values()) == 1728
    assert sum(item["apiPages"] for item in CATALOG.values()) == 918
    expected = {}
    for scope, item in CATALOG.items():
        assert re.fullmatch("[0-9a-f]{64}", item["sha256"])
        for kind in ("fixed", "callback", "launch", "download"):
            for doc in item[kind]:
                assert re.fullmatch("4[0-9]{9}", doc) and doc not in expected
                expected[doc] = (scope, kind)
    assert len(expected) == 922
    assert Counter(kind for _, kind in expected.values()) == {
        "fixed": 683,
        "callback": 113,
        "launch": 97,
        "download": 29,
    }
    mapped = {}
    extra = Counter()
    for kind, rows in (("fixed", FIXED), ("callback", CALLBACKS), ("launch", LAUNCHES)):
        for row in rows:
            assert row["docs"]
            for doc in row["docs"]:
                if row.get("supplement"):
                    extra["related"] += 1
                elif row["source"] == "other":
                    extra["other"] += 1
                elif doc not in expected:
                    extra[kind] += 1
                else:
                    assert doc not in mapped, doc
                    mapped[doc] = (row["source"], "download" if "via" in row else kind)
    assert expected == mapped
    assert extra == {"fixed": 26, "callback": 5, "related": 79, "other": 5}


def test_fixed_operations_by_document():
    v2 = {r["name"]: r for r in _rows(SPEC / "v2.jsonl")}
    retired = {"retired." + r["method"]: r for r in _rows(SPEC / "retired-v3.jsonl")}
    assert set(retired) == {"retired.POST", "retired.PUT"}
    assert {row["target"] for row in FIXED} == set(OPERATIONS) | set(v2) | set(
        retired
    ) | {ROUTE["id"]}
    assert len(FIXED) == 446 + 41 + 2 + 1
    sandbox = json.loads((SPEC / "v2-sandbox.json").read_text(encoding="utf-8"))
    assert _doc(sandbox["doc"]) == "4011984810"
    assert set(sandbox["routes"]) == {k for k, v in ROUTES.items() if v["sandbox"]}
    assert set(v2) == {k for k, v in ROUTES.items() if not v["sandbox"]}
    assert sum(len(r["docs"]) for r in FIXED if r["target"] in OPERATIONS) == 626
    for row in FIXED:
        target = row["target"]
        if target in retired:
            op = retired[target]
            assert not any(
                all(op[k] == live[k] for k in ("role", "method", "path"))
                for live in OPERATIONS.values()
            )
        elif target == ROUTE["id"]:
            op = ROUTE
            assert row["source"] == "merchant"
        elif target in v2:
            assert v2[target]["doc"] in row["docs"]
            assert v2[target]["path"] == ROUTES[target]["path"]
            continue
        else:
            op = OPERATIONS[target]
            # Pre-debit notifications live in the V2 directory but use V3 signing.
            assert row["source"] == (
                "v2" if target == "v3.papay.notify" else op["role"]
            )
        assert _doc(op["url"]) in row["docs"], target


def test_callback_documents():
    events = {(e["role"], e["scenario"], e["event"]): e for e in EVENTS}
    covered = set()
    v2 = set()
    reply_pages = Counter()
    for row in CALLBACKS:
        target = row["target"]
        if row["source"] == "v2":
            if target == "v3.notifications.profitsharing":
                assert row["docs"] == ["4011984273"]
                assert ("merchant", "profitsharing", "TRANSACTION.SUCCESS") in events
            else:
                v2.add(target.removeprefix("notifications."))
            continue
        for event in row["events"]:
            key = (row["source"], target, event)
            assert _doc(events[key]["url"]) in row["docs"]
            covered.add(key)
        reply = row["reply"]
        reply_pages[reply] += len(row["docs"])
        if reply == "200-signed":
            assert target == "partner_parking_fee" and callable(
                ParkingFeeResponder.respond
            )
        elif reply == "200-json":
            assert "business_circle_" in target
            assert Notifications.acknowledge_business_circle().status == 200
        else:
            assert str(Notifications.acknowledge().status) == reply
    assert covered == set(events) and len(events) == 89
    assert reply_pages == {"204": 97, "200-json": 6, "200-signed": 1}
    assert v2 == {"refund", "payment", "papay_payment", "papay_contract"}
    assert v2 <= set(get_args(Scenario))


def test_launch_and_download_documents():
    # Distinguish client-only UI instructions from server-side operations.
    client_only = {
        "client.wx.requestPayment.payCompletedPageOptions": "4012072514",
        "client.invoiceMiniapp": "4015941495",
        "client.prepareInvoiceTitle": "4015770776",
    }
    results = {
        "bill": {"Bill", "SubMerchantBill", "ProfitSharingBill"},
        "ecommerce_bill": {"Bill", "SubMerchantBill", "ProfitSharingBill"},
        "receipt": {"TransferReceipt"},
        "batch_receipt": {"LegacyBatchReceipt", "LegacyDetailReceipt"},
        "invoice": {"InvoiceFiles"},
        "favor_flow": {"FavorFlow"},
    }
    downloads = set()
    pages = []
    for row in LAUNCHES:
        name = row["target"]
        pages.extend(row["docs"])
        leaf = name.rsplit(".", 1)[-1]
        if name.startswith("download."):
            op = OPERATIONS[row["via"]]
            assert op["role"] == row["source"]
            assert op["result"] in results[leaf]
            assert callable(getattr(DownloadManager, leaf))
            assert inspect.iscoroutinefunction(getattr(AsyncDownloadManager, leaf))
            downloads.add(leaf)
        elif name.startswith("client."):
            assert [client_only.pop(name)] == row["docs"]
        elif name.startswith("v3."):
            assert OPERATIONS[name]["role"] == row["source"]
            assert OPERATIONS[name]["resource"] == row["entry"]
            assert OPERATIONS[name]["result"] in (
                "NativePrepayResponse",
                "H5PrepayResponse",
            )
        elif name.startswith("v2.frontend."):
            owner = Papay if ".papay." in name else V2Frontend
            assert callable(getattr(owner, leaf))
        else:
            assert name.startswith("frontend.")
            owner = (
                frontend.Frontend
                if leaf in ("payment", "choose_wx_pay", "transfer")
                else frontend
            )
            assert callable(getattr(owner, leaf))
    assert not client_only and downloads == set(results)
    assert len(pages) == len(set(pages)) == 198 + 7
