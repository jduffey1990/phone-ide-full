from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def album_preview(fetch_json: FetchJson, album_id: int) -> tuple[int, list[str]]:
    photos = await fetch_json(f"{API_URL}/photos?albumId={album_id}")
    return len(photos), [p['title'] for p in photos[:5]]


async def main():
    count, titles = await album_preview(fetch_json, 3)
    print(f"Album 3 has {count} photos:")
    for title in titles:
        print(f"  - {title}")
