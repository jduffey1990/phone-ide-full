def right_align(cells: list[str], width: int) -> list[str]:
    return [cell.rjust(width) for cell in cells]
