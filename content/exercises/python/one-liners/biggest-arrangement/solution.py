from functools import cache, cmp_to_key, partial, reduce


def biggest_arrangement(parts: list[str]) -> list[str]:
    return sorted(parts, key=cmp_to_key(lambda a, b: int(b + a) - int(a + b)))
