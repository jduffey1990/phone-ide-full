def test_last_slash():
    """Index of the LAST '/' in path, or -1 if there is none."""
    assert last_slash("/usr/local/bin") == 10
    assert last_slash("file.txt") == -1
