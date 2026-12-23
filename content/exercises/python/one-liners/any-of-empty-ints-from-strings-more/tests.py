def test_any_of_empty():
    """any_of_empty"""
    assert any_of_empty() is False


def test_ints_from_strings():
    """ints_from_strings"""
    assert ints_from_strings(["1", "2"]) == [1, 2]


def test_doubled_with_map():
    """doubled_with_map"""
    assert doubled_with_map([1, 2]) == [2, 4]
