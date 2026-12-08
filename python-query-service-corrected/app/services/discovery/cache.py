import threading
from cachetools import TTLCache


class DiscoveryCache:
    def __init__(self, ttl_seconds: int, maxsize: int = 256):
        self._c: TTLCache = TTLCache(maxsize=maxsize, ttl=ttl_seconds)
        self._lock = threading.Lock()

    @staticmethod
    def key(keywords: list[str]) -> tuple[str, ...]:
        return tuple(sorted(k.lower() for k in keywords))

    def get(self, keywords: list[str]):
        with self._lock:
            return self._c.get(self.key(keywords))

    def set(self, keywords: list[str], value) -> None:
        with self._lock:
            self._c[self.key(keywords)] = value
