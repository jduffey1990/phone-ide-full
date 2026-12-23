def test_last_two():
    """The last two lines"""
    assert tail(["a", "b", "c"], 2) == ["b", "c"]


def test_zero():
    """Zero lines means none, not all of them"""
    assert tail(["a", "b", "c"], 0) == []


def test_more_than_there_are():
    """Asking for more than exist gives them all"""
    assert tail(["a", "b"], 5) == ["a", "b"]


def test_exact():
    """Asking for exactly all of them"""
    assert tail(["a", "b"], 2) == ["a", "b"]


def test_new_list():
    """Returns a new list"""
    lines = ["a"]
    assert tail(lines, 5) is not lines
