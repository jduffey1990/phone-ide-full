from collections import OrderedDict, deque


def test_spin():
    """In place: move the ring k steps to the right, wrapping around. Negative k goes left. Must """
    args = [deque([1, 2, 3, 4, 5]), 2]
    spin(*args)
    assert args[0] == deque([4, 5, 1, 2, 3])
    args = [deque([1, 2, 3, 4, 5]), -2]
    spin(*args)
    assert args[0] == deque([3, 4, 5, 1, 2])
    args = [deque([1, 2, 3]), 7]
    spin(*args)
    assert args[0] == deque([3, 1, 2])
    args = [deque(), 3]
    spin(*args)
    assert args[0] == deque()
