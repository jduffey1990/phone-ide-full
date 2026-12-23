def test_in_a_list():
    """Inside a list it shows its code"""
    assert str([Sku("A-1"), Sku("B-2")]) == "[Sku('A-1'), Sku('B-2')]"


def test_in_a_dict():
    """As a dict value too"""
    assert str({"top": Sku("A-1")}) == "{'top': Sku('A-1')}"


def test_str():
    """Printing one on its own still works"""
    assert str(Sku("AB-12")) == "Sku('AB-12')"


def test_round_trip():
    """A code with a quote still pastes back as the same value"""
    s = Sku("O'NEIL-1")
    assert eval(repr(s), {"Sku": Sku}).code == "O'NEIL-1"
