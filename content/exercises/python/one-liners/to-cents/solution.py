def to_cents(prices: list[float]) -> list[float]:
    return [round(price, 2) for price in prices]
