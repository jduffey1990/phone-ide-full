def test_numbers_in():
    """Every run of digits in the text, in order: 'a12b3' -> ['12', '3']."""
    assert numbers_in("a12b3") == ["12", "3"]
    assert numbers_in("room 101, floor 7") == ["101", "7"]
    assert numbers_in("none") == []
