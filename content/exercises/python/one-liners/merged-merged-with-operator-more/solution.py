def merged(a, b):
    return {**a, **b}


def merged_with_operator(a, b):
    return a | b


def dict_with_default_values(keys, default):
    return dict.fromkeys(keys, default)
