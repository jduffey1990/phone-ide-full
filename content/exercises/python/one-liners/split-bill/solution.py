from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def split_bill(total: str, people: int):
    return (Decimal(total) / people).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
