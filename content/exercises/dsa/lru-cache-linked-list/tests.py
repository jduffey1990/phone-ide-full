def test_evictions_follow_use_order():
    """Evictions follow the order of use across gets and puts"""
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    cache.put(4, 4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_missing_key():
    """A missing key is -1"""
    cache = LRUCache(1)
    assert cache.get(9) == -1


def test_update_refreshes():
    """Updating a key refreshes it and keeps the size"""
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(1) == 10
    assert cache.get(3) == 3


def test_get_protects():
    """A get protects a key from eviction"""
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1)
    cache.put(3, 3)
    assert cache.get(1) == 1
    assert cache.get(2) == -1


def test_capacity_one():
    """Capacity one keeps only the newest"""
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == -1
    assert cache.get(2) == 2


def test_one_eviction_per_put():
    """Each put over capacity evicts exactly one key, the least recent"""
    cache = LRUCache(3)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    cache.put(4, 4)
    assert cache.get(1) == -1
    cache.put(5, 5)
    assert cache.get(2) == -1
    assert cache.get(3) == 3


def test_stored_zero():
    """A stored value of 0 is a hit, not a miss"""
    cache = LRUCache(2)
    cache.put(7, 0)
    assert cache.get(7) == 0
