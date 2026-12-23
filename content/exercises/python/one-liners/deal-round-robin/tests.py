def test_uneven():
    """Earlier hands get the extra cards"""
    assert deal([1, 2, 3, 4, 5, 6, 7], 3) == [[1, 4, 7], [2, 5], [3, 6]]


def test_even():
    """An even deal"""
    assert deal(["a", "b", "c", "d"], 2) == [["a", "c"], ["b", "d"]]


def test_more_players_than_cards():
    """Players who get nothing still have a hand"""
    assert deal([1], 3) == [[1], [], []]


def test_one_player():
    """One player gets the whole deck in order"""
    assert deal([3, 1, 2], 1) == [[3, 1, 2]]
