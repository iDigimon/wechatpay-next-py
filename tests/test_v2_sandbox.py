"""One sandbox key request may be in flight for each client."""

import asyncio
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
import pytest

from wechatpay_next_py import ConfigurationError, TransportError, v2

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
        v2.SandboxClient(**CONFIG, http_client=http) as client,
        ThreadPoolExecutor(max_workers=1) as workers,
    ):
        first = workers.submit(client.get_sign_key)
        try:
            assert entered.wait(timeout=5)
            with pytest.raises(ConfigurationError):
                client.get_sign_key()
            assert attempts == [OPEN["target"]]
        finally:
            release.set()
        if fail_first:
            with pytest.raises(TransportError):
                first.result(timeout=5)
            client.get_sign_key()
        else:
            first.result(timeout=5)
        with pytest.raises(ConfigurationError):
            client.get_sign_key()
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

        async with (
            httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http,
            v2.AsyncSandboxClient(**CONFIG, http_client=http) as client,
        ):
            first = asyncio.create_task(client.get_sign_key())
            try:
                await asyncio.wait_for(entered.wait(), timeout=5)
                with pytest.raises(ConfigurationError):
                    await asyncio.wait_for(client.get_sign_key(), timeout=5)
                assert attempts == [OPEN["target"]]
            finally:
                if cancel_first:
                    first.cancel()
                release.set()
            if cancel_first:
                with pytest.raises(asyncio.CancelledError):
                    await first
                await client.get_sign_key()
            else:
                await first
            with pytest.raises(ConfigurationError):
                await client.get_sign_key()
            assert attempts == [OPEN["target"]] * (2 if cancel_first else 1)

    asyncio.run(run())
