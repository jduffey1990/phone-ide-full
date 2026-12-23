def _raises_value_error(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def test_pairs():
    """Names map to scores"""
    assert scoreboard(["ann", "bo"], [7, 9]) == {"ann": 7, "bo": 9}


def test_missing_score():
    """A name without a score raises"""
    assert _raises_value_error(lambda: scoreboard(["ann", "bo"], [7])) == True


def test_extra_score():
    """A score without a name raises"""
    assert _raises_value_error(lambda: scoreboard(["ann"], [7, 9])) == True


def test_empty():
    """Both empty is fine"""
    assert scoreboard([], []) == {}
