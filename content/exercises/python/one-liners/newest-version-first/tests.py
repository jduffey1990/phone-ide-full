def test_double_digit_minor():
    """1.10 is newer than 1.9"""
    assert newest_first(["1.9.2", "1.10.0", "1.2"]) == ["1.10.0", "1.9.2", "1.2"]


def test_longer_is_newer():
    """2.0.1 is newer than 2.0"""
    assert newest_first(["2.0", "2.0.1"]) == ["2.0.1", "2.0"]


def test_major():
    """Major version dominates"""
    assert newest_first(["9.9.9", "10.0.0"]) == ["10.0.0", "9.9.9"]
