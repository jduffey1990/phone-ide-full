def test_case_1():
    """problem_12_validate_and_convert example 1"""
    assert problem_12_validate_and_convert([{'id': 'A1', 'amount': '100.50'}, {'id': 'A2', 'amount': 'invalid'}, {'id': 'A3', 'amount': 200}]) == {'valid': [{'id': 'A1', 'amount': 100.5}, {'id': 'A3', 'amount': 200.0}], 'invalid': ['A2']}


def test_case_2():
    """problem_12_validate_and_convert example 2"""
    assert problem_12_validate_and_convert([{'id': 'X1', 'amount': 50}, {'id': 'X2', 'amount': 75.5}]) == {'valid': [{'id': 'X1', 'amount': 50.0}, {'id': 'X2', 'amount': 75.5}], 'invalid': []}
