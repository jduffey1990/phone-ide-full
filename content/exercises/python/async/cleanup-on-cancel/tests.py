import asyncio


class Pool:
    """A fake pool that tracks which connections are out."""

    def __init__(self):
        self.out = set()
        self.next_id = 1

    def acquire(self):
        conn = self.next_id
        self.next_id += 1
        self.out.add(conn)
        return conn

    def release(self, conn):
        self.out.remove(conn)


async def test_normal():
    """Returns the work's result and gives the connection back"""
    pool = Pool()

    async def work(conn):
        await asyncio.sleep(0)
        return f"rows from {conn}"

    assert await with_connection(pool, work) == "rows from 1"
    assert pool.out == set()


async def test_error():
    """A failing query still gives the connection back, and the error reaches the caller"""
    pool = Pool()

    async def work(conn):
        await asyncio.sleep(0)
        raise ValueError("bad query")

    try:
        await with_connection(pool, work)
    except ValueError:
        pass
    else:
        assert False, "the ValueError should reach the caller"
    assert pool.out == set()


async def test_cancelled():
    """A cancelled task gives the connection back and still ends up cancelled"""
    pool = Pool()

    async def work(conn):
        await asyncio.Event().wait()

    task = asyncio.create_task(with_connection(pool, work))
    await asyncio.sleep(0)
    assert pool.out == {1}
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert pool.out == set()
    assert task.cancelled() is True
