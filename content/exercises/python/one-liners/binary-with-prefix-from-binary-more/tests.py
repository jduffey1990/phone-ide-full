def test_binary_with_prefix():
    """binary_with_prefix"""
    assert binary_with_prefix(5) == "0b101"


def test_from_binary():
    """from_binary"""
    assert from_binary("101") == 5


def test_from_hex():
    """from_hex"""
    assert from_hex("ff") == 255
