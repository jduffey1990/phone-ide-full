def test_case_1():
    """problem_4_filter_and_transform([1, 2, 3, 4, 5, 6])"""
    assert problem_4_filter_and_transform([1, 2, 3, 4, 5, 6]) == [4, 16, 36]


def test_case_2():
    """problem_4_filter_and_transform([2, 4, 6, 8])"""
    assert problem_4_filter_and_transform([2, 4, 6, 8]) == [4, 16, 36, 64]


def test_case_3():
    """problem_4_filter_and_transform([1, 3, 5])"""
    assert problem_4_filter_and_transform([1, 3, 5]) == []


def test_case_4():
    """problem_4_filter_and_transform([10])"""
    assert problem_4_filter_and_transform([10]) == [100]
