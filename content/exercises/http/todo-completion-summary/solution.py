from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def todo_summary(fetch_json: FetchJson) -> str:
    todos = await fetch_json(f"{API_URL}/todos")
    total = len(todos)
    completed_count = sum(1 for todo in todos if todo["completed"])
    return f"there are {completed_count} completed todos in a list of {total}, leaving {total - completed_count} to complete"


async def main():
    print(await todo_summary(fetch_json))
