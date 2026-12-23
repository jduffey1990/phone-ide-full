def keep_first_seen(items: list) -> list:
    return list(dict.fromkeys(items))
