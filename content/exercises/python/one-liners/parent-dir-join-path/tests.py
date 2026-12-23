def test_parent_dir():
    """parent_dir"""
    assert parent_dir("a/b/c.txt") == "a/b"


def test_join_path():
    """join_path"""
    assert join_path("a", "b.txt") == "a/b.txt"
