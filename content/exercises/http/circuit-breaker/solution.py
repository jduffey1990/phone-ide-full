import time

from phone_ide import fetch_json


class CircuitOpen(Exception):
    pass


class Breaker:
    def __init__(self, threshold, cooldown, clock):
        self.threshold = threshold
        self.cooldown = cooldown
        self.clock = clock
        self.failures = 0
        self.opened_at = None

    async def call(self, fn):
        if self.opened_at is not None and self.clock() - self.opened_at < self.cooldown:
            raise CircuitOpen("failing fast")
        try:
            result = await fn()
        except Exception:
            self.failures += 1
            if self.opened_at is not None or self.failures >= self.threshold:
                self.opened_at = self.clock()
            raise
        self.failures = 0
        self.opened_at = None
        return result


async def main():
    breaker = Breaker(threshold=2, cooldown=30, clock=time.monotonic)
    for _ in range(4):
        try:
            await breaker.call(lambda: fetch_json("https://jsonplaceholder.typicode.com/todos/0"))
        except Exception as e:
            print(type(e).__name__, e)
