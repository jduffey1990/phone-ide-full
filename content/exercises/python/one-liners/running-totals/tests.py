def test_running_totals():
    """The sum so far at each position: [1, 2, 3, 4] -> [1, 3, 6, 10]."""
    assert running_totals([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_totals([5, -5, 2]) == [5, 0, 2]
    assert running_totals([]) == []
