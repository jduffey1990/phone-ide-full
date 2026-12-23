def test_twice():
    """Looping twice gives the songs twice"""
    p = Playlist(["a", "b"])
    assert (list(p), list(p)) == (["a", "b"], ["a", "b"])


def test_nested():
    """Nested loops see every pair"""
    p = Playlist(["a", "b"])
    assert [(x, y) for x in p for y in p] == [("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")]


def test_empty():
    """An empty playlist loops zero times"""
    assert list(Playlist([])) == []
