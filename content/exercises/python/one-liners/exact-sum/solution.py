from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def exact_sum(a: str, b: str):
    return Decimal(a) + Decimal(b)
