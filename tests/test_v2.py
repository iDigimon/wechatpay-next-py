"""Independent XML fixtures for V2 and the isolated sandbox."""

import asyncio
import base64
import gzip
import hashlib
import hmac
import inspect
import json
import logging
from operator import attrgetter
from pathlib import Path
from urllib.parse import parse_qsl, quote
from xml.etree import ElementTree as ET

import httpx
import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechatpay_next_py import v2
from wechatpay_next_py.exceptions import (
    ConfigurationError,
    RequestError,
    ResponseError,
    SignatureError,
    TransportError,
)
from wechatpay_next_py.v2._routes import ROUTES

ROOT = Path(__file__).parent / "fixtures"
SAMPLES = [json.loads(s) for s in (ROOT / "v2-cases.jsonl").read_text().splitlines()]
SANDBOX = json.loads((ROOT / "v2-sandbox.json").read_text())
KEY = "0123456789abcdef" * 2
CONFIG = {
    "app_id": "wxExample",
    "mch_id": "1900000001",
    "api_v2_key": KEY,
    "work_secret": "test-only",
}
HOST = "https://api.mch.weixin.qq.com"


def digest(data, algo="MD5"):
    body = "&".join(f"{k}={v}" for k, v in sorted(data.items()) if k != "sign" and v)
    raw = (body + "&key=" + KEY).encode()
    return (
        (hashlib.md5(raw) if algo == "MD5" else hmac.new(KEY.encode(), raw, "sha256"))
        .hexdigest()
        .upper()
    )


def xml(fields, algorithm=None):
    root = ET.Element("xml")
    if algorithm:
        fields = {**fields, "sign": digest(fields, algorithm)}
    for k, v in fields.items():
        ET.SubElement(root, k).text = v
    return ET.tostring(root, encoding="utf-8")


def unpack(data):
    return {e.tag: e.text or "" for e in ET.fromstring(data)}


@pytest.fixture(scope="module")
def private():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def test_inventory():
    from wechatpay_next_py.v2.models import OrderQueryRequest

    assert "sub_mch_id" in OrderQueryRequest.__optional_keys__
    assert len(SAMPLES) == 41
    assert {row["name"] for row in SAMPLES} == {
        k for k, v in ROUTES.items() if not v["sandbox"]
    }
    assert sum(r["sandbox"] for r in ROUTES.values()) == 4
    for row in SAMPLES:
        route = ROUTES[row["name"]]
        for key in ("profile", "cert", "algorithm", "response", "path"):
            assert route[key] == row[key]
        assert sorted(route["required"]) == sorted(row["required"])


