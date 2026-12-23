def _int_or(value, default):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def page_window(query, default_size=20, max_size=100):
    page = max(1, _int_or(query.get("page"), 1))
    size = min(max(1, _int_or(query.get("size"), default_size)), max_size)
    return (page - 1) * size, size
