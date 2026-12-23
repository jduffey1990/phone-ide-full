from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def todo_summary(fetch_json: FetchJson) -> str:
    pass


async def main():
    print(await todo_summary(fetch_json))
