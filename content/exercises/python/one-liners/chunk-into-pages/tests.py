def test_uneven():
    """The last page is short"""
    assert pages([1, 2, 3, 4, 5, 6, 7], 3) == [[1, 2, 3], [4, 5, 6], [7]]


def test_even():
    """No empty page at the end when it divides evenly"""
    assert pages([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_size_larger_than_list():
    """One page when everything fits"""
    assert pages(["a", "b"], 10) == [["a", "b"]]


def test_empty():
    """No items, no pages"""
    assert pages([], 3) == []
