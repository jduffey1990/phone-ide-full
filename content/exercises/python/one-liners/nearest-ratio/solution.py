from fractions import Fraction


def nearest_ratio(x: float, max_bottom: int):
    return Fraction(x).limit_denominator(max_bottom)
