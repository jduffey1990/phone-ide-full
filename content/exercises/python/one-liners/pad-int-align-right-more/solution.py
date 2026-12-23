def pad_int(n, width):
    return f"{n:0{width}d}"


def align_right(s, width):
    return f"{s:>{width}}"


def align_left(s, width):
    return f"{s:<{width}}"
