from itertools import dropwhile


def body(lines: list) -> list:
    return list(dropwhile(lambda line: line.startswith("#"), lines))
