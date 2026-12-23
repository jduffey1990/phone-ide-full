class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def slice_copy_ok(m):
    a = [1, 2]
    b = m.shallow_copy_slice(a)
    b.append(3)
    return a == [1, 2] and b == [1, 2, 3]


def test_shallow_copy_slice():
    """shallow_copy_slice"""
    assert slice_copy_ok(m)


def test_last_item():
    """last_item"""
    assert last_item([1, 2, 3]) == 3


def test_second_to_last():
    """second_to_last"""
    assert second_to_last([1, 2, 3]) == 2
