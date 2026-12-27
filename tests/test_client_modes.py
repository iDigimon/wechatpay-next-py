"""Verify mixed-mode scheduling, lazy connections and client lifetime."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from unittest.mock import Mock

import httpx
import pytest
import test_v3 as wire

import wechatpay_next as sdk
from wechatpay_next import Client, ConfigurationError, v2, x402
from wechatpay_next.aio_api.pay.order import OrderAPI as AsyncOrderAPI
from wechatpay_next.api.pay.order import OrderAPI
from wechatpay_next.core.pools import Pools

credentials = wire.credentials


@pytest.mark.parametrize("protocol", [sdk, v2, x402])
def test_no_mode_specific_clients(protocol):
    for old in ("AsyncClient", "AsyncPartnerClient", "AsyncSandboxClient"):
        assert old not in protocol.__all__
        assert old not in dir(protocol)
        assert not hasattr(protocol, old)


@pytest.mark.parametrize(
    "factory, role",
    [
        (v2.Client, "merchant"),
        (v2.PartnerClient, "partner"),
        (v2.SandboxClient, "sandbox"),
    ],
)
def test_v2_client_keeps_one_identity(factory, role):
    identity = v2.Credentials(wire.APP, wire.MCH, "x" * 32)
    with factory(credentials=identity) as client:
        assert client.credentials is identity
        assert client.role == role
        with pytest.raises(AttributeError):
            client.credentials = identity
        with pytest.raises(AttributeError):
            client.role = role


def test_one_client_concurrent_dispatch(credentials):
    config, _, platform = credentials
    first, second = wire.ROUTES[:2]
    calls = []

    async def run():
        loop = asyncio.get_running_loop()
        started = asyncio.Event()
        finish = asyncio.Event()

        async def receive_async(request):
            assert request.url.raw_path.decode() == second["target"]
            calls.append("async")
            started.set()
            await asyncio.wait_for(finish.wait(), timeout=5)
            return wire.signed(platform, second["success"])

        def receive_sync(request):
            assert request.url.raw_path.decode() == first["target"]
            calls.append("sync")
            loop.call_soon_threadsafe(finish.set)
            return wire.signed(platform, first["success"])

        async with Client(
            **config,
            transport=httpx.MockTransport(receive_sync),
            async_transport=httpx.MockTransport(receive_async),
        ) as client:
            sync, aio = OrderAPI(client), AsyncOrderAPI(client)
            client.preload(sync.query, aio.query)
            assert calls == []
            task = asyncio.create_task(aio.query(**second["params"]))
            await asyncio.wait_for(started.wait(), timeout=5)
            result = await asyncio.to_thread(sync.query, **first["params"])
            assert result.out_trade_no == first["success"]["out_trade_no"]
            assert (await task).transaction_id == second["success"]["transaction_id"]
            assert calls == ["async", "sync"]
            with pytest.raises(ConfigurationError, match="aclose"):
                client.close()
            assert not client._pools.sync().is_closed
            assert not client._pools.asynchronous().is_closed
        await client.aclose()
        client.close()
        with pytest.raises(ConfigurationError, match="closed"):
            sync.query(**first["params"])
        with pytest.raises(ConfigurationError, match="closed"):
            await aio.query(**second["params"])

    asyncio.run(run())


def test_preload_and_sync_only_do_not_construct_async_pool(credentials, monkeypatch):
    config, _, platform = credentials
    transport = httpx.MockTransport(
        lambda request: wire.signed(platform, wire.ROUTES[0]["success"])
    )
    init = Mock(side_effect=AssertionError("unexpected async connection"))
    monkeypatch.setattr(httpx.AsyncClient, "__init__", init)
    with Client(**config, transport=transport) as client:
        sync, aio = OrderAPI(client), AsyncOrderAPI(client)
        client.preload(sync.query, aio.query)
        with pytest.raises(ConfigurationError, match="async with"):
            asyncio.run(aio.query(**wire.ROUTES[0]["params"]))
        sync.query(**wire.ROUTES[0]["params"])
    init.assert_not_called()


def test_concurrent_first_use_constructs_only_one_pool(monkeypatch):
    init = httpx.Client.__init__
    created = []

    def track(self, **kwargs):
        created.append(self)
        init(self, **kwargs)

    monkeypatch.setattr(httpx.Client, "__init__", track)
    pools = Pools(timeout=5, transport=httpx.MockTransport(Mock()))
    barrier = Barrier(6)

    def connect():
        barrier.wait(timeout=5)
        return pools.sync()

    with ThreadPoolExecutor(max_workers=6) as executor:
        futures = [executor.submit(connect) for _ in range(6)]
        results = [future.result() for future in futures]
    assert created == [results[0]]
    assert all(pool is created[0] for pool in results)
    pools.close()
    assert created[0].is_closed


def test_wrong_loop_does_not_send_or_discard_owned_pool(credentials):
    config, _, platform = credentials
    handler = Mock(return_value=wire.signed(platform, wire.ROUTES[0]["success"]))
    client = Client(**config, async_transport=httpx.MockTransport(handler))
    orders = AsyncOrderAPI(client)
    first = asyncio.new_event_loop()
    try:
        first.run_until_complete(orders.query(**wire.ROUTES[0]["params"]))
        with pytest.raises(ConfigurationError, match="event loop"):
            asyncio.run(orders.query(**wire.ROUTES[0]["params"]))
        with pytest.raises(ConfigurationError, match="event loop"):
            asyncio.run(client.aclose())
        handler.assert_called_once()
    finally:
        first.run_until_complete(client.aclose())
        first.close()


def test_injected_pools_are_independent(credentials):
    config, _, platform = credentials
    row = wire.ROUTES[0]

    async def run():
        handler = Mock(return_value=wire.signed(platform, row["success"]))
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as aio:
            with httpx.Client(transport=httpx.MockTransport(handler)) as sync:
                for wrong in (
                    {"http_client": aio},
                    {"async_http_client": sync},
                    {"http_client": sync, "transport": httpx.MockTransport(handler)},
                    {
                        "async_http_client": aio,
                        "async_transport": httpx.MockTransport(handler),
                    },
                    {"transport": httpx.AsyncBaseTransport()},
                    {"async_transport": httpx.BaseTransport()},
                ):
                    with pytest.raises(ConfigurationError):
                        Client(**config, **wrong)
                async with Client(
                    **config, http_client=sync, async_http_client=aio
                ) as client:
                    sync.close()
                    with pytest.raises(ConfigurationError, match="HTTPX"):
                        OrderAPI(client).query(**row["params"])
                    await AsyncOrderAPI(client).query(**row["params"])
                    handler.assert_called_once()
                assert not aio.is_closed

    asyncio.run(run())