def handler(case, private, requests, cert):
    def respond(req):
        requests.append(req)
        if (
            case["name"] == "mmpaysptrans.payBank"
            and req.url.path == "/risk/getpublickey"
        ):
            item = next(r for r in SAMPLES if r["name"] == "risk.getPublicKey")
        else:
            item = case
        assert cert == item["cert"]
        origin = (
            "https://payapp.weixin.qq.com"
            if item["profile"] == "face"
            else item.get("origin", HOST)
        )
        assert str(req.url).split("?")[0] == origin + item["path"]
        assert req.method == item.get("method", "POST")
        if req.method == "GET":
            assert (
                req.content == b""
                and b"%2B" in req.url.query
                and b"+" not in req.url.query
            )
            data = dict(parse_qsl(req.url.query.decode()))
        else:
            data = unpack(req.content)
        if item["name"] == "tools.shortUrl":
            assert data["long_url"] == quote(item["params"]["long_url"], safe="")
            data["long_url"] = item["params"]["long_url"]
        algorithm = item["algorithm"]
        if algorithm == "select":
            algorithm = "HMAC-SHA256" if req.method == "GET" else "MD5"
        assert data.get("sign_type") == (
            None if item["algorithm"] == "MD5" else algorithm
        )
        assert data["sign"] == digest(data, algorithm)
        assert data["mch_id"] == CONFIG["mch_id"]
        if item["profile"] == "merchantOnly":
            assert "appid" not in data
        else:
            assert (
                data["wxappid" if "redpacket" in item["profile"].lower() else "appid"]
                == CONFIG["app_id"]
            )
        for k, v in item["params"].items():
            if k in ("bank_no", "true_name"):
                assert k not in data
                raw = base64.b64decode(data["enc_" + k], validate=True)
                assert (
                    private.decrypt(
                        raw,
                        padding.OAEP(
                            mgf=padding.MGF1(hashes.SHA1()),
                            algorithm=hashes.SHA1(),
                            label=None,
                        ),
                    ).decode()
                    == v
                )
            elif isinstance(v, (dict, list)):
                assert json.loads(data[k]) == v
            else:
                assert data[k] == str(v)
        success = item["success"]
        if isinstance(success, str):
            body = success.encode()
            headers = {}
            if item["params"].get("tar_type") == "GZIP":
                headers["Digest"] = "SHA=" + hashlib.sha1(body).hexdigest()
                body = gzip.compress(body)
            return httpx.Response(200, content=body, headers=headers)
        if item["name"] == "risk.getPublicKey":
            success = {
                **success,
                "pub_key": private.public_key()
                .public_bytes(
                    serialization.Encoding.PEM, serialization.PublicFormat.PKCS1
                )
                .decode(),
            }
        extra = {"extra_field": "kept"}
        return httpx.Response(
            200,
            content=xml(
                {**success, **extra},
                algorithm if item["response"] == "signed" else None,
            ),
        )

    return respond


def check_result(case, result, client):
    if case["response"] == "bill":
        kind = "trade" if case["name"] == "pay.downloadBill" else "fund_flow"
        v2.validate_bill(kind, result)
        if case["params"].get("tar_type") == "GZIP":
            result = gzip.decompress(result)
        assert result.decode() == case["success"]
    else:
        assert result.extra_field == "kept"
        if case["name"] == "pay.refundQuery":
            assert v2.find_refund(result, out_refund_no="REF01")["refund_id"] == "5001"
            assert v2.find_refund(result, refund_id="other") is None
        if "receivers" in case["success"]:
            assert v2.parse_sharing_receivers(result)[0]["amount"] == 75
        if case["name"] == "mmpaymkttransfers.sendMiniProgramHb":
            packet = client.frontend.red_packet(result)
            assert "%3D" in packet["package"] and packet["paySign"].islower()
            with pytest.raises(RequestError):
                client.frontend.red_packet(result.model_copy())
        if case["name"] == "pay.contractOrder":
            assert (
                client.frontend.contract_payment(channel="jsapi", order=result)[
                    "signType"
                ]
                == "MD5"
            )


@pytest.mark.parametrize("case", SAMPLES, ids=lambda r: r["name"])
def test_routes(case, private):
    requests = []
    ordinary = httpx.MockTransport(handler(case, private, requests, False))
    cert = httpx.MockTransport(handler(case, private, requests, True))
    get = attrgetter(case["resource"])
    error = TypeError if case["name"] == "risk.getPublicKey" else RequestError
    with (
        httpx.Client(transport=ordinary) as first,
        httpx.Client(transport=cert) as second,
    ):
        with v2.Client(
            **CONFIG, http_client=first, certificate_client=second
        ) as client:
            method = get(client)
            fields = dict(case["params"])
            if case["name"] == "mmpaysptrans.payBank":
                fields["public_key"] = client.risk.get_public_key()
                with pytest.raises(RequestError):
                    method(
                        **{**fields, "public_key": fields["public_key"].model_copy()}
                    )
            before = len(requests)
            with pytest.raises(error):
                method(**{**fields, **case["invalid"]})
            with pytest.raises(error):
                method(**fields, nonce_str="forbidden")
            assert len(requests) == before
            result = method(**fields)
            assert len(requests) == before + 1
            check_result(case, result, client)
        assert not first.is_closed and not second.is_closed
        with pytest.raises(ConfigurationError):
            method(**fields)

    async def execute():
        async with (
            httpx.AsyncClient(transport=ordinary) as a,
            httpx.AsyncClient(transport=cert) as b,
        ):
            async with v2.AsyncClient(
                **CONFIG, http_client=a, certificate_client=b
            ) as other:
                call = get(other)
                assert inspect.signature(call) == inspect.signature(method)
                assert inspect.iscoroutinefunction(call)
                if case["name"] == "mmpaysptrans.payBank":
                    with pytest.raises(RequestError):
                        await call(**fields)
                    fields["public_key"] = await other.risk.get_public_key()
                with pytest.raises(error):
                    await call(**{**fields, **case["invalid"]})
                actual = await call(**fields)
                check_result(case, actual, other)
                assert type(actual) is type(result)
            assert not a.is_closed and not b.is_closed

    asyncio.run(execute())


