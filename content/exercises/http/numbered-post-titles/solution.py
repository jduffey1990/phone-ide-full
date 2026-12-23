from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def numbered_post_titles(fetch_json: FetchJson, user_id: int) -> list[str]:
    posts = await fetch_json(f"{API_URL}/posts?userId={user_id}")
    return [
        f"The title for user {user_id}'s post {n} is {post['title']}"
        for n, post in enumerate(posts, 1)
    ]


async def main():
    for line in await numbered_post_titles(fetch_json, 5):
        print(line)
