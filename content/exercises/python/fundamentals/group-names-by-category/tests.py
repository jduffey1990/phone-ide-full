def test_case_1():
    """problem_2_group_by_category example 1"""
    assert problem_2_group_by_category([{'name': 'apple', 'category': 'fruit'}, {'name': 'carrot', 'category': 'vegetable'}, {'name': 'banana', 'category': 'fruit'}]) == {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}


def test_case_2():
    """problem_2_group_by_category example 2"""
    assert problem_2_group_by_category([{'name': 'a', 'category': 'X'}, {'name': 'b', 'category': 'X'}, {'name': 'c', 'category': 'X'}]) == {'X': ['a', 'b', 'c']}


def test_case_3():
    """problem_2_group_by_category([])"""
    assert problem_2_group_by_category([]) == {}