def test_sandbox(monkeypatch):
    monkeypatch.setattr("secrets.token_hex", lambda size: SANDBOX["nonce"])
    seen = []
    negative = "MICROPAY_USERPAYING"

    def mock(cert):
        def respond(req):
            kind = ("open", "micropay", "get", "reverse")[len(seen) % 4]
            seen.append(kind)
            row = SANDBOX[kind]
            assert (
                cert == row["cert"]
                and req.method == "POST"
                and str(req.url) == HOST + row["target"]
            )
            assert req.headers.get("Wechatpay-Negative-Test") == (
                negative if kind in ("get", "micropay") else None
            )
            assert unpack(req.content) == {k: str(v) for k, v in row["request"].items()}
            return httpx.Response(200, content=row["response"].encode())

        return httpx.MockTransport(respond)

    fields = {
        "micro_pay": SANDBOX["micropay"]["params"],
        "order_query": SANDBOX["get"]["params"],
        "reverse": SANDBOX["reverse"]["params"],
    }
    with (
        httpx.Client(transport=mock(False)) as a,
        httpx.Client(transport=mock(True)) as b,
        v2.SandboxClient(
            **CONFIG, http_client=a, certificate_client=b, negative_test=negative
        ) as client,
    ):
        assert not hasattr(client.pay, "unified_order")
        with pytest.raises(ConfigurationError):
            client.pay.order_query(out_trade_no="X")
        client.get_sign_key()
        with pytest.raises(RequestError):
            client.pay.order_query(out_trade_no="X", sub_mch_id="123")
        assert client.pay.micro_pay(**fields["micro_pay"]).sandbox
        assert client.pay.order_query(**fields["order_query"]).trade_state == "SUCCESS"
        assert client.secapi.pay.reverse(**fields["reverse"]).sandbox

    async def run():
        async with (
            httpx.AsyncClient(transport=mock(False)) as a,
            httpx.AsyncClient(transport=mock(True)) as b,
            v2.AsyncSandboxClient(
                **CONFIG, http_client=a, certificate_client=b, negative_test=negative
            ) as client,
        ):
            await client.get_sign_key()
            assert (await client.pay.micro_pay(**fields["micro_pay"])).sandbox
            assert (
                await client.pay.order_query(**fields["order_query"])
            ).trade_state == "SUCCESS"
            assert (await client.secapi.pay.reverse(**fields["reverse"])).sandbox

    asyncio.run(run())
    assert len(seen) == 8


