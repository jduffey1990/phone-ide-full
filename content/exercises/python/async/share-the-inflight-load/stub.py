import asyncio


class Loader:
    def __init__(self, load):
        self.load = load
        self.pending = {}

    async def get(self, key):
        return await self.load(key)
