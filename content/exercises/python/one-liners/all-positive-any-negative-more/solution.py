def all_positive(arr):
    return all(x > 0 for x in arr)


def any_negative(arr):
    return any(x < 0 for x in arr)


def all_of_empty():
    return all([])
