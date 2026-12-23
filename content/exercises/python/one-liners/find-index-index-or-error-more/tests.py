def raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False


def test_find_index():
    """find_index"""
    assert find_index("hello", "ll") == 2 and find_index("hello", "z") == -1


def test_index_or_error():
    """index_or_error"""
    assert index_or_error("hello", "ll") == 2 and raises(ValueError, lambda: index_or_error("hello", "z"))


def test_count_sub():
    """count_sub"""
    assert count_sub("banana", "an") == 2
