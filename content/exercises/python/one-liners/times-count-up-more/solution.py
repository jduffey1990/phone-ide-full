def times(x, n=2):
    return x * n


def count_up(n):
    for i in range(n):
        yield i


def squares_gen(n):
    return (x * x for x in range(n))
