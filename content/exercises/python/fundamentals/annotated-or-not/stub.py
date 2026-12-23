from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    qty = 1
    TAX_RATE = 0.08

    def total(self, unit_price: float) -> float:
        return round(self.qty * unit_price * (1 + self.TAX_RATE), 2)
