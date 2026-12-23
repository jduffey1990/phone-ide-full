def inserted(intervals, new_interval):
    result = insert(intervals, new_interval)
    return [list(iv) for iv in result] if isinstance(result, (list, tuple)) else result


def test_spans_several():
    """The new interval swallows every interval it overlaps"""
    assert inserted([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]


def test_gap():
    """Falls into a gap without touching anything"""
    assert inserted([[1, 2], [6, 9]], [3, 4]) == [[1, 2], [3, 4], [6, 9]]


def test_touching():
    """Intervals that only touch are merged"""
    assert inserted([[1, 2], [5, 6]], [2, 5]) == [[1, 6]]


def test_before_everything():
    """Before everything"""
    assert inserted([[3, 4]], [0, 1]) == [[0, 1], [3, 4]]


def test_after_everything():
    """After everything"""
    assert inserted([[3, 4]], [6, 7]) == [[3, 4], [6, 7]]


def test_inside():
    """A new interval inside an existing one changes nothing"""
    assert inserted([[1, 10]], [3, 4]) == [[1, 10]]


def test_covers_all():
    """A new interval that covers everything is all that is left"""
    assert inserted([[2, 3], [5, 6], [8, 9]], [1, 10]) == [[1, 10]]


def test_empty():
    """Into an empty list"""
    assert inserted([], [5, 7]) == [[5, 7]]
