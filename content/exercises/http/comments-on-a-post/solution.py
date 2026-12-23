from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def comments_on_post(fetch_json: FetchJson, post_id: int) -> tuple[int, list[str]]:
    comments = await fetch_json(f"{API_URL}/comments?postId={post_id}")
    return len(comments), [c['name'] for c in comments]


async def main():
    count, names = await comments_on_post(fetch_json, 1)
    print(f"post 1 has {count} comments")
    for name in names:
        print(f"  - {name}")
