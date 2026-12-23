import time

from phone_ide import fetch_json


class CircuitOpen(Exception):
    pass


class Breaker:
    def __init__(self, threshold, cooldown, clock):
        self.threshold = threshold
        self.cooldown = cooldown
        self.clock = clock

    async def call(self, fn):
        ...


async def main():
    breaker = Breaker(threshold=2, cooldown=30, clock=time.monotonic)
    for _ in range(4):
        try:
            await breaker.call(lambda: fetch_json("https://jsonplaceholder.typicode.com/todos/0"))
        except Exception as e:
            print(type(e).__name__, e)
