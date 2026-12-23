def key_of_max_value(d):
    return max(d, key=d.get)


def keys_by_value_desc(d):
    return sorted(d, key=d.get, reverse=True)


def sum_values(d):
    return sum(d.values())
