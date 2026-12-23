def newest_first(versions: list) -> list:
    return sorted(versions, key=lambda v: tuple(int(p) for p in v.split(".")), reverse=True)
