@traced
def refund(order_id, amount=0):
    """Refund an order."""
    return f"refunded {order_id} by {amount}"


def test_still_works():
    """Calls go through with their arguments"""
    assert refund(7, amount=3) == "refunded 7 by 3"


def test_records_calls():
    """Each call is recorded by name"""
    CALLS.clear()
    refund(1)
    refund(2)
    assert CALLS == ["refund", "refund"]


def test_keeps_name():
    """The decorated function keeps its name"""
    assert refund.__name__ == "refund"


def test_keeps_docstring():
    """The decorated function keeps its docstring"""
    assert refund.__doc__ == "Refund an order."


def test_points_at_original():
    """The original is reachable for introspection"""
    assert refund.__wrapped__("x") == "refunded x by 0"
