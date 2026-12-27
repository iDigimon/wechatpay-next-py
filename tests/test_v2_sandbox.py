"""One sandbox key request may be in flight for each client."""

import asyncio
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
import pytest

from wechatpay_next import ConfigurationError, TransportError, v2
from wechatpay_next.v2.aio_api.sandbox.sign_key import SignKeyAPI as AsyncSignKeyAPI
from wechatpay_next.v2.api.sandbox.sign_key import SignKeyAPI

OPEN = json.loads(
    (Path(__file__).parent / "fixtures" / "v2-sandbox.json").read_text(encoding="utf8")
)["open"]
CONFIG = {
    "app_id": "wxExample",
    "mch_id": OPEN["request"]["mch_id"],
    "api_v2_key": "0123456789abcdef" * 2,
}


@pytest.mark.parametrize("fail_first", [False, True])
def test_concurrent_key_request(fail_first):
    entered = threading.Event()
    release = threading.Event()
    attempts = []

    def respond(request):
        attempts.append(request.url.path)
        if len(attempts) == 1:
            entered.set()
            assert release.wait(timeout=5)
            if fail_first:
                raise httpx.ReadTimeout("synthetic")
        return httpx.Response(200, content=OPEN["response"].encode())

    with (
        httpx.Client(transport=httpx.MockTransport(respond)) as http,
        v2.SandboxClient(
            credentials=v2.Credentials(**CONFIG), http_client=http
        ) as client,
        ThreadPoolExecutor(max_workers=1) as workers,
    ):
        first = workers.submit(SignKeyAPI(client).initialize)
        try:
            assert entered.wait(timeout=5)
            with pytest.raises(ConfigurationError):
                SignKeyAPI(client).initialize()
            assert attempts == [OPEN["target"]]
        finally:
            release.set()
        if fail_first:
            with pytest.raises(TransportError):
                first.result(timeout=5)
            SignKeyAPI(client).initialize()
        else:
            first.result(timeout=5)
        with pytest.raises(ConfigurationError):
            SignKeyAPI(client).initialize()
        assert attempts == [OPEN["target"]] * (2 if fail_first else 1)


@pytest.mark.parametrize("cancel_first", [False, True])
def test_async_concurrent_key_request(cancel_first):
    async def run():
        entered = asyncio.Event()
        release = asyncio.Event()
        attempts = []

        async def respond(request):
            attempts.append(request.url.path)
            if len(attempts) == 1:
                entered.set()
                await release.wait()
            return httpx.Response(200, content=OPEN["response"].encode())

        def sync_respond(request):
            attempts.append(request.url.path)
            return httpx.Response(200, content=OPEN["response"].encode())

        sync = httpx.Client(transport=httpx.MockTransport(sync_respond))
        async with (
            httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http,
            v2.SandboxClient(
                credentials=v2.Credentials(**CONFIG),
                http_client=sync,
                async_http_client=http,
            ) as client,
        ):
            first = asyncio.create_task(AsyncSignKeyAPI(client).initialize())
            try:
                await asyncio.wait_for(entered.wait(), timeout=5)
                with pytest.raises(ConfigurationError):
                    await asyncio.wait_for(
                        AsyncSignKeyAPI(client).initialize(), timeout=5
                    )
                with pytest.raises(ConfigurationError, match="in progress"):
                    SignKeyAPI(client).initialize()
                assert attempts == [OPEN["target"]]
            finally:
                if cancel_first:
                    first.cancel()
                release.set()
            if cancel_first:
                with pytest.raises(asyncio.CancelledError):
                    await first
                SignKeyAPI(client).initialize()
            else:
                await first
            with pytest.raises(ConfigurationError):
                await AsyncSignKeyAPI(client).initialize()
            with pytest.raises(ConfigurationError):
                SignKeyAPI(client).initialize()
            assert attempts == [OPEN["target"]] * (2 if cancel_first else 1)
        assert not sync.is_closed
        sync.close()

    asyncio.run(run())
