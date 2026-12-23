def test_case_1():
    """problem_15_sliding_window([1, 2, 3, 4, 5], 3)"""
    assert problem_15_sliding_window([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]


def test_case_2():
    """problem_15_sliding_window([10, 20, 30, 40], 2)"""
    assert problem_15_sliding_window([10, 20, 30, 40], 2) == [15.0, 25.0, 35.0]


def test_case_3():
    """problem_15_sliding_window([5, 5, 5, 5], 4)"""
    assert problem_15_sliding_window([5, 5, 5, 5], 4) == [5.0]


def test_case_4():
    """problem_15_sliding_window([1, 2, 3], 1)"""
    assert problem_15_sliding_window([1, 2, 3], 1) == [1.0, 2.0, 3.0]
