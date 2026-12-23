import asyncio

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def get_with_timeout(url, fetch_json, seconds):
    ...


async def main():
    print(await get_with_timeout(f"{BASE}/todos/1", fetch_json, 5))
    try:
        await get_with_timeout(f"{BASE}/photos", fetch_json, 0.001)
    except TimeoutError as e:
        print(e)
