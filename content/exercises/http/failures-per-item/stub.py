import asyncio

from phone_ide import FetchError, fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def fetch_users(ids, fetch_json, limit=5):
    ...


async def main():
    users, failed = await fetch_users([1, 2, 999, 3], fetch_json)
    print(sorted(users), failed)