@pytest.mark.parametrize(
    "status,reply,error",
    [
        (302, b"", TransportError),
        (200, b"<xml><return_code>SUCCESS</return_code></xml>", SignatureError),
        (200, b"<xml><return_code>FAIL</return_code><sign/></xml>", SignatureError),
        (
            200,
            b"<xml><return_code>FAIL</return_code><err_code>PAYERROR</err_code></xml>",
            v2.V2APIError,
        ),
        (200, b"<xml><a/><a/></xml>", ResponseError),
        (
            200,
            b'<!DOCTYPE xml [<!ENTITY e "x">]><xml><foo>&e;</foo></xml>',
            ResponseError,
        ),
        (200, b"<xml><a><b/></a></xml>", ResponseError),
        (200, b"<xml><a key='2'/></xml>", ResponseError),
    ],
)
def test_failures(status, reply, error):
    count = []

    def respond(req):
        count.append(1)
        return httpx.Response(
            status, content=reply, headers={"Location": "https://other.example"}
        )

    with (
        httpx.Client(
            transport=httpx.MockTransport(respond), follow_redirects=True
        ) as http,
        v2.Client(**CONFIG, http_client=http) as client,
    ):
        with pytest.raises(ConfigurationError):
            client.secapi.pay.reverse(out_trade_no="T1")
        with pytest.raises(error):
            client.pay.close_order(out_trade_no="T1")
    assert count == [1]


def test_notifications():
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives.padding import PKCS7

    with v2.Client(**CONFIG, sign_type="HMAC-SHA256") as client:
        callback = client.notifications
        base = dict(
            return_code="SUCCESS",
            appid=CONFIG["app_id"],
            mch_id=CONFIG["mch_id"],
            nonce_str="test",
        )
        order = dict(out_trade_no="order", transaction_id="wx", total_fee="101")
        payment = dict(
            **base,
            **order,
            cash_fee="100",
            coupon_fee="1",
            trade_type="JSAPI",
            openid="test",
            result_code="SUCCESS",
            promotion_detail=json.dumps(
                [{"promotion_id": "id", "activity_id": "a", "amount": 1}]
            ),
        )
        raw = xml(payment, "HMAC-SHA256")
        assert v2.parse_promotions(callback.parse("payment", raw))[0]["amount"] == 1
        assert (
            callback.parse("contract_payment", xml(payment, "MD5")).total_fee == "101"
        )
        with pytest.raises(SignatureError):
            callback.parse("payment", xml(payment, "MD5"))
        with pytest.raises(SignatureError):
            callback.parse("payment", raw.replace(b"101", b"102"))
        with pytest.raises(ResponseError):
            callback.parse("payment", xml({**payment, "cash_fee": "0"}, "HMAC-SHA256"))
        with pytest.raises(ResponseError):
            callback.parse("payment", raw, sub_mch_id="99")
        with pytest.raises(ResponseError):
            callback.parse("payment", xml({**payment, "mch_id": "1"}, "HMAC-SHA256"))
        inner = (
            xml(
                dict(
                    **order,
                    refund_fee="99",
                    refund_id="rid",
                    out_refund_no="refund",
                    refund_status="SUCCESS",
                )
            )
            .replace(b"<xml>", b"<root>")
            .replace(b"</xml>", b"</root>")
        )
        padder = PKCS7(128).padder()
        cipher = Cipher(
            algorithms.AES(hashlib.md5(KEY.encode()).hexdigest().encode()), modes.ECB()
        ).encryptor()
        encrypted = (
            cipher.update(padder.update(inner) + padder.finalize()) + cipher.finalize()
        )
        fields = dict(
            **base, req_info=base64.b64encode(encrypted).decode(), sub_mch_id="99"
        )
        assert callback.parse("refund", xml(fields), sub_mch_id="99").refund_id == "rid"
        with pytest.raises(ResponseError):
            callback.parse(
                "refund", xml({**fields, "req_info": "broken"}), sub_mch_id="99"
            )
        assert unpack(callback.acknowledge())["return_code"] == "SUCCESS"
        assert unpack(callback.reject())["return_code"] == "FAIL"


@pytest.mark.parametrize(
    "case",
    [
        json.loads(line)
        for line in (ROOT / "v2-papay-notifications.jsonl").read_text().splitlines()
    ],
)
def test_papay_notification(case):
    with v2.Client(**CONFIG) as client:
        event = client.notifications.parse(case["scenario"], case["raw"].encode())
        assert event.model_dump() == case["data"]
        with pytest.raises(SignatureError):
            client.notifications.parse(
                case["scenario"],
                case["raw"].replace("1900000001", "1900000002").encode(),
            )


