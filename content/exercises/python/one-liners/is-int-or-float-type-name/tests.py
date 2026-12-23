def test_is_int_or_float():
    """is_int_or_float"""
    assert is_int_or_float(1) and is_int_or_float(1.5) and not is_int_or_float("1")


def test_type_name():
    """type_name"""
    assert type_name(3) == "int" and type_name("a") == "str"
