"""V2 账单下载、解压上限及分单位对账."""

import gzip
import hashlib
import re
import zlib
from io import BytesIO
from typing import Literal, Optional

from ..exceptions import RequestError, ResponseError
from ._details import require
from ._request import datestr

LIMIT = 64 * 1024 * 1024
_FIRST = {"trade": "交易时间", "fund_flow": "记账时间"}
_FUND_COLUMNS = {
    "记账时间",
    "微信支付业务单号",
    "资金流水单号",
    "业务名称",
    "业务类型",
    "收支类型",
    "收支金额（元）",
    "账户结余（元）",
    "资金变更提交申请人",
    "备注",
    "业务凭证号",
}
_TRADE = {
    "应结订单总金额": "应结订单金额",
    "退款总金额": "退款金额",
    "充值券退款总金额": "充值券退款金额",
    "手续费总金额": "手续费",
    "订单总金额": "订单金额",
    "申请退款总金额": "申请退款金额",
}


def _plain(raw, limit):
    try:
        if raw.startswith(b"\x1f\x8b"):
            with gzip.GzipFile(fileobj=BytesIO(raw)) as stream:
                raw = stream.read(limit + 1)
        require(0 < len(raw) <= limit)
        return raw
    except (OSError, EOFError, zlib.error):
        raise ResponseError("Malformed V2 bill") from None


def _lines(data):
    for line in BytesIO(data):
        require(len(line) <= 65536)
        try:
            yield [
                v.strip().removeprefix("`")
                for v in line.decode("utf-8-sig").strip().split(",")
            ]
        except UnicodeError:
            raise ResponseError("Invalid V2 bill encoding") from None


def download(kind: str, raw: bytes, compressed: bool, digest: Optional[str]) -> bytes:
    """保留原始文件字节，资金账单须有匹配的摘要和汇总."""
    require(raw.startswith(b"\x1f\x8b") == compressed)
    data = _plain(raw, LIMIT)
    if kind == "fund_flow":
        if not digest or not re.fullmatch(r"SHA=[a-f0-9]{40}", digest, re.I):
            raise ResponseError("Missing or malformed V2 fund flow digest")
        expected = digest[4:].lower()
        if hashlib.sha1(data).hexdigest() != expected and (
            not compressed or hashlib.sha1(raw).hexdigest() != expected
        ):
            raise ResponseError("V2 fund flow digest mismatch")
        _validate_rows(kind, data, full_header=True)
        return raw
    # Historical trade bill formats have different columns and totals.
    rows = _lines(data)
    header = next(rows, [])
    require(
        len(header) > 1
        and header[0] == _FIRST[kind]
        and header[1]
        and next(rows, [""])[0]
    )
    return raw


def _cents(v, signed=False):
    require(
        re.fullmatch(r"-?[0-9]{1,20}(?:\.[0-9]{1,2})?", v)
        and (signed or not v.startswith("-"))
    )
    integer, _, part = v.partition(".")
    return int(integer + part.ljust(2, "0"))


def validate_bill(
    kind: Literal["trade", "fund_flow"], raw: bytes, *, max_output_bytes: int = LIMIT
) -> None:
    """核对当前格式的交易或资金账单.

    Args:
        kind: trade 为交易账单，fund_flow 为资金账单。
        raw: 原始文件字节，也可传入 GZIP。
        max_output_bytes: 解压输出上限。

    Raises:
        ResponseError: 表头、汇总、计数、金额或文件无效。
        RequestError: 类型或上限无效。
    """
    if (
        kind not in _FIRST
        or not isinstance(raw, bytes)
        or type(max_output_bytes) is not int
        or not 0 < max_output_bytes < 2**63 - 1
    ):
        raise RequestError("Invalid V2 bill options")
    _validate_rows(kind, _plain(raw, max_output_bytes))


def _validate_rows(kind: str, data: bytes, *, full_header: bool = False) -> None:
    rows = _lines(data)
    header = next(rows, [])
    require(header and header[0] == _FIRST[kind] and len(set(header)) == len(header))
    if kind == "trade":
        needed = {"商户号", "微信订单号", "商户订单号", *_TRADE.values()}
        if not any("退款" in k for k in header):
            needed = {k for k in needed if "退款" not in k}
        require(needed <= set(header))
        totals = {"总交易单数": 0, **dict.fromkeys(_TRADE, 0)}
    else:
        required = (
            _FUND_COLUMNS
            if full_header
            else {"收支类型", "收支金额（元）", "资金流水单号", "微信支付业务单号"}
        )
        require(required <= set(header))
        totals = {
            "资金流水总笔数": 0,
            "收入笔数": 0,
            "收入金额": 0,
            "支出笔数": 0,
            "支出金额": 0,
        }
    count = next(iter(totals))
    for parts in rows:
        if parts[0] == count:
            require(list(totals) == parts)
            values = next(rows, [])
            require(len(values) == len(totals) and next(rows, None) is None)
            for (k, v), actual in zip(totals.items(), values):
                if k.endswith("数"):
                    require(
                        re.fullmatch(r"[0-9]{1,20}(?:\.0+)?", actual)
                        and int(actual.split(".")[0]) == v
                    )
                else:
                    require(_cents(actual, True) == v)
            return
        require(len(parts) == len(header) and datestr(parts[0], "papay"))
        totals[count] += 1
        row = dict(zip(header, parts))
        if kind == "trade":
            for key, name in _TRADE.items():
                totals[key] += _cents(row.get(name, "0"), name == "手续费")
        else:
            require(row["资金流水单号"].strip())
            if "账户结余（元）" in row:
                _cents(row["账户结余（元）"], signed=True)
            direction = row["收支类型"]
            require(direction in ("收入", "支出"))
            totals[direction + "笔数"] += 1
            totals[direction + "金额"] += _cents(row["收支金额（元）"])
    raise ResponseError("Missing V2 bill totals")
