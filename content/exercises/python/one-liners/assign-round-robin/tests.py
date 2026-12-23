def test_wraps_around():
    """The first agent gets the third ticket"""
    assert assign(["t1", "t2", "t3"], ["ann", "bo"]) == [("t1", "ann"), ("t2", "bo"), ("t3", "ann")]


def test_more_agents():
    """Extra agents get nothing"""
    assert assign(["t1"], ["ann", "bo", "cy"]) == [("t1", "ann")]


def test_no_tickets():
    """No tickets, no assignments"""
    assert assign([], ["ann"]) == []
