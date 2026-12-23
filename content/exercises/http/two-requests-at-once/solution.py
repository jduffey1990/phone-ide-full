import asyncio

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def posts_with_authors(fetch_json):
    posts, users = await asyncio.gather(fetch_json(f"{BASE}/posts"), fetch_json(f"{BASE}/users"))
    name_by_id = {user["id"]: user["name"] for user in users}
    return [{"title": post["title"], "author": name_by_id.get(post["userId"], "unknown")} for post in posts]


async def main():
    rows = await posts_with_authors(fetch_json)
    print(rows[:3])
