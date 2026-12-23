def _p(team, name, n=0):
    return {"team": team, "name": name, "n": n}


def test_order():
    """Teams ascending, names descending inside each team"""
    players = [_p("red", "al"), _p("blue", "cy"), _p("red", "zed"), _p("blue", "bo")]
    got = [(p["team"], p["name"]) for p in roster(players)]
    assert got == [("blue", "cy"), ("blue", "bo"), ("red", "zed"), ("red", "al")]


def test_exact_ties_keep_order():
    """Two players with the same team and name stay in input order"""
    players = [_p("red", "al", 1), _p("red", "al", 2), _p("red", "bo", 3)]
    assert [p["n"] for p in roster(players)] == [3, 1, 2]


def test_input_untouched():
    """The input list is not reordered"""
    players = [_p("b", "x"), _p("a", "y")]
    roster(players)
    assert players[0]["team"] == "b"
