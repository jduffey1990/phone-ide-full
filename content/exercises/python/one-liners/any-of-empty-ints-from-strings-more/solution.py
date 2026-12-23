def any_of_empty():
    return any([])


def ints_from_strings(strs):
    return list(map(int, strs))


def doubled_with_map(arr):
    return list(map(lambda x: x * 2, arr))
