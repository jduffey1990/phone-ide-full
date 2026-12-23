def test_dash_join():
    """Glue the parts into one string with '-' between them: ['a', 'b', 'c'] -> 'a-b-c'."""
    assert dash_join(["a", "b", "c"]) == "a-b-c"
    assert dash_join(["solo"]) == "solo"
    assert dash_join([]) == ""


def test_digits_to_string():
    """Glue the ints into one string with nothing between them: [1, 2, 3] -> '123'."""
    assert digits_to_string([1, 2, 3]) == "123"
    assert digits_to_string([0]) == "0"
