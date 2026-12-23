def bucket(groups: dict[str, list], key: str) -> list:
    return groups.setdefault(key, [])
