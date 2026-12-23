def test_all_granted():
    """Order in the string does not matter"""
    assert can_access(["read", "write"], "write read") == True


def test_substring_is_not_a_scope():
    """A scope that only appears inside a longer one is not granted"""
    assert can_access(["read"], "readwrite admin") == False


def test_one_missing():
    """One missing scope denies access"""
    assert can_access(["read", "admin"], "read write") == False


def test_nothing_required():
    """Nothing required, access granted"""
    assert can_access([], "") == True
