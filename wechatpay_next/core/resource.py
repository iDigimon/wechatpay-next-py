"""Bind each V3 business API to its declared client type."""

from typing import Generic, TypeVar

from ..exceptions import ConfigurationError

_Owner = TypeVar("_Owner")


class Resource(Generic[_Owner]):
    """Bind one resource to its owning client."""

    _client_type: type[_Owner]

    def __init__(self, client: _Owner) -> None:
        """绑定已创建的客户端，复用其身份和连接池.

        Args:
            client: 与该业务类匹配的 V3 客户端。

        Raises:
            ConfigurationError: 协议或角色与业务类不匹配。
        """
        if not isinstance(client, self._client_type):
            raise ConfigurationError(f"expected a {self._client_type.__name__} client")
        self._client: _Owner = client
