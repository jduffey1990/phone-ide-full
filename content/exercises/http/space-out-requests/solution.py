import asyncio
import time

from phone_ide import fetch_json


class Spacer:
    def __init__(self, per_second, clock, sleep):
        self.interval = 1 / per_second
        self.clock = clock
        self.sleep = sleep
        self.next_slot = float("-inf")

    async def wait(self):
        now = self.clock()
        slot = max(now, self.next_slot)
        self.next_slot = slot + self.interval
        if slot > now:
            await self.sleep(slot - now)


async def main():
    spacer = Spacer(2, time.monotonic, asyncio.sleep)
    start = time.monotonic()

    async def one(todo_id):
        await spacer.wait()
        todo = await fetch_json(f"https://jsonplaceholder.typicode.com/todos/{todo_id}")
        print(f"{time.monotonic() - start:.1f}s", todo["title"])

    await asyncio.gather(*(one(i) for i in range(1, 5)))
