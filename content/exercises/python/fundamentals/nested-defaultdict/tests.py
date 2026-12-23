def test_two_level_sum():
    out = group_pax([
        {"day": "Mon", "tour": "kayak", "pax": 3},
        {"day": "Mon", "tour": "kayak", "pax": 2},
        {"day": "Mon", "tour": "hike",  "pax": 4},
        {"day": "Tue", "tour": "kayak", "pax": 1},
    ])
    assert out == {"Mon": {"kayak": 5, "hike": 4}, "Tue": {"kayak": 1}}


def test_sums_pax_not_count():
    # two bookings, 3 + 2 pax -> 5, NOT a count of 2
    out = group_pax([
        {"day": "Mon", "tour": "kayak", "pax": 3},
        {"day": "Mon", "tour": "kayak", "pax": 2},
    ])
    assert out["Mon"]["kayak"] == 5


def test_empty():
    assert group_pax([]) == {}
