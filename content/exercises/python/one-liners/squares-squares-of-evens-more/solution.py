def squares(n):
    return [x * x for x in range(n)]


def squares_of_evens(arr):
    return [x * x for x in arr if x % 2 == 0]


def parity_labels(arr):
    return ["even" if x % 2 == 0 else "odd" for x in arr]
