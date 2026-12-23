def drop_blank(lines: list) -> None:
    lines[:] = [line for line in lines if line.strip()]
