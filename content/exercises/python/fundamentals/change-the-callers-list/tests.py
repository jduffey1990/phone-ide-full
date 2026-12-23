def test_caller_sees_it():
    """The caller's list loses its blank lines"""
    lines = ["a", "  ", "b", ""]
    drop_blank(lines)
    assert lines == ["a", "b"]


def test_same_object():
    """Other references to the same list see the change too"""
    lines = ["x", " "]
    alias = lines
    drop_blank(lines)
    assert alias == ["x"]


def test_returns_none():
    """In-place functions return None"""
    assert drop_blank(["a"]) is None
