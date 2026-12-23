import asyncio
from dataclasses import dataclass

from phone_ide import FetchError, fetch_json


@dataclass
class Response:
    status: int
    headers: dict
    body: object = None


def retryable(status):
    return status == 429 or 500 <= status <= 599


async def get_with_retry(url, get, sleep, delays=(0.5, 1.0, 2.0)):
    response = await get(url)
    for delay in delays:
        if not retryable(response.status):
            break
        await sleep(delay)
        response = await get(url)
    return response


async def real_get(url):
    try:
        return Response(200, {}, await fetch_json(url))
    except FetchError as e:
        return Response(e.status, {}, e.body)


async def main():
    response = await get_with_retry("https://jsonplaceholder.typicode.com/todos/1", real_get, asyncio.sleep)
    print(response.status, response.body)
