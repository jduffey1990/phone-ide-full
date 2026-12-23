def test_case_1():
    """problem_11_type_filter([1, 'hello', 3.14, None, 42, 'world'], int, str)"""
    assert problem_11_type_filter([1, 'hello', 3.14, None, 42, 'world'], int, str) == [1, 'hello', 42, 'world']


def test_case_2():
    """problem_11_type_filter([1, 2.5, 'text', None, True], int, float)"""
    assert problem_11_type_filter([1, 2.5, 'text', None, True], int, float) == [1, 2.5, True]


def test_case_3():
    """problem_11_type_filter([1, 2, 3], str)"""
    assert problem_11_type_filter([1, 2, 3], str) == []
