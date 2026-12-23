def test_later_comments_kept():
    """Comments after the preamble stay"""
    assert body(["# a", "# b", "x=1", "# keep", "y=2"]) == ["x=1", "# keep", "y=2"]


def test_no_preamble():
    """No leading comments, nothing dropped"""
    assert body(["x=1", "# c"]) == ["x=1", "# c"]


def test_all_comments():
    """A file of only comments has no body"""
    assert body(["# a", "# b"]) == []
