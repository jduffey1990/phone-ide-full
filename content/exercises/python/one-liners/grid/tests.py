def test_grid():
    """Every (row, col) coordinate, row by row: (2, 2) -> [(0, 0), (0, 1), (1, 0), (1, 1)]. No ne"""
    assert grid(2, 3) == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
    assert grid(1, 1) == [(0, 0)]
    assert grid(0, 3) == []
