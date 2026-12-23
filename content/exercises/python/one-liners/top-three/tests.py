def test_top_three():
    """The three biggest numbers, biggest first, or all of them if there are fewer. No sorting of"""
    assert top_three([5, 1, 9, 3, 7]) == [9, 7, 5]
    assert top_three([2, 2, 2, 1]) == [2, 2, 2]
    assert top_three([1, 2]) == [2, 1]
    assert top_three([]) == []
