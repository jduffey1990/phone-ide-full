from dataclasses import dataclass

from phone_ide import fetch_json


@dataclass(frozen=True)
class User:
    id: int
    name: str
    email: str
    city: str


def parse_user(raw) -> User:
    ...


async def main():
    users = [parse_user(u) for u in await fetch_json("https://jsonplaceholder.typicode.com/users")]
    for user in users[:3]:
        print(user)
