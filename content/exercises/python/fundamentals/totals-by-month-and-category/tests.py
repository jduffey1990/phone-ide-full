def test_case_1():
    """problem_3_nested_totals example 1"""
    assert problem_3_nested_totals([{'month': '2025-01', 'category': 'food', 'amount': 50}, {'month': '2025-01', 'category': 'food', 'amount': 30}, {'month': '2025-01', 'category': 'transport', 'amount': 20}, {'month': '2025-02', 'category': 'food', 'amount': 40}]) == {'2025-01': {'food': 80, 'transport': 20}, '2025-02': {'food': 40}}


def test_case_2():
    """problem_3_nested_totals example 2"""
    assert problem_3_nested_totals([{'month': '2025-01', 'category': 'A', 'amount': 100}, {'month': '2025-01', 'category': 'B', 'amount': 200}, {'month': '2025-02', 'category': 'A', 'amount': 150}]) == {'2025-01': {'A': 100, 'B': 200}, '2025-02': {'A': 150}}
