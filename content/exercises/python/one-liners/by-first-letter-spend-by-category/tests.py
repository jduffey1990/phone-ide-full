def test_by_first_letter():
    """Group the words under their first letter: ['ant', 'bee', 'ape'] -> {'a': ['ant', 'ape'], '"""
    assert by_first_letter(["ant", "bee", "ape", "bat", "cow"]) == {"a": ["ant", "ape"], "b": ["bee", "bat"], "c": ["cow"]}
    assert by_first_letter([]) == {}


def test_spend_by_category():
    """Add up the amounts per category: [('food', 5), ('gas', 30), ('food', 7)] -> {'food': 12, '"""
    assert spend_by_category([("food", 5), ("gas", 30), ("food", 7)]) == {"food": 12, "gas": 30}
    assert spend_by_category([]) == {}
