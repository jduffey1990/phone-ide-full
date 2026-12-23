import asyncio


def make_parts(n):
    """A counting source and a slow handler that records how far ahead the source got."""
    state = {"read": 0, "handled": [], "max_ahead": 0}

    def source():
        for i in range(n):
            state["read"] += 1
            yield i

    async def handle(item):
        state["max_ahead"] = max(state["max_ahead"], state["read"] - len(state["handled"]))
        await asyncio.sleep(0)
        state["handled"].append(item)

    return source(), handle, state


async def test_handles_all_in_order():
    """Every item is handled, in order"""
    source, handle, state = make_parts(20)
    await produce_consume(source, handle, 3)
    assert state["handled"] == list(range(20))


async def test_bounded_lead():
    """The producer never reads more than size + 2 items ahead of the consumer"""
    source, handle, state = make_parts(100)
    await produce_consume(source, handle, 3)
    assert state["max_ahead"] <= 5


async def test_size_one():
    """Works with room for a single item"""
    source, handle, state = make_parts(10)
    await produce_consume(source, handle, 1)
    assert state["handled"] == list(range(10))
    assert state["max_ahead"] <= 3
