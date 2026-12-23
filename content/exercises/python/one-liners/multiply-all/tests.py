def test_multiply_all():
    """Fold the list down to one number by multiplying as you go: [2, 3, 4] -> 24. An empty list """
    assert multiply_all([2, 3, 4]) == 24
    assert multiply_all([5]) == 5
    assert multiply_all([-1, 2]) == -2
    assert multiply_all([]) == 1
