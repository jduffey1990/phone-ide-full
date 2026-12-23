from dataclasses import dataclass

from phone_ide import fetch_json


@dataclass
class Response:
    status: int
    headers: dict
    body: object = None


def header(response, name):
    for key, value in response.headers.items():
        if key.lower() == name.lower():
            return value
    return None


class EtagCache:
    def __init__(self, send):
        self.send = send
        self.entries = {}

    async def get(self, url):
        stored = self.entries.get(url)
        headers = {"If-None-Match": stored[0]} if stored else {}
        response = await self.send(url, headers)
        if response.status == 304 and stored:
            return stored[1]
        if response.status != 200:
            raise RuntimeError(f"HTTP {response.status}")
        etag = header(response, "ETag")
        if etag is not None:
            self.entries[url] = (etag, response.body)
        return response.body


async def main():
    async def send(url, headers):
        return Response(200, {}, await fetch_json(url, headers=headers))

    cache = EtagCache(send)
    print(await cache.get("https://jsonplaceholder.typicode.com/todos/1"))
