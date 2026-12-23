from dataclasses import dataclass


@dataclass(frozen=True)
class Seat:
    row: str
    number: int
