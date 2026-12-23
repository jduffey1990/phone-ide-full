def keys_sorted(d):
    return sorted(d)


def items_sorted_by_key(d):
    return sorted(d.items())


def items_sorted_by_value(d):
    return sorted(d.items(), key=lambda kv: kv[1])
