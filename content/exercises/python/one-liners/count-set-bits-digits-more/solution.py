def count_set_bits(n):
    return n.bit_count()


def digits(n):
    return [int(d) for d in str(n)]


def sign(x):
    return (x > 0) - (x < 0)
