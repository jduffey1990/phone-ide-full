def test_chain_lists():
    """chain_lists"""
    assert chain_lists([[1], [2, 3]]) == [1, 2, 3]


def test_running_total():
    """running_total"""
    assert running_total([1, 2, 3]) == [1, 3, 6]


def test_consecutive_pairs():
    """consecutive_pairs"""
    assert consecutive_pairs([1, 2, 3]) == [(1, 2), (2, 3)]
