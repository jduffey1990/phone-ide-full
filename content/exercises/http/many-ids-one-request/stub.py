from urllib.parse import urlencode

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def posts_by_ids(ids: list[int], fetch_json) -> list[dict]:
    query = urlencode({"id": ",".join(str(i) for i in ids)})
    return await fetch_json(f"{BASE}/posts?{query}")


async def main():
    for post in await posts_by_ids([3, 1, 7], fetch_json):
        print(post["id"], post["title"])
