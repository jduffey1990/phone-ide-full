import asyncio

from phone_ide import FetchError, fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def fetch_users(ids, fetch_json, limit=5):
    permits = asyncio.Semaphore(limit)
    users, failed = {}, {}

    async def one(user_id):
        async with permits:
            try:
                users[user_id] = await fetch_json(f"{BASE}/users/{user_id}")
            except FetchError as e:
                failed[user_id] = e.status

    await asyncio.gather(*(one(i) for i in ids))
    return users, failed


async def main():
    users, failed = await fetch_users([1, 2, 999, 3], fetch_json)
    print(sorted(users), failed)
