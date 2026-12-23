def test_round_to():
    """round_to"""
    assert round_to(3.14159, 2) == 3.14


def test_to_str():
    """to_str"""
    assert to_str(42) == "42"


def test_is_truthy():
    """is_truthy"""
    assert is_truthy("") is False and is_truthy([0]) is True
