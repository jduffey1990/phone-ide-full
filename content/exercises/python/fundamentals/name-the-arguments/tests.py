def _type_error(fn):
    try:
        fn()
    except TypeError:
        return True
    return False


def test_named_call():
    """Naming both accounts works"""
    assert transfer(100, source="a", target="b") == "100 from a to b"


def test_named_any_order():
    """Named arguments can come in any order"""
    assert transfer(5, target="b", source="a") == "5 from a to b"


def test_positional_rejected():
    """Passing the accounts by position raises TypeError"""
    assert _type_error(lambda: transfer(100, "a", "b")) == True


def test_amount_by_name():
    """amount can still be named too"""
    assert transfer(amount=1, source="a", target="b") == "1 from a to b"
