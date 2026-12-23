def test_checkout():
    """Remove item from the cart and return its quantity, or return 0 if it was not in there."""
    args = [{"tea": 2, "jam": 1}, "tea"]
    assert checkout(*args) == 2
    assert args[0] == {"jam": 1}
    args = [{"jam": 1}, "tea"]
    assert checkout(*args) == 0
    assert args[0] == {"jam": 1}
