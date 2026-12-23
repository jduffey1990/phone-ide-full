def test_pop_last():
    """pop_last"""
    assert (lambda a: pop_last(a) == 3 and a == [1, 2])([1, 2, 3])


def test_pop_first():
    """pop_first"""
    assert (lambda a: pop_first(a) == 1 and a == [2, 3])([1, 2, 3])


def test_pop_at():
    """pop_at"""
    assert (lambda a: pop_at(a, 1) == 2 and a == [1, 3])([1, 2, 3])
