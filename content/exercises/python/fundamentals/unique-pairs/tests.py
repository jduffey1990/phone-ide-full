def test_case_1():
    """problem_14_pairwise_combinations(['A', 'B', 'C', 'D'])"""
    assert problem_14_pairwise_combinations(['A', 'B', 'C', 'D']) == [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]


def test_case_2():
    """problem_14_pairwise_combinations(['X', 'Y'])"""
    assert problem_14_pairwise_combinations(['X', 'Y']) == [('X', 'Y')]


def test_case_3():
    """problem_14_pairwise_combinations([1, 2, 3])"""
    assert problem_14_pairwise_combinations([1, 2, 3]) == [(1, 2), (1, 3), (2, 3)]
