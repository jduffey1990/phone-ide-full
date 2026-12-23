from collections import Counter


def test_counter_sum():
    """counter_sum"""
    assert counter_sum("ab", "a") == {"a": 2, "b": 1}


def test_counter_min():
    """counter_min"""
    assert counter_min("aab", "aaab") == {"a": 2, "b": 1}


def test_expand_counter():
    """expand_counter"""
    assert expand_counter(Counter({"a": 2, "b": 1})) == ["a", "a", "b"]
