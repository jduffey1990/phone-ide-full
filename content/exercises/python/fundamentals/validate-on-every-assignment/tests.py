def _raises_value_error(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def test_valid():
    """A normal booking works"""
    assert Booking("ann", 3).nights == 3


def test_create_zero():
    """Creating a zero-night booking raises"""
    assert _raises_value_error(lambda: Booking("ann", 0)) == True


def test_change_to_zero():
    """Changing to zero nights raises"""
    b = Booking("ann", 2)
    assert _raises_value_error(lambda: setattr(b, "nights", 0)) == True


def test_change_valid():
    """Changing to a valid count works"""
    b = Booking("ann", 2)
    b.nights = 5
    assert b.nights == 5
