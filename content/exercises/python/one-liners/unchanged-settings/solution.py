def unchanged(old: dict, new: dict) -> dict:
    return dict(old.items() & new.items())
