from __future__ import annotations

from copy import deepcopy
from threading import RLock
from typing import Any


class InMemoryBroker:
    """Thread-safe in-memory pub/sub store."""

    def __init__(self) -> None:
        self._data: dict[str, Any] = {}
        self._lock = RLock()

    def publish(self, topic: str, data: Any) -> None:
        with self._lock:
            self._data[topic] = deepcopy(data)

    def subscribe(self, topic: str) -> Any | None:
        with self._lock:
            value = self._data.get(topic)
            return deepcopy(value)


broker = InMemoryBroker()
