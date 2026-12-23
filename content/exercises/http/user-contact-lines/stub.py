from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def user_contact_lines(fetch_json: FetchJson) -> list[str]:
    pass


async def main():
    for line in await user_contact_lines(fetch_json):
        print(line)
