from dataclasses import asdict, dataclass


@dataclass
class User:
    name: str
    age: int


def to_dict(obj):
    return asdict(obj)
