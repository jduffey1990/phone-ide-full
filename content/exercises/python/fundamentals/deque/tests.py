def test_keeps_last_n():
    assert last_n([1, 2, 3, 4, 5], 3) == [3, 4, 5]


def test_n_bigger_than_len():
    assert last_n([1, 2], 5) == [1, 2]


def test_n_zero():
    assert last_n([1, 2, 3], 0) == []


def test_empty():
    assert last_n([], 3) == []
