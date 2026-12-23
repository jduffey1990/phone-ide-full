def swap_first_last(arr):
    arr[0], arr[-1] = arr[-1], arr[0]


def names_from_dicts(people):
    return [p["name"] for p in people]