@pytest.mark.parametrize(
    "case",
    [
        json.loads(line)
        for line in (ROOT / "v2-papay-launches.jsonl").read_text().splitlines()
    ],
)
def test_papay_launch(case, monkeypatch):
    monkeypatch.setattr("time.time", lambda: case.get("timestamp", 0))
    with v2.Client(**CONFIG, sign_type=case.get("algorithm")) as client:
        papay = client.frontend.papay
        channel = case["channel"]
        if channel in ("ios", "android", "app"):
            order = v2.Result.model_validate(case["params"])
            actual = (
                papay.app(order)
                if channel == "app"
                else papay.legacy_app(order, channel)
            )
        else:
            actual = getattr(papay, channel)(**case["params"])
        assert actual == case["result"]


def test_local_launches():
    with v2.Client(**CONFIG) as client:
        front = client.frontend
        for channel in ("jsapi", "miniapp", "app"):
            params = front.payment(channel=channel, prepay_id="wx123")
            if channel == "app":
                assert params["sign"] == digest(params)
            else:
                sig = params.pop("paySign")
                assert sig == digest({"appId": CONFIG["app_id"], **params})
        for channel in ("jsapi", "miniapp", "miniapp_legacy", "app"):
            params = front.score_detail(
                channel=channel, service_id="1" * 32, out_order_no="order"
            )
            fields = params.get("extraData") or dict(
                parse_qsl(params.get("query") or params["queryString"])
            )
            assert fields["sign"] == digest(fields, "HMAC-SHA256")
        coupon = dict(stock_id="stock", out_request_no="issue1")
        grant = front.coupon_plugin(coupons=[coupon])
        assert grant["sign"] == digest(
            dict(
                stock_id0="stock",
                out_request_no0="issue1",
                send_coupon_merchant=CONFIG["mch_id"],
            ),
            "HMAC-SHA256",
        )
        with pytest.raises(RequestError):
            front.coupon_plugin(coupons=[coupon, coupon])
        url = front.coupon_url(**coupon, open_id="user")
        fields = dict(parse_qsl(url.split("?")[1].split("#")[0]))
        assert fields["sign"] == digest(fields, "HMAC-SHA256")


def test_bills():
    valid = """记账时间,收支类型,收支金额（元）,资金流水单号,微信支付业务单号
`2026-01-01 08:00:00,`收入,`12.32,`a,`b
资金流水总笔数,收入笔数,收入金额,支出笔数,支出金额
`1,`1,`12.32,`0,`0"""
    v2.validate_bill("fund_flow", gzip.compress(valid.encode()))
    with pytest.raises(ResponseError):
        v2.validate_bill("fund_flow", valid.replace("12.32", "12.33", 1).encode())
    with pytest.raises(ResponseError):
        v2.validate_bill(
            "fund_flow", gzip.compress(valid.encode()), max_output_bytes=20
        )
    trade = """交易时间,商户号,微信订单号,商户订单号,应结订单金额,手续费,订单金额
2026-01-01 08:00:00,1,wx1,t1,1.01,0.01,1.02
总交易单数,应结订单总金额,退款总金额,充值券退款总金额,手续费总金额,订单总金额,申请退款总金额
1,1.01,0,0,0.01,1.02,0"""
    v2.validate_bill("trade", trade.encode())


