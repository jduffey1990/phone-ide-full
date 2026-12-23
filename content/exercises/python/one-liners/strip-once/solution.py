def nonblank(lines: list) -> list:
    return [s for line in lines if (s := line.strip())]
