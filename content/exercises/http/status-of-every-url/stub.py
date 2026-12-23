import asyncio

from phone_ide import FetchError, fetch_json


async def fetch_all(urls: list[str], get_status) -> list[tuple]:
    pass


async def status_of(url):
    try:
        await fetch_json(url)
        return 200
    except FetchError as e:
        return e.status


async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/todos/1",
        "https://jsonplaceholder.typicode.com/todos/99999",
    ]
    print(await fetch_all(urls, status_of))
