def test_case_1():
    """problem_13_enumerate_custom(['a', 'b', 'c'], 10)"""
    assert problem_13_enumerate_custom(['a', 'b', 'c'], 10) == {10: 'a', 11: 'b', 12: 'c'}


def test_case_2():
    """problem_13_enumerate_custom(['x', 'y'], 1)"""
    assert problem_13_enumerate_custom(['x', 'y'], 1) == {1: 'x', 2: 'y'}


def test_case_3():
    """problem_13_enumerate_custom(['solo'], 100)"""
    assert problem_13_enumerate_custom(['solo'], 100) == {100: 'solo'}
