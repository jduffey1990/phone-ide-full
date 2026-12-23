import asyncio


class FakeDb:
    """Every method is one round trip, and other requests run during it."""

    def __init__(self):
        self.rows = {1: {"views": 0}}

    async def get(self, pk, field):
        await asyncio.sleep(0)
        return self.rows[pk][field]

    async def set(self, pk, field, value):
        await asyncio.sleep(0)
        self.rows[pk][field] = value

    async def add(self, pk, field, delta):
        await asyncio.sleep(0)
        self.rows[pk][field] += delta


async def test_one_request():
    """One request adds one view"""
    db = FakeDb()
    await record_view(db, 1)
    assert db.rows[1]["views"] == 1


async def test_concurrent_requests():
    """Ten requests at once add ten views"""
    db = FakeDb()
    await asyncio.gather(*(record_view(db, 1) for _ in range(10)))
    assert db.rows[1]["views"] == 10
