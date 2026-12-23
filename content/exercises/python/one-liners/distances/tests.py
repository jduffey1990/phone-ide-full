def test_distances():
    """How far each number is from zero: [-3, 2] -> [3, 2]."""
    assert distances([-3, 2, 0]) == [3, 2, 0]
