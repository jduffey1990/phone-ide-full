def test_valid():
    assert validate([{"qty": 1}, {"qty": 0}]) is True


def test_no_positive():
    assert validate([{"qty": 0}, {"qty": 0}]) is False


def test_has_negative():
    assert validate([{"qty": -1}, {"qty": 5}]) is False


def test_empty_is_false():
    assert validate([]) is False
