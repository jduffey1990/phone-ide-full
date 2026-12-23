def test_evens_below():
    """0, 2, 4, ... stopping before n. No `if`, no `%`."""
    assert evens_below(7) == [0, 2, 4, 6]
    assert evens_below(6) == [0, 2, 4]
    assert evens_below(0) == []


def test_countdown():
    """n, n-1, ... down to 1: 3 -> [3, 2, 1]."""
    assert countdown(3) == [3, 2, 1]
    assert countdown(0) == []
