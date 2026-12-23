def test_pages_needed():
    """Pages needed to show every item: (10, 3) -> 4, (9, 3) -> 3, (0, 5) -> 0. Divide, then roun"""
    assert pages_needed(10, 3) == 4
    assert pages_needed(9, 3) == 3
    assert pages_needed(1, 5) == 1
    assert pages_needed(0, 5) == 0
