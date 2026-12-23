from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def post_with_comments(fetch_json: FetchJson, post_id: int) -> dict[str, Any]:
    post = await fetch_json(f"{API_URL}/posts/{post_id}")
    comments = await fetch_json(f"{API_URL}/posts/{post_id}/comments")
    post["comments"] = [
        {'id': c['id'], 'name': c['name'], 'email': c['email'], 'body': c['body']}
        for c in comments
    ]
    return post


async def main():
    import json
    print(json.dumps(await post_with_comments(fetch_json, 1), indent=2))
