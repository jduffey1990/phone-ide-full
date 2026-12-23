def has_all_keys(d, keys):
    return all(k in d for k in keys)


def iterate_pairs(d):
    return [f"{k}={v}" for k, v in d.items()]
