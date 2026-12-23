def slots(busy, day_start, day_end):
    result = free_slots(busy, day_start, day_end)
    return [list(slot) for slot in result] if isinstance(result, (list, tuple)) else result


def test_example():
    """Gaps around unsorted, overlapping meetings"""
    assert slots([[600, 660], [540, 570], [630, 700]], 540, 720) == [[570, 600], [700, 720]]


def test_nested():
    """A meeting inside a longer one does not open a gap"""
    assert slots([[540, 700], [560, 580]], 540, 720) == [[700, 720]]


def test_back_to_back():
    """Back-to-back meetings leave no empty gap between them"""
    assert slots([[540, 600], [600, 660]], 540, 720) == [[660, 720]]


def test_no_meetings():
    """No meetings: the whole day is free"""
    assert slots([], 540, 720) == [[540, 720]]


def test_clipped():
    """Meetings that run past either end of the day are clipped"""
    assert slots([[480, 560], [700, 800]], 540, 720) == [[560, 700]]


def test_before_the_day():
    """A meeting that ended before the day began changes nothing"""
    assert slots([[400, 500], [600, 630]], 540, 720) == [[540, 600], [630, 720]]


def test_after_the_day():
    """A meeting that starts after the day ended changes nothing"""
    assert slots([[600, 630], [800, 900]], 540, 720) == [[540, 600], [630, 720]]


def test_fully_booked():
    """A day covered end to end has no free slots"""
    assert slots([[500, 650], [650, 720]], 540, 720) == []


def test_input_unchanged():
    """The input is not reordered"""
    busy = [[600, 660], [540, 570]]
    free_slots(busy, 540, 720)
    assert busy == [[600, 660], [540, 570]]
