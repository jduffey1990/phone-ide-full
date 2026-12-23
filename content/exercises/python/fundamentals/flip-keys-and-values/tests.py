def test_case_1():
    """problem_5_invert_dict({'a': 1, 'b': 2, 'c': 3})"""
    assert problem_5_invert_dict({'a': 1, 'b': 2, 'c': 3}) == {1: 'a', 2: 'b', 3: 'c'}


def test_case_2():
    """problem_5_invert_dict({'x': 100, 'y': 200})"""
    assert problem_5_invert_dict({'x': 100, 'y': 200}) == {100: 'x', 200: 'y'}


def test_case_3():
    """problem_5_invert_dict({})"""
    assert problem_5_invert_dict({}) == {}
