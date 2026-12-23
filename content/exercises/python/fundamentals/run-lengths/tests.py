def test_run_lengths():
    """run_lengths"""
    assert run_lengths("aaabcc") == [("a", 3), ("b", 1), ("c", 2)]
