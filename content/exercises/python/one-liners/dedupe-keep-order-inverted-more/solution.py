def dedupe_keep_order(arr):
    return list(dict.fromkeys(arr))


def inverted(d):
    return {v: k for k, v in d.items()}


def filtered(d, min_val):
    return {k: v for k, v in d.items() if v >= min_val}
