def test_case_1():
    """problem_7_sort_by_value({'a': 5, 'b': 2, 'c': 8, 'd': 1})"""
    assert problem_7_sort_by_value({'a': 5, 'b': 2, 'c': 8, 'd': 1}) == [('c', 8), ('a', 5), ('b', 2), ('d', 1)]


def test_case_2():
    """problem_7_sort_by_value({'x': 100})"""
    assert problem_7_sort_by_value({'x': 100}) == [('x', 100)]


def test_case_3():
    """problem_7_sort_by_value({'p': 3, 'q': 3, 'r': 3})"""
    assert problem_7_sort_by_value({'p': 3, 'q': 3, 'r': 3}) == [('p', 3), ('q', 3), ('r', 3)]
