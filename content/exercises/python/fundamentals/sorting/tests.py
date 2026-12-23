def test_bookings_desc_then_name_asc():
    out = rank_tours([
        {"name": "hike",  "bookings": 5,  "rating": 4.9},
        {"name": "kayak", "bookings": 12, "rating": 4.5},
        {"name": "bike",  "bookings": 12, "rating": 4.1},
    ])
    assert out == ["bike", "kayak", "hike"]


def test_returns_names_not_dicts():
    out = rank_tours([{"name": "solo", "bookings": 1, "rating": 5.0}])
    assert out == ["solo"]


def test_does_not_mutate_input():
    data = [
        {"name": "b", "bookings": 1, "rating": 1.0},
        {"name": "a", "bookings": 1, "rating": 1.0},
    ]
    before = [d["name"] for d in data]
    rank_tours(data)
    assert [d["name"] for d in data] == before   # input order untouched


def test_empty():
    assert rank_tours([]) == []
