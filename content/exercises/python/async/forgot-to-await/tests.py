async def test_saves_everything():
    """Every pair is in the store when save_all returns"""
    store = {}
    await save_all(store, [("a", 1), ("b", 2), ("c", 3)])
    assert store == {"a": 1, "b": 2, "c": 3}


async def test_later_write_wins():
    """Saves happen in order, so a repeated key keeps the last value"""
    store = {}
    await save_all(store, [("a", 1), ("a", 2)])
    assert store == {"a": 2}


async def test_empty():
    """Nothing to save leaves the store alone"""
    store = {"keep": 0}
    await save_all(store, [])
    assert store == {"keep": 0}
