def test_list():
    """A list works"""
    assert spread([3, 1, 4]) == (1, 4)


def test_generator():
    """A generator works too"""
    assert spread(r for r in [3, 1, 4]) == (1, 4)


def test_map_object():
    """Any one-shot iterator works"""
    assert spread(map(int, ["10", "-2", "7"])) == (-2, 10)
