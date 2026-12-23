from itertools import islice


def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def first_n_fibs(n: int) -> list:
    return list(islice(fibonacci(), n))