def test_v2_response_binding_and_ambiguity():
    base = {
        "return_code": "SUCCESS",
        "result_code": "SUCCESS",
        "appid": CONFIG["app_id"],
        "mch_id": CONFIG["mch_id"],
        "nonce_str": "response",
    }
    query = {
        **base,
        "out_trade_no": "ORDER123",
        "trade_state": "NOTPAY",
        "sub_mch_id": "900",
    }
    replies = [
        xml(query, "HMAC-SHA256"),
        xml({**query, "sub_mch_id": "901"}, "HMAC-SHA256"),
        xml({**query, "out_trade_no": "OTHER"}, "HMAC-SHA256"),
        xml(query, "MD5"),
        xml(
            {**base, "result_code": "FAIL", "recall": "N", "err_code": "USERPAYING"},
            "HMAC-SHA256",
        ),
        xml(
            {
                "return_code": "SUCCESS",
                "result_code": "SUCCESS",
                "redirect_url": "https://example.test/",
            }
        ),
        xml({"return_code": "SUCCESS", "result_code": "SUCCESS", "sign": "INVALID"}),
    ]
    attempts = []

    def send(request):
        attempts.append(request.url.path)
        if not replies:
            raise httpx.ReadTimeout("test")
        return httpx.Response(200, content=replies.pop(0))

    with (
        httpx.Client(transport=httpx.MockTransport(send)) as http,
        v2.Client(**CONFIG, http_client=http, sign_type="HMAC-SHA256") as client,
    ):
        opts = {"out_trade_no": "ORDER123", "sub_mch_id": "900"}
        assert client.pay.order_query(**opts).trade_state == "NOTPAY"
        for error in (ResponseError, ResponseError, SignatureError):
            with pytest.raises(error):
                client.pay.order_query(**opts)
        with pytest.raises(v2.V2APIError) as failure:
            client.pay.order_query(out_trade_no="ORDER123")
        assert (
            failure.value.signed
            and failure.value.code == "USERPAYING"
            and failure.value.recall == "N"
        )
        params = next(r for r in SAMPLES if r["name"] == "papay.h5EntrustWeb")["params"]
        for error in (ResponseError, SignatureError):
            with pytest.raises(error):
                client.papay.h5_entrust_web(**params)
        with pytest.raises(TransportError):
            client.pay.close_order(out_trade_no="ORDER123")
        assert attempts.count("/pay/closeorder") == 1


def _call_v2(asynchronous, resource, fields, respond, *, closed_pool=None):
    """Exercise the same public call with independent regular and mTLS pools."""
    get = attrgetter(resource)
    transport = httpx.MockTransport(respond)

    async def run():
        async with (
            httpx.AsyncClient(transport=transport) as regular,
            httpx.AsyncClient(transport=transport) as cert,
            v2.AsyncClient(**CONFIG, http_client=regular, certificate_client=cert) as c,
        ):
            if closed_pool is not None:
                await (cert if closed_pool == "cert" else regular).aclose()
            return await get(c)(**fields)

    if asynchronous:
        return asyncio.run(run())
    with (
        httpx.Client(transport=transport) as regular,
        httpx.Client(transport=transport) as cert,
        v2.Client(**CONFIG, http_client=regular, certificate_client=cert) as c,
    ):
        if closed_pool is not None:
            (cert if closed_pool == "cert" else regular).close()
        return get(c)(**fields)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("compressed", [False, True])
def test_fund_flow_integrity(asynchronous, compressed):
    sample = next(x for x in SAMPLES if x["name"] == "pay.downloadFundFlow")
    fields = dict(sample["params"])
    if not compressed:
        del fields["tar_type"]
    rows = sample["success"].splitlines()

    def call(lines, kind="valid"):
        data = "\n".join(lines).encode()
        raw = gzip.compress(data) if compressed else data
        digest = "SHA=" + hashlib.sha1(data).hexdigest()
        headers = {
            "valid": {"Digest": digest},
            "raw": {"Digest": "SHA=" + hashlib.sha1(raw).hexdigest()},
            "missing": {},
            "wrong": {"Digest": "SHA=" + "0" * 40},
            "duplicate": [("Digest", digest), ("Digest", digest)],
        }[kind]

        def respond(request):
            return httpx.Response(200, content=raw, headers=headers)

        result = _call_v2(asynchronous, sample["resource"], fields, respond)
        assert result == raw

    call(rows)
    call(rows, "raw")
    call([rows[0], rows[-2], "0,0,0.00,0,0.00"])
    for mode in ("missing", "wrong", "duplicate"):
        with pytest.raises(ResponseError):
            call(rows, mode)
    for malformed in (
        rows[:-1],
        rows[:-2],
        rows + ["trailing"],
        [*rows[:-1], "2,1,1.23,1,0.35"],
        [*rows[:-1], "3,1,1.23,1,0.34"],
        ["记账时间,金额", "1,2"],
        [rows[0], rows[1].replace("FLOW1", ""), *rows[2:]],
        [rows[0], rows[1].replace("1.23,`system", "invalid,`system"), *rows[2:]],
        [
            "记账时间,收支类型,收支金额（元）,资金流水单号,微信支付业务单号",
            rows[-2],
            "0,0,0.00,0,0.00",
        ],
    ):
        with pytest.raises(ResponseError):
            call(malformed)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("operation", ["pay.unifiedOrder", "pay.microPay"])
