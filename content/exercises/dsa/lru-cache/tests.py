def test_over_capacity_drops_oldest():
    """Going over capacity drops the oldest"""
    c = LruCache(2)
    c.set("a", 1)
    c.set("b", 2)
    c.set("c", 3)
    assert [c.get("a"), c.get("b"), c.get("c")] == [None, 2, 3]


def test_get_makes_recent():
    """A get makes an entry recent again"""
    c = LruCache(2)
    c.set("a", 1)
    c.set("b", 2)
    c.get("a")
    c.set("c", 3)
    assert [c.get("a"), c.get("b")] == [1, None]


def test_update_does_not_evict():
    """Setting an existing key updates it and does not evict anyone"""
    c = LruCache(2)
    c.set("a", 1)
    c.set("b", 2)
    c.set("a", 10)
    assert [len(c), c.get("a"), c.get("b")] == [2, 10, 2]


def test_reset_makes_recent():
    """Re-setting a key makes it recent"""
    c = LruCache(2)
    c.set("a", 1)
    c.set("b", 2)
    c.set("a", 10)
    c.set("c", 3)
    assert [c.get("a"), c.get("b")] == [10, None]


def test_stored_zero_counts_as_use():
    """A stored 0 still counts as a use"""
    c = LruCache(2)
    c.set("zero", 0)
    c.set("b", 2)
    assert c.get("zero") == 0
    c.set("c", 3)
    assert [c.get("zero"), c.get("b")] == [0, None]
