def square_lambda():
    return lambda x: x * x


def make_multiplier(n):
    return lambda x: x * n


def compose(f, g):
    return lambda x: f(g(x))
