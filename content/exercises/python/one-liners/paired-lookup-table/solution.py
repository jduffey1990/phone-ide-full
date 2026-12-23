def paired(names: list[str], ages: list[int]) -> list[tuple]:
    return list(zip(names, ages))


def lookup_table(keys: list, values: list) -> dict:
    return dict(zip(keys, values))
