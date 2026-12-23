import time

from phone_ide import fetch_json


class TtlCache:
    def __init__(self, fetch_json, ttl, clock):
        self.fetch_json = fetch_json
        self.ttl = ttl
        self.clock = clock
        self.entries = {}

    async def get(self, url):
        ...


async def main():
    cache = TtlCache(fetch_json, ttl=60, clock=time.monotonic)
    url = "https://jsonplaceholder.typicode.com/todos/1"
    for _ in range(3):
        start = time.monotonic()
        todo = await cache.get(url)
        print(f"{(time.monotonic() - start) * 1000:.0f} ms", todo["title"])
