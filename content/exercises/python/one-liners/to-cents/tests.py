def test_to_cents():
    """Each price to 2 decimal places: 3.14159 -> 3.14."""
    assert to_cents([3.14159, 2.0, 0.999]) == [3.14, 2.0, 1.0]
