def evens_with_filter(arr):
    return list(filter(lambda x: x % 2 == 0, arr))


def truthy_with_filter(arr):
    return list(filter(None, arr))
