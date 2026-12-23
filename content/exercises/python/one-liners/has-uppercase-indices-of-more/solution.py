def has_uppercase(s):
    return any(c.isupper() for c in s)


def indices_of(arr, x):
    return [i for i, v in enumerate(arr) if v == x]


def first_and_rest(arr):
    first, *rest = arr
    return first, rest
