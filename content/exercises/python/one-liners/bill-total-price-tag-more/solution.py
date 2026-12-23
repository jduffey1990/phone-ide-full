from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def bill_total(prices: list[str]):
    return sum(Decimal(price) for price in prices)


from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def price_tag(text: str) -> str:
    return f"{Decimal(text):.2f}"


from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def clean_decimal(x: float):
    return Decimal(str(x))


from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


def tax_due(price: str, percent: str):
    return Decimal(price) * Decimal(percent) / 100
