class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected

def copy_list_ok(m):
    a = [1, 2]
    b = m.copy_list(a)
    b.append(3)
    return a == [1, 2] and b == [1, 2, 3]


def test_reverse_in_place():
    """reverse_in_place"""
    assert mutates_returns_none(reverse_in_place, [1, 2, 3], [3, 2, 1])


def test_clear_all():
    """clear_all"""
    assert mutates_returns_none(clear_all, [1, 2], [])


def test_copy_list():
    """copy_list"""
    assert copy_list_ok(m)
