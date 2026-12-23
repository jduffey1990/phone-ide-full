def test_case_1():
    """problem_10_safe_float_conversion(['3.14', 42, 'hello', None, '100'])"""
    assert problem_10_safe_float_conversion(['3.14', 42, 'hello', None, '100']) == [3.14, 42.0, None, None, 100.0]


def test_case_2():
    """problem_10_safe_float_conversion([1, 2, 3])"""
    assert problem_10_safe_float_conversion([1, 2, 3]) == [1.0, 2.0, 3.0]


def test_case_3():
    """problem_10_safe_float_conversion(['abc', 'def'])"""
    assert problem_10_safe_float_conversion(['abc', 'def']) == [None, None]


def test_case_4():
    """problem_10_safe_float_conversion([])"""
    assert problem_10_safe_float_conversion([]) == []
