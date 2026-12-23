def make_source(count):
    """An async generator over range(count) that records when its finally block runs."""
    state = {"closed": False}

    async def rows():
        try:
            for i in range(count):
                yield i
        finally:
            state["closed"] = True

    return rows(), state


async def test_items():
    """Returns the first n items"""
    source, _ = make_source(10)
    assert await first_n(source, 3) == [0, 1, 2]


async def test_closed_after_break():
    """Stopping early has already run the generator's cleanup"""
    source, state = make_source(10)
    await first_n(source, 3)
    assert state["closed"] is True


async def test_short_source():
    """A source shorter than n gives everything and is closed"""
    source, state = make_source(2)
    assert await first_n(source, 5) == [0, 1]
    assert state["closed"] is True
