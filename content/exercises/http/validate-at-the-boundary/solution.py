from dataclasses import dataclass

from phone_ide import fetch_json


@dataclass(frozen=True)
class User:
    id: int
    name: str
    email: str
    city: str


def need(obj, key, kind, path):
    value = obj.get(key) if isinstance(obj, dict) else None
    if isinstance(value, bool) or not isinstance(value, kind):
        raise ValueError(f"{path} should be {kind.__name__}, got {value!r}")
    return value


def parse_user(raw) -> User:
    address = need(raw, "address", dict, "address")
    return User(
        id=need(raw, "id", int, "id"),
        name=need(raw, "name", str, "name"),
        email=need(raw, "email", str, "email"),
        city=need(address, "city", str, "address.city"),
    )


async def main():
    users = [parse_user(u) for u in await fetch_json("https://jsonplaceholder.typicode.com/users")]
    for user in users[:3]:
        print(user)
