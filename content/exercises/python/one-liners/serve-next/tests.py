from collections import OrderedDict, deque


def test_serve_next():
    """Remove and return whoever is at the front (left end) of the queue, in O(1)."""
    args = [deque(["ann", "bob", "cy"])]
    assert serve_next(*args) == "ann"
    assert args[0] == deque(["bob", "cy"])
    args = [deque(["solo"])]
    assert serve_next(*args) == "solo"
    assert args[0] == deque()
