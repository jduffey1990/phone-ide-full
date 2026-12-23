import asyncio

from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def get_with_timeout(url, fetch_json, seconds):
    try:
        async with asyncio.timeout(seconds) as deadline:
            return await fetch_json(url)
    except TimeoutError:
        if deadline.expired():
            raise TimeoutError(f"timed out after {seconds}s") from None
        raise


async def main():
    print(await get_with_timeout(f"{BASE}/todos/1", fetch_json, 5))
    try:
        await get_with_timeout(f"{BASE}/photos", fetch_json, 0.001)
    except TimeoutError as e:
        print(e)
