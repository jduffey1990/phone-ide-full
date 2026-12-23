from typing import Any, Hashable


class LruCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.items: dict[Hashable, Any] = {}

    def get(self, key: Hashable) -> Any:
        return self.items.get(key)

    def set(self, key: Hashable, value: Any) -> None:
        self.items[key] = value

    def __len__(self) -> int:
        return len(self.items)
