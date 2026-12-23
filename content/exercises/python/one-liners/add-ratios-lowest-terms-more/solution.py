from fractions import Fraction


def add_ratios(n1: int, d1: int, n2: int, d2: int):
    return Fraction(n1, d1) + Fraction(n2, d2)


from fractions import Fraction


def lowest_terms(n: int, d: int) -> tuple[int, int]:
    return Fraction(n, d).as_integer_ratio()


from fractions import Fraction


def parse_ratio(text: str):
    return Fraction(text)
