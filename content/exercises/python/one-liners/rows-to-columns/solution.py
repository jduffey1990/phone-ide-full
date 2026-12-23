def columns(rows: list) -> list:
    return [list(col) for col in zip(*rows)]
