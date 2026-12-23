from dataclasses import dataclass, field


@dataclass(order=True)
class Job:
    priority: int
    name: str
    payload: dict = field(compare=False)
