from dataclasses import dataclass

from phone_ide import fetch_json


@dataclass
class Response:
    status: int
    headers: dict
    body: object = None


class EtagCache:
    def __init__(self, send):
        self.send = send
        self.entries = {}

    async def get(self, url):
        ...


async def main():
    async def send(url, headers):
        return Response(200, {}, await fetch_json(url, headers=headers))

    cache = EtagCache(send)
    print(await cache.get("https://jsonplaceholder.typicode.com/todos/1"))
