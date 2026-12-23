import math


def test_lowest():
    """The smallest number, or positive infinity when the list is empty (the usual starting value"""
    assert lowest([3, 1, 2]) == 1
    assert lowest([-1.5]) == -1.5
    assert lowest([]) == math.inf
