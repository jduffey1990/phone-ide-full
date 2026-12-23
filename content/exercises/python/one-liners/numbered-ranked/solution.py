def numbered(items: list) -> list[tuple]:
    return [(idx, val) for idx, val in enumerate(items)]


def ranked(names: list[str]) -> list[str]:
    return [f"{idx + 1}. {val}" for idx, val in enumerate(names)]
