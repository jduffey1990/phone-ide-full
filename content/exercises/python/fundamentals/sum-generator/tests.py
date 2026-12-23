def test_total():
    assert grand_total([{"qty": 2, "price": 3.0}, {"qty": 1, "price": 5.0}]) == 11.0


def test_single():
    assert grand_total([{"qty": 3, "price": 2.0}]) == 6.0


def test_empty_is_zero():
    assert grand_total([]) == 0
