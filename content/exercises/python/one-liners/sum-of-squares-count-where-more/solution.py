def sum_of_squares(arr):
    return sum(x * x for x in arr)


def count_where(arr, pred):
    return sum(1 for x in arr if pred(x))


def strip_non_alnum(s):
    return "".join(c for c in s if c.isalnum())
