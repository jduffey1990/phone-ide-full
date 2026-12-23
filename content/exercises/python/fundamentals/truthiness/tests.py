def test_truthy_kept():
    assert or_default("hi", "n/a") == "hi"
    assert or_default([1], []) == [1]


def test_falsy_replaced():
    assert or_default("", "n/a") == "n/a"
    assert or_default(0, 99) == 99
    assert or_default(None, "x") == "x"
    assert or_default([], "empty") == "empty"
