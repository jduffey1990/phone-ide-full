import asyncio
import time

from phone_ide import fetch_json


class Spacer:
    def __init__(self, per_second, clock, sleep):
        self.interval = 1 / per_second
        self.clock = clock
        self.sleep = sleep

    async def wait(self):
        ...


async def main():
    spacer = Spacer(2, time.monotonic, asyncio.sleep)
    start = time.monotonic()

    async def one(todo_id):
        await spacer.wait()
        todo = await fetch_json(f"https://jsonplaceholder.typicode.com/todos/{todo_id}")
        print(f"{time.monotonic() - start:.1f}s", todo["title"])

    await asyncio.gather(*(one(i) for i in range(1, 5)))
