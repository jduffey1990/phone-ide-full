def test_bucket():
    """Return the list stored under key. If there is none, store a new empty list there first."""
    args = [{"a": [1]}, "a"]
    assert bucket(*args) == [1]
    assert args[0] == {"a": [1]}
    args = [{"a": [1]}, "b"]
    assert bucket(*args) == []
    assert args[0] == {"a": [1], "b": []}
