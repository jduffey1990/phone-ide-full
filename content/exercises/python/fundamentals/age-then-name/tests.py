def test_case_1():
    """problem_8_sort_nested example 1"""
    assert problem_8_sort_nested([{'name': 'Charlie', 'age': 30}, {'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 25}]) == [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 25}, {'name': 'Charlie', 'age': 30}]


def test_case_2():
    """problem_8_sort_nested example 2"""
    assert problem_8_sort_nested([{'name': 'Zara', 'age': 20}, {'name': 'Alice', 'age': 20}]) == [{'name': 'Alice', 'age': 20}, {'name': 'Zara', 'age': 20}]
