import copy

TEMPLATE = {"customer": None, "lines": [], "meta": {"source": "web", "tags": []}}


def new_order() -> dict:
    return copy.deepcopy(TEMPLATE)
