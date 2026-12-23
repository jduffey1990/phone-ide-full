import asyncio


async def test_alone():
    """One ticker on its own appends its name each time"""
    log = []
    await ticker(log, "a", 3)
    assert log == ["a", "a", "a"]


async def test_take_turns():
    """Two tickers alternate"""
    log = []
    await asyncio.gather(ticker(log, "a", 3), ticker(log, "b", 3))
    assert log == ["a", "b", "a", "b", "a", "b"]


async def test_uneven():
    """A shorter ticker drops out and the longer one carries on"""
    log = []
    await asyncio.gather(ticker(log, "a", 1), ticker(log, "b", 3))
    assert log == ["a", "b", "b", "b"]
