from collections.abc import Awaitable, Callable
from typing import Any

from phone_ide import fetch_json

API_URL = 'https://jsonplaceholder.typicode.com'

FetchJson = Callable[..., Awaitable[Any]]


async def first_album_with_photos(fetch_json: FetchJson, user_id: int) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    users = await fetch_json(f"{API_URL}/users?id={user_id}")
    albums = await fetch_json(f"{API_URL}/albums?userId={user_id}")
    first_album = albums[0]
    photos = await fetch_json(f"{API_URL}/photos?albumId={first_album['id']}")
    first_album["photos"] = [
        {'id': p['id'], 'title': p['title'], 'url': p['url'], 'thumbnailUrl': p['thumbnailUrl']}
        for p in photos
    ]
    return users, first_album


async def main():
    import json
    users, album = await first_album_with_photos(fetch_json, 2)
    print(json.dumps(users, indent=2))
    print(json.dumps(album, indent=1))
