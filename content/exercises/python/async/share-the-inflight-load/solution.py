import asyncio


class Loader:
    def __init__(self, load):
        self.load = load
        self.pending = {}

    async def get(self, key):
        task = self.pending.get(key)
        if task is None:
            task = asyncio.create_task(self.load(key))
            self.pending[key] = task
            task.add_done_callback(lambda _: self.pending.pop(key, None))
        return await task
