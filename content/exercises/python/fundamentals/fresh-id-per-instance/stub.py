from dataclasses import dataclass
from itertools import count

_ids = count(1)


@dataclass
class Ticket:
    title: str
    id: int = next(_ids)
