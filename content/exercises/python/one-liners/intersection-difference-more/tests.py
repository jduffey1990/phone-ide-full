def test_intersection():
    """intersection"""
    assert intersection({1, 2}, {2, 3}) == {2}


def test_difference():
    """difference"""
    assert difference({1, 2}, {2}) == {1}


def test_symmetric_difference():
    """symmetric_difference"""
    assert symmetric_difference({1, 2}, {2, 3}) == {1, 3}
