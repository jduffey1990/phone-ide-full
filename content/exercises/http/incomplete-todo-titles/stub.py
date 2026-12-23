from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def incomplete_todo_titles(fetch_json: FetchJson, user_id: int) -> list[str]:
    pass


async def main():
    titles = await incomplete_todo_titles(fetch_json, 1)
    print(f"User 1 has {len(titles)} incomplete todos:")
    for title in titles:
        print(f"  - {title}")
