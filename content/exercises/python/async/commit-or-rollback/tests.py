import asyncio


class FakeDb:
    def __init__(self):
        self.log = []

    async def begin(self):
        self.log.append("begin")

    async def commit(self):
        self.log.append("commit")

    async def rollback(self):
        self.log.append("rollback")


async def test_commit():
    """A block that finishes commits"""
    db = FakeDb()
    async with transaction(db):
        db.log.append("work")
    assert db.log == ["begin", "work", "commit"]


async def test_rollback_on_error():
    """A block that raises rolls back, and the error reaches the caller"""
    db = FakeDb()
    try:
        async with transaction(db):
            raise ValueError("bad row")
    except ValueError:
        pass
    else:
        assert False, "the ValueError should reach the caller"
    assert db.log == ["begin", "rollback"]


async def test_rollback_on_cancel():
    """A cancelled task rolls back and stays cancelled"""
    db = FakeDb()

    async def job():
        async with transaction(db):
            await asyncio.Event().wait()

    task = asyncio.create_task(job())
    await asyncio.sleep(0)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert db.log == ["begin", "rollback"]
    assert task.cancelled() is True
