def test_chomp():
    """Remove whitespace from the right end only, so the indentation on the left survives."""
    assert chomp(["    x = 1  \n", "y\t", "  "]) == ["    x = 1", "y", ""]
