def test_run_lengths():
    """Each run of a repeated character with its length: 'aaabaa' -> [('a', 3), ('b', 1), ('a', 2"""
    assert run_lengths("aaabccaa") == [("a", 3), ("b", 1), ("c", 2), ("a", 2)]
    assert run_lengths("x") == [("x", 1)]
    assert run_lengths("") == []
