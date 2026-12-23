def test_case_1():
    """problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 7)"""
    assert problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 7) == {'a': 10, 'c': 15}


def test_case_2():
    """problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 20)"""
    assert problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 20) == {}


def test_case_3():
    """problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 0)"""
    assert problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 0) == {'a': 10, 'b': 5, 'c': 15, 'd': 3}
