def test_case_1():
    """problem_1_word_frequency example 1"""
    assert problem_1_word_frequency(['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']) == {'apple': 3, 'banana': 2, 'cherry': 1}


def test_case_2():
    """problem_1_word_frequency(['a', 'a', 'a'])"""
    assert problem_1_word_frequency(['a', 'a', 'a']) == {'a': 3}


def test_case_3():
    """problem_1_word_frequency([])"""
    assert problem_1_word_frequency([]) == {}


def test_case_4():
    """problem_1_word_frequency(['x', 'y', 'z'])"""
    assert problem_1_word_frequency(['x', 'y', 'z']) == {'x': 1, 'y': 1, 'z': 1}
