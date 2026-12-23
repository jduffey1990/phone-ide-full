from dataclasses import dataclass


@dataclass
class Job:
    priority: int
    name: str
    payload: dict
