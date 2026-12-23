from decimal import Decimal


class Money:

    def __init__(self, currency: str, cents: int):
        self.currency = currency
        self.cents = cents

    @classmethod
    def parse(cls, text: str) -> "Money":
        currency, amount = text.split()
        return cls(currency, int(Decimal(amount) * 100))
