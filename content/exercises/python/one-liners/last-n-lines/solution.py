def tail(lines: list, n: int) -> list:
    return lines[max(len(lines) - n, 0):]
