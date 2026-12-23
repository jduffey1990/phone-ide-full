import asyncio

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def posts_with_authors(posts, fetch_json):
    ...


async def main():
    posts = await fetch_json(f"{BASE}/posts?_limit=25")
    for post in (await posts_with_authors(posts, fetch_json))[::8]:
        print(post["author"], "-", post["title"][:30])
