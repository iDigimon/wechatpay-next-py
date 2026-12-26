"""Typed session contracts shared by the generated resource trees."""

from typing import Any, Generic, Mapping, Protocol, TypeVar

from .download import AsyncDownloadManager, DownloadManager


class Executor(Protocol):
    """Synchronous operations available to a bound resource."""

    download: DownloadManager

    def _execute(self, operation: str, fields: Mapping[str, Any]) -> Any: ...


class AsyncExecutor(Protocol):
    """Native asynchronous operations available to a bound resource."""

    download: AsyncDownloadManager

    async def _execute(self, operation: str, fields: Mapping[str, Any]) -> Any: ...


_Owner = TypeVar("_Owner", Executor, AsyncExecutor)


class Resource(Generic[_Owner]):
    """Bind one resource to its owning client."""

    def __init__(self, client: _Owner) -> None:
        """Keep the owning client to reuse its credentials and connection pool."""
        self._client: _Owner = client
