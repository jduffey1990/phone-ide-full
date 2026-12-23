import re

CONVERTERS = {
    "int": (r"[0-9]+", int),
    "slug": (r"[-a-zA-Z0-9_]+", str),
    "str": (r"[^/]+", str),
}


def resolve(patterns, path):
    for route, name in patterns:
        convert = {}

        def to_group(m):
            kind, key = m.group(1), m.group(2)
            regex, to_python = CONVERTERS[kind]
            convert[key] = to_python
            return f"(?P<{key}>{regex})"

        m = re.fullmatch(re.sub(r"<(\w+):(\w+)>", to_group, route), path)
        if m:
            return name, {k: convert[k](v) for k, v in m.groupdict().items()}
    return None
