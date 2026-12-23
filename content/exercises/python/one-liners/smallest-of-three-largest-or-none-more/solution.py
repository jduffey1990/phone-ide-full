def smallest_of_three(a, b, c):
    return min(a, b, c)


def largest_or_none(arr):
    return max(arr, default=None)


def longest(words):
    return max(words, key=len)
