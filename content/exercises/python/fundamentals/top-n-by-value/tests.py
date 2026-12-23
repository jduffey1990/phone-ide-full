def test_case_1():
    """problem_9_top_n({'a': 5, 'b': 2, 'c': 8, 'd': 1, 'e': 6}, 3)"""
    assert problem_9_top_n({'a': 5, 'b': 2, 'c': 8, 'd': 1, 'e': 6}, 3) == [('c', 8), ('e', 6), ('a', 5)]


def test_case_2():
    """problem_9_top_n({'a': 5, 'b': 2, 'c': 8}, 5)"""
    assert problem_9_top_n({'a': 5, 'b': 2, 'c': 8}, 5) == [('c', 8), ('a', 5), ('b', 2)]


def test_case_3():
    """problem_9_top_n({'a': 5, 'b': 2, 'c': 8}, 1)"""
    assert problem_9_top_n({'a': 5, 'b': 2, 'c': 8}, 1) == [('c', 8)]
