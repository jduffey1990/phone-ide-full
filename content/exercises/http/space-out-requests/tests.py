import asyncio


class FakeTime:
    """A clock you move by hand, and a sleep that records how long each caller asked to wait."""

    def __init__(self):
        self.now = 0.0
        self.asked = []

    def clock(self):
        return self.now

    async def sleep(self, seconds):
        self.asked.append(round(seconds, 6))
        await asyncio.sleep(0)

    def waits(self):
        return sorted(w for w in self.asked if w > 0)


async def test_first_call_free():
    """The first caller does not wait"""
    t = FakeTime()
    await Spacer(2, t.clock, t.sleep).wait()
    assert t.waits() == []


async def test_concurrent_callers():
    """Three callers at once get slots 0, 0.5 and 1.0 seconds apart"""
    t = FakeTime()
    spacer = Spacer(2, t.clock, t.sleep)
    await asyncio.gather(spacer.wait(), spacer.wait(), spacer.wait())
    assert t.waits() == [0.5, 1.0]


async def test_partial_wait():
    """A caller 0.2 seconds after the last slot waits only the remaining 0.3"""
    t = FakeTime()
    spacer = Spacer(2, t.clock, t.sleep)
    await spacer.wait()
    t.now = 0.2
    await spacer.wait()
    assert t.waits() == [0.3]


async def test_idle_resets():
    """After a quiet spell longer than the interval, the next caller goes at once"""
    t = FakeTime()
    spacer = Spacer(2, t.clock, t.sleep)
    await spacer.wait()
    t.now = 5.0
    await spacer.wait()
    assert t.waits() == []


async def test_idle_time_not_banked():
    """Quiet time is not saved up: the caller after that still waits a full interval"""
    t = FakeTime()
    spacer = Spacer(2, t.clock, t.sleep)
    await spacer.wait()
    t.now = 5.0
    await spacer.wait()
    await spacer.wait()
    assert t.waits() == [0.5]
