from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def post_with_comments(fetch_json: FetchJson, post_id: int) -> dict[str, Any]:
    pass


async def main():
    import json
    print(json.dumps(await post_with_comments(fetch_json, 1), indent=2))
