def test_drop_first():
    """drop_first"""
    assert drop_first([1, 2, 3]) == [2, 3]


def test_drop_last():
    """drop_last"""
    assert drop_last([1, 2, 3]) == [1, 2]


def test_inner():
    """inner"""
    assert inner("[abc]") == "abc"
