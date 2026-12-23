def test_numbered():
    """A list of (index, item) pairs: ['a', 'b'] -> [(0, 'a'), (1, 'b')]."""
    assert numbered(["a", "b"]) == [(0, "a"), (1, "b")]
    assert numbered([]) == []


def test_ranked():
    """Label each name with its place, counting from 1: ['ann', 'bob'] -> ['1. ann', '2. bob']."""
    assert ranked(["ann", "bob"]) == ["1. ann", "2. bob"]
