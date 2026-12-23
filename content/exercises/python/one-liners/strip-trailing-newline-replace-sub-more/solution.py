def strip_trailing_newline(s):
    return s.rstrip("\n")


def replace_sub(s, old, new):
    return s.replace(old, new)


def replace_first_only(s, old, new):
    return s.replace(old, new, 1)