@pytest.mark.parametrize("as_json", [False, True])
def test_goods_numeric_types(asynchronous, operation, as_json, monkeypatch):
    sample = next(x for x in SAMPLES if x["name"] == operation)

    def fail(*args, **kwargs):
        pytest.fail("Invalid goods passed validation")

    with monkeypatch.context() as m:
        m.setattr("wechatpay_next_py.v2._request.sign", fail)
        for bad_name in (None, False, 1, "x" * 257):
            detail = {
                "goods_detail": [
                    {
                        "goods_id": "A",
                        "quantity": 1,
                        "price": 100,
                        "goods_name": bad_name,
                    }
                ]
            }
            fields = {
                **sample["params"],
                "version": "1.0",
                "detail": json.dumps(detail) if as_json else detail,
            }
            with pytest.raises(RequestError):
                _call_v2(asynchronous, sample["resource"], fields, fail)
        for version in ({}, {"version": "1.0"}):
            for name in ("cost_price", "price", "quantity"):
                for value in (None, -1, 1.1, True, False, 2**31):
                    item = {"goods_id": "product", "quantity": 1, "price": 100}
                    detail = {"goods_detail": [item]}
                    (detail if name == "cost_price" else item)[name] = value
                    fields = {
                        **sample["params"],
                        **version,
                        "detail": json.dumps(detail) if as_json else detail,
                    }
                    with pytest.raises(RequestError):
                        _call_v2(asynchronous, sample["resource"], fields, fail)

    def respond(request):
        assert json.loads(unpack(request.content)["detail"]) == detail
        return httpx.Response(200, content=xml(sample["success"], "MD5"))

    for version in ({}, {"version": "1.0"}):
        item = {"goods_id": "product", "goods_name": "", "quantity": 1, "price": 0}
        if not version:
            item["goods_category"] = "books"
        detail = {"goods_detail": [item], "cost_price": 2**31 - 1}
        result = _call_v2(
            asynchronous,
            sample["resource"],
            {
                **sample["params"],
                **version,
                "detail": json.dumps(detail) if as_json else detail,
            },
            respond,
        )
        assert result.result_code == "SUCCESS"


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    "pool,resource",
    [("regular", "pay.order_query"), ("cert", "secapi.pay.reverse")],
)
def test_closed_external_pool(asynchronous, pool, resource):
    def respond(request):
        pytest.fail("Closed client reached transport")

    with pytest.raises(ConfigurationError):
        _call_v2(
            asynchronous,
            resource,
            {"out_trade_no": "ORDER01"},
            respond,
            closed_pool=pool,
        )


def test_grants_cleanup_and_isolation():
    import gc

    from wechatpay_next_py.v2._protocol import Grants

    grants = Grants()
    records = [v2.Result(package="test") for _ in range(500)]
    for result in records:
        grants.remember(result, "test")
    assert grants.get(result, "package") == "test"
    assert len(grants._values) == 500
    with pytest.raises(RequestError):
        grants.get(result.model_copy(), "package")
    with pytest.raises(RequestError):
        Grants().get(result, "package")
    del records
    gc.collect()
    assert len(grants._values) == 1
    del result
    gc.collect()
    assert not grants._values


