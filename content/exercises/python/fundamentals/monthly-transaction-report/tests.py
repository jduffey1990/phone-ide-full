def test_case_1():
    """problem_16_advanced_analysis example 1"""
    assert problem_16_advanced_analysis([{'id': 'T1', 'account': 'A1', 'merchant': 'Amazon', 'amount': '100.50', 'category': 'shopping', 'timestamp': '2025-01-15T10:00:00'}, {'id': 'T2', 'account': 'A1', 'merchant': 'Amazon', 'amount': '50.25', 'category': 'shopping', 'timestamp': '2025-01-20T14:00:00'}, {'id': 'T3', 'account': 'A2', 'merchant': 'Starbucks', 'amount': 'invalid', 'category': 'food', 'timestamp': '2025-01-18T09:00:00'}, {'id': 'T4', 'account': 'A1', 'merchant': 'Shell', 'amount': '45.00', 'category': 'transport', 'timestamp': '2025-02-01T08:00:00'}]) == {'monthly_totals': {'2025-01': {'shopping': 150.75}, '2025-02': {'transport': 45.0}}, 'top_merchants': [{'merchant': 'Amazon', 'count': 2, 'total': 150.75}, {'merchant': 'Shell', 'count': 1, 'total': 45.0}], 'invalid_ids': ['T3']}


def test_case_2():
    """problem_16_advanced_analysis example 2"""
    assert problem_16_advanced_analysis([{'id': 'T1', 'account': 'A1', 'merchant': 'Store1', 'amount': 10, 'category': 'A', 'timestamp': '2025-03-01T10:00:00'}, {'id': 'T2', 'account': 'A1', 'merchant': 'Store1', 'amount': 20, 'category': 'A', 'timestamp': '2025-03-01T11:00:00'}, {'id': 'T3', 'account': 'A1', 'merchant': 'Store2', 'amount': 30, 'category': 'B', 'timestamp': '2025-03-01T12:00:00'}]) == {'monthly_totals': {'2025-03': {'A': 30.0, 'B': 30.0}}, 'top_merchants': [{'merchant': 'Store1', 'count': 2, 'total': 30.0}, {'merchant': 'Store2', 'count': 1, 'total': 30.0}], 'invalid_ids': []}
