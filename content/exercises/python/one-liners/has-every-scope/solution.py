def can_access(required: list, granted: str) -> bool:
    return set(required) <= set(granted.split())
