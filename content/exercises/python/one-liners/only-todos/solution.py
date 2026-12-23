def only_todos(lines: list[str]) -> list[str]:
    return [line for line in lines if line.startswith("TODO")]
