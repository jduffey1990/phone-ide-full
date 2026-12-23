def test_split_runs_merge():
    """A day that appears in two separate places gets all its names"""
    events = [("tue", "b"), ("mon", "a"), ("tue", "c")]
    assert by_day(events) == {"mon": ["a"], "tue": ["b", "c"]}


def test_order_within_day():
    """Names keep their original order inside a day, not alphabetical"""
    events = [("mon", "z"), ("tue", "q"), ("mon", "a")]
    assert by_day(events) == {"mon": ["z", "a"], "tue": ["q"]}


def test_empty():
    """No events"""
    assert by_day([]) == {}
