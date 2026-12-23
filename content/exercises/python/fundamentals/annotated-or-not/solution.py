from dataclasses import dataclass
from typing import ClassVar


@dataclass
class LineItem:
    sku: str
    qty: int = 1
    TAX_RATE: ClassVar[float] = 0.08

    def total(self, unit_price: float) -> float:
        return round(self.qty * unit_price * (1 + self.TAX_RATE), 2)
