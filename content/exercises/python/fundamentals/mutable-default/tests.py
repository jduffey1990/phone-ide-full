def test_each_default_call_starts_empty():
    # the mutable-default bug would make the second call return ["a", "b"]
    assert add_item("a") == ["a"]
    assert add_item("b") == ["b"]


def test_appends_to_given_basket():
    assert add_item("x", ["y"]) == ["y", "x"]


def test_returns_same_object_when_passed():
    basket = []
    result = add_item("z", basket)
    assert result is basket
