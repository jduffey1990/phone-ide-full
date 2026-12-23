def test_basic():
    assert to_cents([1.10, 0.07, 19.99]) == [110, 7, 1999]


def test_the_truncation_trap():
    # int(1.15 * 100) would be 114; round must give 115
    assert to_cents([1.15]) == [115]
    assert all(isinstance(c, int) for c in to_cents([1.10, 2.20]))


def test_empty():
    assert to_cents([]) == []
