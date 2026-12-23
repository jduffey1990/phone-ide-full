def safe_lookup(data, path):
    cur = data
    try:
        for key in path:
            cur = cur[key]
        return cur
    except (KeyError, TypeError):
        return None
