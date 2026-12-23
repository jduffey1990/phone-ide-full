def test_whole_root():
    """The largest int whose square is <= n: 17 -> 4. Must be exact for huge n, so no floats."""
    assert whole_root(17) == 4
    assert whole_root(16) == 4
    assert whole_root(0) == 0
    assert whole_root((10**8 + 1) ** 2 - 1) == 10**8
