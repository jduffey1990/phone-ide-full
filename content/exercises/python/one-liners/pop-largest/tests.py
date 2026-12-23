def test_pop_largest():
    """heap is a min-heap of NEGATED values, so the biggest real value sits on top. Remove it and"""
    args = [[-9, -3, -5]]
    assert pop_largest(*args) == 9
    assert args[0] == [-5, -3]
    args = [[-4]]
    assert pop_largest(*args) == 4
    assert args[0] == []
