from decimal import Decimal


def split(total: str, people: int) -> list:
    base, extra = divmod(int(Decimal(total) * 100), people)
    return [Decimal(base + 1 if i < extra else base) / 100 for i in range(people)]
