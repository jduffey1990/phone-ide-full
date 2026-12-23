from collections import OrderedDict, deque


def test_touch():
    """In place: mark key as most recently used by sending it to the back of the order. One call,"""
    args = [OrderedDict(a=1, b=2, c=3), "a"]
    touch(*args)
    assert args[0] == OrderedDict(b=2, c=3, a=1)
    args = [OrderedDict(a=1, b=2, c=3), "c"]
    touch(*args)
    assert args[0] == OrderedDict(a=1, b=2, c=3)
    args = [OrderedDict(a=1), "a"]
    touch(*args)
    assert args[0] == OrderedDict(a=1)
