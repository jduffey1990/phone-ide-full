from typing import Any, Hashable


class LruCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.items: dict[Hashable, Any] = {}

    def get(self, key: Hashable) -> Any:
        if key not in self.items:
            return None
        value = self.items.pop(key)
        self.items[key] = value
        return value

    def set(self, key: Hashable, value: Any) -> None:
        self.items.pop(key, None)
        self.items[key] = value
        if len(self.items) > self.capacity:
            del self.items[next(iter(self.items))]

    def __len__(self) -> int:
        return len(self.items)
