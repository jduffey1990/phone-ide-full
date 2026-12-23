def test_page_and_size():
    """page 3 of size 10 starts at row 20"""
    assert page_window({"page": "3", "size": "10"}) == (20, 10)


def test_defaults():
    """No params means the first page at the default size"""
    assert page_window({}) == (0, 20)


def test_not_a_number():
    """page=abc does not crash, it means page 1"""
    assert page_window({"page": "abc", "size": "10"}) == (0, 10)


def test_size_capped():
    """size=100000 is capped at max_size"""
    assert page_window({"size": "100000"}) == (0, 100)


def test_page_below_one():
    """page=0 and page=-4 both mean page 1, never a negative offset"""
    assert [page_window({"page": "0"}), page_window({"page": "-4"})] == [(0, 20), (0, 20)]


def test_size_below_one():
    """size=0 becomes 1, so the offset math still works"""
    assert page_window({"page": "3", "size": "0"}) == (2, 1)
