from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def numbered_post_titles(fetch_json: FetchJson, user_id: int) -> list[str]:
    pass


async def main():
    for line in await numbered_post_titles(fetch_json, 5):
        print(line)
