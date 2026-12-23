from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def round_cents(amount: str):
    return Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
