from decimal import Decimal


def split(total: str, people: int) -> list:
    share = (Decimal(total) / people).quantize(Decimal("0.01"))
    return [share] * people
