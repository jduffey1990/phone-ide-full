def pages(items: list, size: int) -> list:
    return [items[i:i + size] for i in range(0, len(items), size)]
