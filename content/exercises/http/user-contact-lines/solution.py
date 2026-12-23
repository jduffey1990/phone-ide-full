from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def user_contact_lines(fetch_json: FetchJson) -> list[str]:
    users = await fetch_json(f"{API_URL}/users")
    return [f"user {u['name']} has an email of {u['email']}" for u in users]


async def main():
    for line in await user_contact_lines(fetch_json):
        print(line)
