from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def first_album_with_photos(fetch_json: FetchJson, user_id: int) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    pass


async def main():
    import json
    users, album = await first_album_with_photos(fetch_json, 2)
    print(json.dumps(users, indent=2))
    print(json.dumps(album, indent=1))
