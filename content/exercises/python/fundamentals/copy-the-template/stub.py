TEMPLATE = {"customer": None, "lines": [], "meta": {"source": "web", "tags": []}}


def new_order() -> dict:
    return dict(TEMPLATE)
