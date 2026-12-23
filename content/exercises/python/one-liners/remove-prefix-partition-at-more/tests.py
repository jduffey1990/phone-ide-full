def test_remove_prefix():
    """remove_prefix"""
    assert remove_prefix("unhappy", "un") == "happy" and remove_prefix("happy", "un") == "happy"


def test_partition_at():
    """partition_at"""
    assert partition_at("k=v=w", "=") == ("k", "=", "v=w")


def test_is_digits():
    """is_digits"""
    assert is_digits("123") is True and is_digits("12a") is False