@pytest.mark.parametrize("asynchronous", [False, True])
def test_h5_log_filter(caplog, asynchronous):
    sample = next(x for x in SAMPLES if x["name"] == "papay.h5EntrustWeb")
    logger = logging.getLogger("httpx")
    scrub = v2.H5EntrustLogFilter()
    requests = []
    logger.addFilter(scrub)
    try:
        with caplog.at_level(logging.INFO, logger="httpx"):
            _call_v2(
                asynchronous,
                sample["resource"],
                sample["params"],
                handler(sample, None, requests, False),
            )
            logger.info("ordinary %s", "message")
    finally:
        logger.removeFilter(scrub)
    assert len(requests) == 1
    assert b"sign=" in requests[0].url.query
    assert "/papay/h5entrustweb?[REDACTED]" in caplog.text
    assert "ordinary message" in caplog.text
    for name in ("sign", "clientip", "contract_display_account", "contract_code"):
        assert name + "=" not in caplog.text


@pytest.mark.parametrize(
    "operation,choices",
    [
        ("pay.orderQuery", ["out_trade_no", "transaction_id"]),
        ("secapi.pay.reverse", ["out_trade_no", "transaction_id"]),
        ("secapi.pay.refund", ["out_trade_no", "transaction_id"]),
        (
            "pay.refundQuery",
            [
                "out_trade_no",
                "transaction_id",
                "out_refund_no",
                "refund_id",
                "transaction_id refund_id",
            ],
        ),
        ("pay.profitSharingReturnQuery", ["order_id", "out_order_no"]),
        ("secapi.pay.profitSharingReturn", ["order_id", "out_order_no"]),
        ("papay.queryContract", ["contract_id", "plan_id contract_code"]),
        ("papay.deleteContract", ["contract_id", "plan_id contract_code"]),
        (
            "cgiBin.mch.customs.customDeclareQuery",
            ["out_trade_no", "transaction_id", "sub_order_no", "sub_order_id"],
        ),
        (
            "cgiBin.mch.newCustoms.customDeclareRedeclare",
            ["out_trade_no", "transaction_id"],
        ),
    ],
)
def test_v2_identifier_sets(operation, choices):
    from itertools import combinations
    from typing import get_args, get_type_hints

    from typing_extensions import get_overloads

    sample = next(x for x in SAMPLES if x["name"] == operation)
    expected = {frozenset(choice.split()) for choice in choices}
    keys = set.union(*(set(choice) for choice in expected))
    fields = {k: v for k, v in sample["params"].items() if k not in keys}
    get = attrgetter(sample["resource"])

    def check_overloads(method):
        actual = set()
        for stub in get_overloads(method):
            hints = get_type_hints(stub, include_extras=True)
            (shape,) = get_args(hints["fields"])
            assert not keys.intersection(shape.__optional_keys__)
            actual.add(shape.__required_keys__ & keys)
        assert actual == expected

    with (
        httpx.Client(transport=httpx.MockTransport(lambda _: pytest.fail())) as cert,
        v2.Client(**CONFIG, certificate_client=cert) as sync,
    ):
        check_overloads(get(sync))
        for size in range(len(keys) + 1):
            for variant in combinations(sorted(keys), size):
                args = {**fields, **dict.fromkeys(variant, "123456")}
                if frozenset(variant) in expected:
                    sync._build(operation, args)
                else:
                    with pytest.raises(RequestError):
                        sync._build(operation, args)

    async def check_async():
        async with v2.AsyncClient(**CONFIG) as client:
            check_overloads(get(client))
        if operation in ("pay.orderQuery", "secapi.pay.reverse"):
            async with v2.AsyncSandboxClient(**CONFIG) as sandbox:
                check_overloads(get(sandbox))

    asyncio.run(check_async())
    if operation in ("pay.orderQuery", "secapi.pay.reverse"):
        with v2.SandboxClient(**CONFIG) as sandbox:
            check_overloads(get(sandbox))
