from decimal import Decimal


class Money:

    def __init__(self, currency: str, cents: int):
        self.currency = currency
        self.cents = cents

    @staticmethod
    def parse(text: str) -> "Money":
        currency, amount = text.split()
        return Money(currency, int(Decimal(amount) * 100))
