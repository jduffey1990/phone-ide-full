import re

CONVERTERS = {
    "int": (r"[0-9]+", int),
    "slug": (r"[-a-zA-Z0-9_]+", str),
    "str": (r"[^/]+", str),
}


def resolve(patterns, path):
    pass
