import asyncio

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def posts_with_authors(posts, fetch_json):
    user_ids = list(dict.fromkeys(post["userId"] for post in posts))
    users = await asyncio.gather(*(fetch_json(f"{BASE}/users/{uid}") for uid in user_ids))
    names = {uid: user["name"] for uid, user in zip(user_ids, users)}
    return [{**post, "author": names[post["userId"]]} for post in posts]


async def main():
    posts = await fetch_json(f"{BASE}/posts?_limit=25")
    for post in (await posts_with_authors(posts, fetch_json))[::8]:
        print(post["author"], "-", post["title"][:30])
