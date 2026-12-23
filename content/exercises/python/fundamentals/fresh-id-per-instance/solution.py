from dataclasses import dataclass, field
from itertools import count

_ids = count(1)


@dataclass
class Ticket:
    title: str
    id: int = field(default_factory=lambda: next(_ids))
